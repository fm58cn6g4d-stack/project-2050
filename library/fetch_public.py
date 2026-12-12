#!/usr/bin/env python3
"""Save a verbatim text version of a public-domain or openly licensed document into library/text/.

  python3 library/fetch_public.py URL SLUG "Publisher" [--file UPLOAD] [--rights "CC BY 4.0"]

U.S. government hosts are public domain. Any other source needs --rights naming the open license its
publisher states (CC0, CC BY, CC BY-SA and the other Creative Commons licenses), checked on the source
before saving. Licensed, paywalled or all-rights-reserved sources are never saved: catalog them as a
citation row and quote them briefly in the evidence entry (library/README.md).

With --file, the text comes from a copy Espen uploaded (for sites that block agent downloads, such as
HUD's); URL is still the official address, so the copy can be checked against it.

HTML becomes one paragraph per line (tags removed, whitespace collapsed); PDF goes through pdftotext.
An Excel workbook (.xlsx) becomes one line per cell, "row label | column header = value", where the row
label is the row's first text cell, so each figure can be anchored with its row and column. A legacy Excel
workbook (.xls, as IRS Statistics of Income publishes) is read the same way by a standard-library reader, with a
column's header built from every header row (merged headings filled across) and a section heading before the label.
The header records the address, retrieval date and the original's SHA-256, so the text can be checked
against the original later.
Evidence anchors (dossiers/*/evidence.json) must be exact passages of the saved text.
"""
import argparse
import datetime
import hashlib
import html
import re
import struct
import subprocess
import sys
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from io import BytesIO
from pathlib import Path
from urllib.parse import urlparse

OUT = Path(__file__).resolve().parent / 'text'
# Hosts whose documents are U.S. government works. EveryCRSReport republishes CRS reports unchanged.
PUBLIC_HOSTS = ('.gov', '.mil', 'everycrsreport.com')
OPEN = re.compile(r'(CC0|CC BY(-SA|-NC|-ND|-NC-SA|-NC-ND)?|public domain)\b', re.I)


def html_text(raw):
    # In bill XML <header> is a section heading, not page chrome, so it is kept.
    chrome = 'script|style|nav|footer' if re.search(r'<bill\b', raw) else 'script|style|nav|header|footer'
    body = re.sub(rf'<({chrome})\b.*?</\1>', '', raw, flags=re.S | re.I)
    body = re.sub(r'<(br|/p|/div|/h\d|/li|/tr)\b[^>]*>', '\n', body, flags=re.I)
    # Congressional bill XML (govinfo BILLS-*.xml): one line per section, subsection, paragraph and so on.
    body = re.sub(r'(?=<(title|subtitle|part|subpart|chapter|section|subsection|paragraph|subparagraph'
                  r'|clause|subclause|item|subitem|quoted-block)\b)', '\n', body, flags=re.I)
    text = html.unescape(re.sub(r'<[^>]+>', ' ', body))
    lines = [re.sub(r'\s+', ' ', line).strip() for line in text.split('\n')]
    return '\n'.join(line for line in lines if line) + '\n'


def pdf_text(data):
    with tempfile.NamedTemporaryFile(suffix='.pdf') as f:
        f.write(data)
        f.flush()
        return subprocess.check_output(['pdftotext', f.name, '-'], text=True)


def column_index(letters):
    n = 0
    for ch in letters:
        n = n * 26 + ord(ch) - ord('A') + 1
    return n - 1


def is_xlsx(data):
    if data[:2] != b'PK':
        return False
    try:
        return 'xl/workbook.xml' in zipfile.ZipFile(BytesIO(data)).namelist()
    except zipfile.BadZipFile:
        return False


