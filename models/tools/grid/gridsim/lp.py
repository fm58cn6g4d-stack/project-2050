"""A small sparse linear-program builder on HiGHS. Blocks of variables and rows are numpy index arrays."""
import numpy as np, highspy, scipy.sparse as sp
INF = highspy.kHighsInf
_ST = {int(k): k for k in (highspy.HighsBasisStatus.kLower, highspy.HighsBasisStatus.kBasic, highspy.HighsBasisStatus.kUpper, highspy.HighsBasisStatus.kZero, highspy.HighsBasisStatus.kNonbasic)}


class LP:
    def __init__(s): s.n = s.m = 0; s.c = []; s.lo = []; s.hi = []; s.R = []; s.C = []; s.V = []; s.rl = []; s.ru = []; s.names = {}

    def var(s, name, shape, lo=0., hi=INF, cost=0.):
        k = int(np.prod(shape)); ix = np.arange(s.n, s.n+k).reshape(shape); s.n += k; s.names[name] = ix
        for a, v in ((s.lo, lo), (s.hi, hi), (s.c, cost)): a.append(np.broadcast_to(np.asarray(v, float), shape).ravel())
        return ix

    def rows(s, name, shape, lo, hi):
        k = int(np.prod(shape)); ix = np.arange(s.m, s.m+k).reshape(shape); s.m += k; s.names['row:'+name] = ix
        for a, v in ((s.rl, lo), (s.ru, hi)): a.append(np.broadcast_to(np.asarray(v, float), shape).ravel())
        return ix

    def add(s, r, c, v):
        r, c, v = np.broadcast_arrays(r, c, np.asarray(v, float)); s.R.append(r.ravel()); s.C.append(c.ravel()); s.V.append(v.ravel())

    def solve(s, threads=1, time=600, solver='ipm', crossover='off', tol=1e-6, log=False, basis=None):
        A = sp.csc_matrix((np.concatenate(s.V), (np.concatenate(s.R), np.concatenate(s.C))), shape=(s.m, s.n)); A.sum_duplicates(); s.A = A
        h = highspy.Highs(); h.setOptionValue('output_flag', log); h.setOptionValue('threads', threads); h.setOptionValue('solver', solver); h.setOptionValue('run_crossover', crossover); h.setOptionValue('time_limit', float(time))
        h.setOptionValue('ipm_optimality_tolerance', tol)
        L = highspy.HighsLp(); L.num_col_ = s.n; L.num_row_ = s.m; u = 1e-3; L.col_cost_ = np.concatenate(s.c)*1e-3; L.col_lower_ = np.concatenate(s.lo)*u; L.col_upper_ = np.concatenate(s.hi)*u; L.row_lower_ = np.concatenate(s.rl)*u; L.row_upper_ = np.concatenate(s.ru)*u
        L.a_matrix_.format_ = highspy.MatrixFormat.kColwise; L.a_matrix_.start_ = A.indptr; L.a_matrix_.index_ = A.indices; L.a_matrix_.value_ = A.data
        h.passModel(L)
        if basis is not None and len(basis[0]) == s.n and len(basis[1]) == s.m:
            b = highspy.HighsBasis(); b.col_status = [_ST[k] for k in basis[0]]; b.row_status = [_ST[k] for k in basis[1]]; b.valid = True; h.setBasis(b)
        h.run(); B = h.getBasis(); s.basis = (np.array([int(k) for k in B.col_status], 'i1'), np.array([int(k) for k in B.row_status], 'i1')) if solver == 'simplex' or crossover == 'on' else None; s.iters = h.getInfo().simplex_iteration_count; s.status = h.modelStatusToString(h.getModelStatus()); S = h.getSolution(); s.x = np.array(S.col_value)*1e3; s.z = np.array(S.col_dual)*1e3; s.y = np.array(S.row_dual)*1e3; s.obj = h.getInfo().objective_function_value*1e6; s.nnz = A.nnz
        if len(s.x) != s.n and s.status != 'Time limit reached': raise RuntimeError('no solution: '+s.status)
        return s

    def used(s, name): return s.A[s.names['row:'+name].ravel()]@s.x
    def val(s, name): return s.x[s.names[name]]
    def dual(s, name): return s.y[s.names['row:'+name]]
