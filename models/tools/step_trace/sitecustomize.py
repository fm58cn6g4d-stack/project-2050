"""Records what a Python process reads and writes, for run-all's step cache (`models/tools/step_cache.py`).

Role: loaded by every Python process of a cached step, through PYTHONPATH, only while RUN_ALL_TRACE names a folder;
otherwise it does nothing. The cache copies this file into a temporary folder for each step and points PYTHONPATH
there, so no model sees a module of the repository it did not import (the results headers list those). Status: current. It changes no behavior: it only watches (audit hooks, and a wrapper on
os.stat and os.lstat that calls the original) and appends to <RUN_ALL_TRACE>/<pid>.jsonl, one event per line:
  ["r", path]   a file opened for reading; for imports, the module's source even when only its .pyc was read,
                and at exit the source of every module loaded       ["w", path]   a file opened for writing
  ["ls", path]  a folder listed                                     ["rm", path]  a file removed or renamed away
  ["st", path]  a path checked that exists                          ["no", path]  a path checked that does not exist
  ["nocache", why]  something the cache cannot see into: a non-Python program, the network, a database
(a file:// address counts as reading that file)
and ["end"] at a normal exit. A process with no "end" line makes the whole step uncacheable.
"""
import os
import sys

_DIR = os.environ.get("RUN_ALL_TRACE")
if _DIR:
    import atexit
    import json

    _f = open(os.path.join(_DIR, f"{os.getpid()}.jsonl"), "a", buffering=1, encoding="utf-8")
    _pid = os.getpid()
    _seen = set()
    _abspath = os.path.abspath
    _fsdecode = os.fsdecode

    def _w(kind, path):
        if os.getpid() != _pid:          # a forked child: its events are ours too, but say so
            kind = kind if kind != "end" else "end-child"
        key = (kind, path)
        if key in _seen:
            return
        _seen.add(key)
        _f.write(json.dumps([kind, path]) + "\n")

    def _norm(p):
        if isinstance(p, int) or p is None:
            return None
        try:
            return _abspath(_fsdecode(p))
        except (TypeError, ValueError):
            return None

    _PY = {os.path.basename(sys.executable), "python", "python3"}

    _TAG = "." + (sys.implementation.cache_tag or "")

    def _source(pyc):
        """importlib.util.source_from_cache without importing anything (this runs inside the audit hook)."""
        folder, name = os.path.split(pyc)
        if os.path.basename(folder) == "__pycache__" and _TAG in name and sys.implementation.cache_tag:
            _w("r", os.path.join(os.path.dirname(folder), name[:name.index(_TAG)] + ".py"))
        else:
            _w("nocache", "a compiled module with no source: " + pyc)

    def _modules():
        """Every loaded module's source file (and its compiled file's source), at exit."""
        for m in list(sys.modules.values()):
            spec = getattr(m, "__spec__", None)
            for f in (getattr(spec, "origin", None), getattr(m, "__file__", None), getattr(spec, "cached", None)):
                if isinstance(f, str) and os.path.isabs(f):
                    if f.endswith(".pyc"):
                        _source(f)
                    elif os.path.exists(f):
                        _w("r", f)

    def _spawn(exe, args, env=None):
        if env is not None and "RUN_ALL_TRACE" not in {(_fsdecode(k) if isinstance(k, bytes) else k) for k in env}:
            _w("nocache", "starts a process with an environment that drops the watcher")
        argv = [_fsdecode(a) for a in (args or [])] if isinstance(args, (list, tuple)) else [_fsdecode(args or "")]
        prog = os.path.basename(_fsdecode(exe)) if exe else (os.path.basename(argv[0].split()[0]) if argv and argv[0] else "")
        if not (prog in _PY or prog.startswith("python3")):
            _w("nocache", "runs " + prog)
        elif any(a in ("-I", "-S", "-E") or (a.startswith("-") and not a.startswith("--") and set(a[1:]) & set("ISE"))
                 for a in argv[1:3]):
            _w("nocache", "runs Python without site or PYTHONPATH")

    def _hook(event, args):
        try:
            if event == "open":
                p = _norm(args[0])
                if p is None:
                    return
                mode, flags = args[1], args[2] or 0
                if mode is None:
                    write = bool(flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND))
                    read = not (flags & os.O_WRONLY)
                else:
                    write = any(c in mode for c in "wax+")
                    read = "r" in mode or "+" in mode
                if read:
                    _w("r", p)
                    if p.endswith(".pyc") and "__pycache__" in p:   # a warm import reads only the .pyc: record its source
                        _source(p)
                if write:
                    _w("w", p)
            elif event in ("os.listdir", "os.scandir"):
                p = _norm(args[0] if args and args[0] is not None else ".")
                if p:
                    _w("ls", p)
            elif event in ("os.rename", "shutil.move"):
                s, d = _norm(args[0]), _norm(args[1])
                if s:
                    _w("rm", s)
                if d:
                    _w("w", d)
            elif event in ("os.remove", "os.rmdir", "shutil.rmtree", "os.truncate"):
                p = _norm(args[0])
                if p:
                    _w("rm" if event != "os.truncate" else "w", p)
            elif event == "subprocess.Popen":
                _spawn(args[0], args[1], args[3] if len(args) > 3 else None)
            elif event in ("os.posix_spawn", "os.exec"):
                _spawn(args[0], args[1], args[2] if len(args) > 2 else None)
            elif event == "urllib.Request" and str(args[0]).startswith("file:"):
                from urllib.parse import unquote, urlparse
                _w("r", _norm(unquote(urlparse(str(args[0])).path)))
            elif event == "ctypes.dlopen":       # a shared library: a path is a file read; a bare name is the system's
                if args and args[0] and os.sep in _fsdecode(args[0]):
                    _w("r", _norm(args[0]))
            elif event in ("os.system", "socket.connect", "socket.getaddrinfo", "urllib.Request", "sqlite3.connect",
                           "os.startfile", "webbrowser.open"):
                _w("nocache", event)
        except Exception as e:  # never let the watcher break the step; but then the cache cannot trust the record
            try:
                _w("nocache", f"watcher error on {event}: {e!r}")
            except Exception:
                pass

    _stat, _lstat = os.stat, os.lstat

    def _watched(real):
        def stat(path, *a, **k):
            p = None if (a or k.get("dir_fd") is not None) else _norm(path)
            try:
                r = real(path, *a, **k)
            except OSError:
                if p:
                    _w("no", p)
                raise
            if p:
                _w("st", p)
            return r
        stat.__wrapped__ = real
        return stat

    os.stat, os.lstat = _watched(_stat), _watched(_lstat)
    sys.addaudithook(_hook)
    def _exit():
        try:
            _modules()
        except Exception as e:
            _w("nocache", f"watcher error listing modules: {e!r}")
        _w("end", "")

    atexit.register(_exit)