def xlsx_text(data):
    ns = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    rel = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'
    z = zipfile.ZipFile(BytesIO(data))
    shared = []
    if 'xl/sharedStrings.xml' in z.namelist():
        for si in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si', ns):
            shared.append(''.join(t.text or '' for t in si.iter(f"{{{ns['m']}}}t")))
    rels = {r.get('Id'): r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
    out = []
    for sheet in ET.fromstring(z.read('xl/workbook.xml')).find('m:sheets', ns):
        target = rels[sheet.get(rel)].lstrip('/')
        root = ET.fromstring(z.read(target if target.startswith('xl/') else 'xl/' + target))
        rows = []
        for row in root.iter(f"{{{ns['m']}}}row"):
            # Empty cells are usually omitted, so place each cell by its column letters (r="C7"), not its order.
            cells = {}
            for k, c in enumerate(row.findall('m:c', ns)):
                ref = re.match(r'[A-Z]+', c.get('r', ''))
                col = column_index(ref.group(0)) if ref else k
                v = c.find('m:v', ns)
                inline = c.find('m:is', ns)
                if c.get('t') == 's' and v is not None:
                    cells[col] = shared[int(v.text)]
                elif inline is not None:
                    cells[col] = ''.join(t.text or '' for t in inline.iter(f"{{{ns['m']}}}t"))
                else:
                    cells[col] = v.text if v is not None else ''
            rows.append(cells)
        width = max((max(r) + 1 for r in rows if r), default=0)
        rows = [[r.get(j, '') for j in range(width)] for r in rows]
        out.append(f'Sheet: {sheet.get("name")}')
        if not rows:
            continue
        header, body = rows[0], rows[1:]
        # Label rows by the first text column whose values tell the rows apart.
        key = next((j for j in range(width)
                    if all(r[j] and not re.fullmatch(r'-?[\d.]+', r[j]) for r in body)
                    and len({r[j] for r in body}) == len(body)), None)
        for i, cells in enumerate(body, start=2):
            label = cells[key] if key is not None else f'row {i}'
            out += [f'{label} | {h} = {c}' for h, c in zip(header, cells) if h or c]
    return '\n'.join(out) + '\n'


# ---------------------------------------------------------------- legacy Excel (.xls, BIFF8 in an OLE2 file)
# IRS Statistics of Income still publishes its tables as .xls. This reader is the standard library only: the OLE2
# container (the Compound File Binary format), then the workbook's BIFF8 records for strings, numbers and merged
# header cells. It reads values as stored; it does not apply cell formats.
CFB_MAGIC = b'\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1'
ENDOFCHAIN = 0xFFFFFFFE


def is_xls(data):
    return data[:8] == CFB_MAGIC


def cfb_stream(data, names=('Workbook', 'Book')):
    """The bytes of the first named stream of an OLE2 compound file."""
    u16 = lambda o: int.from_bytes(data[o:o + 2], 'little')   # noqa: E731
    u32 = lambda o: int.from_bytes(data[o:o + 4], 'little')   # noqa: E731
    ssz, mini_sz = 1 << u16(30), 1 << u16(32)
    sector = lambda n: data[(n + 1) * ssz:(n + 2) * ssz]     # noqa: E731
    fat_sectors = [u32(76 + 4 * i) for i in range(109)]
    dif, n_dif = u32(68), u32(72)
    for _ in range(n_dif):
        s = sector(dif)
        fat_sectors += [int.from_bytes(s[4 * i:4 * i + 4], 'little') for i in range(ssz // 4 - 1)]
        dif = int.from_bytes(s[-4:], 'little')
    fat_sectors = [s for s in fat_sectors[:u32(44)]]
    fat = []
    for s in fat_sectors:
        b = sector(s)
        fat += [int.from_bytes(b[4 * i:4 * i + 4], 'little') for i in range(ssz // 4)]

    def chain(start, table):
        out, n, seen = [], start, set()
        while n != ENDOFCHAIN and n < len(table) and n not in seen:
            seen.add(n)
            out.append(n)
            n = table[n]
        return out

    dirs = b''.join(sector(n) for n in chain(u32(48), fat))
    entries = []
    for i in range(len(dirs) // 128):
        e = dirs[128 * i:128 * (i + 1)]
        nlen = int.from_bytes(e[64:66], 'little')
        name = e[:max(0, nlen - 2)].decode('utf-16-le', 'replace')
        entries.append((name, e[66], int.from_bytes(e[116:120], 'little'), int.from_bytes(e[120:124], 'little')))
    root = entries[0]
    for name, kind, start, size in entries:
        if kind == 2 and name in names:
            if size >= u32(56):   # a regular stream
                return b''.join(sector(n) for n in chain(start, fat))[:size]
            minifat = []
            for n in chain(u32(60), fat):
                b = sector(n)
                minifat += [int.from_bytes(b[4 * i:4 * i + 4], 'little') for i in range(ssz // 4)]
            mini = b''.join(sector(n) for n in chain(root[2], fat))
            return b''.join(mini[n * mini_sz:(n + 1) * mini_sz] for n in chain(start, minifat))[:size]
    raise ValueError('no workbook stream in this OLE2 file')


def biff_records(wb, pos=0):
    """(type, body, [continue bodies]) from pos to the substream's EOF."""
    while pos + 4 <= len(wb):
        rt, ln = int.from_bytes(wb[pos:pos + 2], 'little'), int.from_bytes(wb[pos + 2:pos + 4], 'little')
        body, pos = wb[pos + 4:pos + 4 + ln], pos + 4 + ln
        conts = []
        while pos + 4 <= len(wb) and int.from_bytes(wb[pos:pos + 2], 'little') == 0x003C:
            cl = int.from_bytes(wb[pos + 2:pos + 4], 'little')
            conts.append(wb[pos + 4:pos + 4 + cl])
            pos += 4 + cl
        yield rt, body, conts
        if rt == 0x000A:   # EOF
            return


def _unicode(b, pos, cch, high):
    n = cch * (2 if high else 1)
    raw = b[pos:pos + n]
    return (raw.decode('utf-16-le') if high else raw.decode('latin-1')), pos + n


def sst_strings(segments):
    """The shared strings of an SST record and its CONTINUE records. A string's characters may run into the next
    segment, which then starts with a fresh flags byte (compressed or UTF-16)."""
    seg, data, pos = 0, segments[0], 8
    total = int.from_bytes(data[4:8], 'little')
    out = []

    def take(n):   # n raw bytes, crossing segments with no flags byte (headers, rich-text runs, phonetic blocks)
        nonlocal seg, data, pos
        got = b''
        while n:
            if pos >= len(data):
                seg, pos = seg + 1, 0
                data = segments[seg]
            k = min(n, len(data) - pos)
            got, pos, n = got + data[pos:pos + k], pos + k, n - k
        return got

    while len(out) < total:
        cch = int.from_bytes(take(2), 'little')
        flags = take(1)[0]
        runs = int.from_bytes(take(2), 'little') if flags & 0x08 else 0
        ext = int.from_bytes(take(4), 'little') if flags & 0x04 else 0
        high, got, text = flags & 0x01, 0, ''
        while got < cch:
            if pos >= len(data):
                seg, data = seg + 1, segments[seg + 1]
                high, pos = data[0] & 0x01, 1
            width = 2 if high else 1
            k = min(cch - got, (len(data) - pos) // width)
            piece, pos = _unicode(data, pos, k, high)
            text, got = text + piece, got + k
        take(4 * runs + ext)
        out.append(text)
    return out


def _rk(v):
    """An RK number: a 30-bit integer or the top 30 bits of a double, either one optionally divided by 100."""
    if v & 2:
        n = v >> 2
        n = n - (1 << 30) if n & (1 << 29) else n
    else:
        n = struct.unpack('<d', b'\x00' * 4 + (v & 0xFFFFFFFC).to_bytes(4, 'little'))[0]
    return n / 100 if v & 1 else n


def _num(x):
    x = float(x)
    return str(int(x)) if x == int(x) and abs(x) < 1e15 else '%.15g' % x


def xls_sheets(data):
    """[(sheet name, {(row, col): text}, [merged ranges (r0, r1, c0, c1)])] from a BIFF8 .xls."""
    wb = cfb_stream(data)
    if int.from_bytes(wb[4:6], 'little') != 0x0600:
        raise ValueError('not a BIFF8 workbook (Excel 97 or later)')
    sst, sheets = [], []
    for rt, body, conts in biff_records(wb):
        if rt == 0x00FC:
            sst = sst_strings([body] + conts)
        elif rt == 0x0085 and body[5] == 0:   # BOUNDSHEET, a worksheet
            name, _ = _unicode(body, 8, body[6], body[7] & 1)
            sheets.append((name, int.from_bytes(body[:4], 'little')))
    out = []
    for name, offset in sheets:
        cells, merged, pending = {}, [], None
        for rt, b, conts in biff_records(wb, offset):
            row, col = int.from_bytes(b[0:2], 'little'), int.from_bytes(b[2:4], 'little')
            if rt == 0x00FD:     # LABELSST
                cells[(row, col)] = sst[int.from_bytes(b[6:10], 'little')]
            elif rt == 0x0204:   # LABEL
                cells[(row, col)] = _unicode(b, 9, int.from_bytes(b[6:8], 'little'), b[8] & 1)[0]
            elif rt == 0x0203:   # NUMBER
                cells[(row, col)] = _num(struct.unpack('<d', b[6:14])[0])
            elif rt == 0x027E:   # RK
                cells[(row, col)] = _num(_rk(int.from_bytes(b[6:10], 'little')))
            elif rt == 0x00BD:   # MULRK
                for k in range((len(b) - 6) // 6):
                    cells[(row, col + k)] = _num(_rk(int.from_bytes(b[4 + 6 * k + 2:4 + 6 * k + 6], 'little')))
            elif rt == 0x0006:   # FORMULA: its cached result
                if b[12:14] == b'\xff\xff':
                    pending = (row, col) if b[6] == 0 else None
                    if b[6] == 1:
                        cells[(row, col)] = 'TRUE' if b[8] else 'FALSE'
                else:
                    cells[(row, col)] = _num(struct.unpack('<d', b[6:14])[0])
            elif rt == 0x0207 and pending:   # STRING, a formula's text result
                cells[pending] = _unicode(b, 3, int.from_bytes(b[0:2], 'little'), b[2] & 1)[0]
                pending = None
            elif rt == 0x00E5:   # MERGEDCELLS
                for k in range(int.from_bytes(b[0:2], 'little')):
                    merged.append(tuple(int.from_bytes(b[2 + 8 * k + 2 * i:4 + 8 * k + 2 * i], 'little') for i in range(4)))
        out.append((name, {k: v for k, v in cells.items() if v.strip()}, merged))
    return out


def _clean(s):
    return re.sub(r'\s+', ' ', s).strip()


def _is_num(s):
    return bool(re.fullmatch(r'-?[\d.]+(e[-+]?\d+)?', s.strip(), re.I))


def xls_text(data):
    """A legacy .xls as one line per cell, as for .xlsx: "row label | column header = value". Statistical tables put
    their column headers on several rows, with a heading merged across the columns it covers, so a column's header
    is every header row's text in that column (merged headings filled across their range), joined by " / ". The
    header rows are those above the first row with a text label in its first column and a number beside it; a row
    with text only in its first column is printed as it stands (a title, a note, a section heading), and a section
    heading prefixes the labels under it ("section > label"), since a table can repeat a label in each section."""
    out = []
    for name, cells, merged in xls_sheets(data):
        out.append(f'Sheet: {name}')
        if not cells:
            continue
        own = {r for r, c in cells if c}   # rows with a value of their own beyond the first column
        for r0, r1, c0, c1 in merged:   # fill merged ranges from their top-left cell
            v = cells.get((r0, c0))
            if v is not None:
                for r in range(r0, r1 + 1):
                    for c in range(c0, c1 + 1):
                        cells.setdefault((r, c), v)
        nrows = max(r for r, _ in cells) + 1
        ncols = max(c for _, c in cells) + 1
        rows = [[cells.get((r, c), '') for c in range(ncols)] for r in range(nrows)]
        first = next((i for i, r in enumerate(rows)
                      if r[0] and not _is_num(r[0]) and any(_is_num(x) for x in r[1:])), nrows)
        head = [r for i, r in enumerate(rows[:first]) if i in own]   # a title merged across the page is not a header
        headers = []
        for c in range(ncols):
            parts = []
            for r in head:
                t = _clean(r[c])
                if t and (not parts or parts[-1] != t) and not (_is_num(t) and c and r[0] == ''):
                    parts.append(t)
            headers.append(' / '.join(parts))
        last_head = max((i for i in range(first) if i in own), default=-1)
        section = ''
        for i, r in enumerate(rows[:first]):
            if r[0] and i not in own:
                out.append(_clean(r[0]))
                if i > last_head:   # a section heading just above the first data row
                    section = _clean(r[0])
        for i, r in enumerate(rows[first:], first):
            if not any(r):
                continue
            if r[0] and i not in own:
                out.append(_clean(r[0]))
                section = _clean(r[0]) if len(r[0]) < 80 and not r[0].lstrip().startswith(('[', '*', 'NOTE', 'SOURCE')) else section
                continue
            label = _clean(r[0])
            label = f'{section} > {label}' if section else label
            out += [f'{label} | {headers[c]} = {_clean(r[c])}' for c in range(1, ncols) if r[c]]
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('url')
    ap.add_argument('slug')
    ap.add_argument('publisher')
    ap.add_argument('--file', dest='upload', help='a copy Espen uploaded, saved under URL')
    ap.add_argument('--rights', help='the open license a non-government source states, e.g. "CC BY 4.0"')
    args = ap.parse_args()
    url, slug, publisher, upload = args.url, args.slug, args.publisher, args.upload
    host = urlparse(url).hostname or ''
    if host.endswith(PUBLIC_HOSTS):
        rights = args.rights or 'public domain (U.S. government work)'
    elif args.rights and OPEN.match(args.rights):
        rights = args.rights
    else:
        sys.exit(f'{host} is not a U.S. government host: give --rights with the open license it states, '
                 'or catalog it as a citation and quote it briefly (library/README.md)')
    # curl, with the environment's proxy and certificates; some government sites refuse other clients.
    data = (Path(upload).read_bytes() if upload else
            subprocess.check_output(['curl', '-sS', '-L', '--fail', '--max-time', '120', url]))
    kind = 'pdf' if data[:5] == b'%PDF-' else 'xlsx' if is_xlsx(data) else 'xls' if is_xls(data) else 'html'
    text = (xlsx_text(data) if kind == 'xlsx' else xls_text(data) if kind == 'xls' else
            pdf_text(data) if 'pdf' in kind or url.lower().endswith('.pdf') else html_text(data.decode('utf-8', 'replace')))
    retrieved = datetime.date.today().isoformat() + (' (copy uploaded by Espen)' if upload else '')
    header = (f'Source: {url}\nPublisher: {publisher}\nRetrieved: {retrieved}\n'
              f'Original SHA-256: {hashlib.sha256(data).hexdigest()}\n'
              f'Rights: {rights}\n'
              'Text version made by library/fetch_public.py; passages are verbatim.\n---\n')
    OUT.mkdir(exist_ok=True)
    (OUT / f'{slug}.txt').write_text(header + text)
    print(f'wrote library/text/{slug}.txt ({len(text):,} characters)')
