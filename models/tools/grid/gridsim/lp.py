"""A small sparse linear-program builder on HiGHS. Blocks of variables and rows are numpy index arrays."""
import numpy as np, highspy, scipy.sparse as sp
INF = highspy.kHighsInf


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

    def solve(s, threads=1, time=600, solver='ipm', crossover='off', tol=1e-6, log=False):
        A = sp.csc_matrix((np.concatenate(s.V), (np.concatenate(s.R), np.concatenate(s.C))), shape=(s.m, s.n)); A.sum_duplicates()
        h = highspy.Highs(); h.setOptionValue('output_flag', log); h.setOptionValue('threads', threads); h.setOptionValue('solver', solver); h.setOptionValue('run_crossover', crossover); h.setOptionValue('time_limit', float(time))
        h.setOptionValue('ipm_optimality_tolerance', tol)
        L = highspy.HighsLp(); L.num_col_ = s.n; L.num_row_ = s.m; L.col_cost_ = np.concatenate(s.c); L.col_lower_ = np.concatenate(s.lo); L.col_upper_ = np.concatenate(s.hi); L.row_lower_ = np.concatenate(s.rl); L.row_upper_ = np.concatenate(s.ru)
        L.a_matrix_.format_ = highspy.MatrixFormat.kColwise; L.a_matrix_.start_ = A.indptr; L.a_matrix_.index_ = A.indices; L.a_matrix_.value_ = A.data
        h.passModel(L); h.run(); s.status = h.modelStatusToString(h.getModelStatus()); S = h.getSolution(); s.x = np.array(S.col_value); s.z = np.array(S.col_dual); s.y = np.array(S.row_dual); s.obj = h.getInfo().objective_function_value; s.nnz = A.nnz
        if len(s.x) != s.n: raise RuntimeError('no solution: '+s.status)
        return s

    def val(s, name): return s.x[s.names[name]]
    def dual(s, name): return s.y[s.names['row:'+name]]
