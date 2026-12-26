/* The small grid model for design mode: a fixed system (what is built, where) run at least cost through a week or a typical year.
   It is the same model as gridsim/week.py, solved by the same solver (HiGHS 1.16.1). tests/test_web.py checks that the two agree.
   Runs as a Web Worker in the page and under Node in the tests. */
const TT = ['coal', 'coalccs', 'gascc', 'gascc_new', 'gasct', 'gasct_new', 'gasst', 'oil', 'gasccs'];
const CLS = {coal: 'coal', coalccs: 'coal', gascc: 'gascc', gascc_new: 'gascc', gasct: 'gasct', gasct_new: 'gasct', gasst: 'gasst', oil: 'oil', gasccs: 'gascc'};

function inputs(sy, sh, C) {
  const {T, N} = sh, Z = C.zones, out = {}, y = sy.year, f = y <= 2025 ? 1 : y >= 2035 ? .5 : 1-.05*(y-2025), mk = () => new Float64Array(N*T);
  const gp = mk(), load = mk(), must = mk(), vre = mk(), hy = mk(), g = C.gasAEO[sy.gas][y];
  for (let z = 0; z < N; z++) for (let t = 0; t < T; t++) {
    const k = z*T+t, m = sh.month[t]; gp[k] = Math.min(g[z]*(1+(C.gasRatio[z]-1)*f)*C.gasShape[z][m]*sh.gasx, 40);
    load[k] = sy.base[z]*sh.load[k]/8760+sy.dc[z]/8760+(sy.ev-C.ev25)*1.05e6*C.share[z]*sh.ev[t]+sy.hp*1.05e6*C.hpZ[z]*sh.hp[k]-sy.roof*1e3*C.roofZ[z]*sh.old.solar[k]/.82*.68;
    must[k] = sy.nuclear[z]*sh.av.nuclear[k]+sy.geo[z]*.9+C.imports[z][m]+C.must[z][m]+(z === C.ny ? 750 : 0)+(z === C.ma ? 720 : 0);
    for (const t2 of ['wind', 'solar', 'offwind']) vre[k] += sy.vre[t2][0][z]*sh.old[t2][k]+sy.vre[t2][1][z]*sh.new[t2][k];
    hy[k] = C.hydro[z][m];
  }
  const cap = {}, mc = {}, co2 = {}, V = C.vom, H = C.hr;
  for (const t of TT) {
    const c = cap[t] = mk(), q = mc[t] = mk(), e = co2[t] = new Float64Array(N), a = sh.av[CLS[t]];
    for (let z = 0; z < N; z++) {
      const sc = sy.sc[z], cf = C.coalFuel[z]*(1+.002*(y-2025));
      e[z] = {coal: H.coal[z]*.0957, coalccs: H.coal[z]*1.443*.0957*(1-sy.capt), gascc: H.gascc[z]*.05291, gascc_new: 6.4*.05291, gasct: H.gasct[z]*.05291, gasct_new: 9.5*.05291, gasst: H.gasst[z]*.05291, oil: H.oil[z]*.0742, gasccs: 7.1*.05291*.1}[t];
      for (let i = 0; i < T; i++) {
        const k = z*T+i, G = gp[k], gc = (hr, v) => hr*(G+.05291*sc)+v; c[k] = sy.cap[t][z]*a[k];
        q[k] = t === 'coal' ? H.coal[z]*(cf+.0957*sc)+V.coal : t === 'coalccs' ? H.coal[z]*1.443*(cf+.0957*((1-sy.capt)*sc+sy.capt*(25-sy.q45c)))+V.coal+6.2 : t === 'gascc' ? gc(H.gascc[z], V.gascc) : t === 'gascc_new' ? gc(6.4, V.gascc)
          : t === 'gasct' ? gc(H.gasct[z], V.gasct) : t === 'gasct_new' ? gc(9.5, V.gasct) : t === 'gasst' ? gc(H.gasst[z], V.gasst) : t === 'oil' ? H.oil[z]*(16.6+.0742*sc)+V.oil : 7.1*(G+.05291*(.1*sc+.9*(25-sy.q45g[z])))+V.gasccs;
      }
    }
  }
  return {load, must, vre, cap, mc, co2, hy, N, T};
}

function build(sy, q, sh, C) {
  const {N, T} = q, dt = 3, W = sh.wt, U = 1e-3, cost = [], lo = [], hi = [], st = [0], ri = [], va = []; let nr = 0; const rl = [], ru = [];
  const rows = (n, f) => { const a = nr; for (let i = 0; i < n; i++) { const [l, u] = f(i); rl.push(l*U); ru.push(u*U); } nr += n; return a; };
  const INF = Infinity, bal = rows(N*T, k => [q.load[k]-q.must[k], q.load[k]-q.must[k]]), nc = Math.max(...sh.cyc)+1, hb = new Float64Array(N*nc);
  for (let z = 0; z < N; z++) for (let t = 0; t < T; t++) hb[z*nc+sh.cyc[t]] += q.hy[z*T+t];
  const hyr = rows(N*nc, i => [0, hb[i]]), prev = []; const firstOf = {}, lastOf = {}; sh.cyc.forEach((c, t) => { if (!(c in firstOf)) firstOf[c] = t; lastOf[c] = t; }); sh.cyc.forEach((c, t) => prev.push(t === firstOf[c] ? lastOf[c] : t-1));
  const nxt = []; prev.forEach((p, t) => nxt[p] = t);
  const col = (c, l, u, ent) => { cost.push(c*1e-3); lo.push(l*U); hi.push(u === INF ? INF : u*U); for (const [r, v] of ent) { ri.push(r); va.push(v); } st.push(ri.length); return cost.length-1; };
  const ix = {p: [], v: [], x: [], u: [], h: [], f: [], c: [], d: []};
  for (const t of TT) for (let z = 0; z < N; z++) if (sy.cap[t][z] > .5) for (let i = 0; i < T; i++) { const k = z*T+i; ix.p.push([t, z, i, col(q.mc[t][k]*W[i], 0, q.cap[t][k], [[bal+k, 1]])]); }
  for (let z = 0; z < N; z++) for (let i = 0; i < T; i++) {
    const k = z*T+i; if (q.vre[k] > 0) ix.v.push([z, i, col(-.5*W[i], 0, q.vre[k], [[bal+k, 1]])]); const D0 = Math.max(q.load[k], 0); for (let s = 0; s < (nc === 1 ? 9 : 1); s++) ix.u.push([z, i, col((1e4+100*s)*W[i], 0, nc === 1 && s < 8 ? .03*D0 : D0, [[bal+k, 1]])]);      // in a week, each deeper slice of a shortage costs slightly more, so it is shared over hours and zones
    col(W[i], 0, INF, [[bal+k, -1]]);
    if (nc === 1 && sy.flex?.[z] > .5) ix.x.push([z, i, col(300*W[i], 0, sy.flex[z], [[bal+k, 1]])]);      // interruptible data centers turn down in a storm week
    if (C.hcap[z] > 0) ix.h.push([z, i, col(0, Math.min(.35*q.hy[k], C.hcap[z]), C.hcap[z], [[bal+k, 1], [hyr+z*nc+sh.cyc[i], 1]])]);
  }
  C.links.forEach((l, j) => { const F = l.f+sy.link[j], R = l.r+sy.link[j]; for (let i = 0; i < T; i++) { const c = (l.h+.02)*W[i], a = bal+l.a*T+i, b = bal+l.b*T+i; if (F > 0) ix.f.push([j, i, 1, col(c, 0, F, [[a, -1], [b, 1-l.loss]])]); if (R > 0) ix.f.push([j, i, -1, col(c, 0, R, [[b, -1], [a, 1-l.loss]])]); } });
  for (const [P, E, rt, lng] of [[sy.batt, sy.batt_mwh, C.rteB], [sy.psh, sy.psh.map(x => x*10), C.rteP], [sy.ldes, sy.ldes.map(x => x*100), .45, nc === 1]]) {      // hundred-hour storage starts a storm week full and need not refill by its end
    const s = Math.sqrt(rt); for (let z = 0; z < N; z++) if (P[z] > .5) { const K = rows(T, i => lng && i === 0 ? [E[z], E[z]] : [0, 0]); for (let i = 0; i < T; i++) { const k = bal+z*T+i; ix.c.push([z, i, col(.4*W[i], 0, P[z], [[k, -1], [K+i, -dt*s]])]); ix.d.push([z, i, col(.4*W[i], 0, P[z], [[k, 1], [K+i, dt/s]])]); col(0, 0, E[z], nxt[i] === i ? [] : lng && nxt[i] === 0 ? [[K+i, 1]] : [[K+i, 1], [K+nxt[i], -1]]); } }
  }
  return {ix, model: {numCols: cost.length, numRows: nr, colCost: Float64Array.from(cost), colLower: Float64Array.from(lo), colUpper: Float64Array.from(hi), rowLower: Float64Array.from(rl), rowUpper: Float64Array.from(ru), matrix: {format: 'csc', numRows: nr, numCols: cost.length, starts: Int32Array.from(st), indices: Int32Array.from(ri), values: Float64Array.from(va)}}};
}

function solveGrid(highs, sy, sh, C) {
  const q = inputs(sy, sh, C), {ix, model} = build(sy, q, sh, C), {N, T} = q, m = highs.createModel(model); let x, status, y;
  try { m.setOption?.('output_flag', false); const r = m.run?.() ?? m.solve?.(); const s = m.getSolution(); x = s.colValue; y = s.rowDual; status = String(r?.status ?? m.getModelStatus?.() ?? ''); } finally { m.dispose ? m.dispose() : m[Symbol.dispose]?.(); }
  const g = () => new Float64Array(N*T), o = {gen: {}, short: g(), flexed: g(), vre: g(), hydro: g(), charge: g(), discharge: g(), flow: C.links.map(() => new Float64Array(T)), load: q.load, must: q.must, status, vars: model.numCols}; for (const t of TT) o.gen[t] = g(); let co2 = 0, cost = 0; const v = j => x[j]*1e3;
  for (const [t, z, i, j] of ix.p) { const a = v(j); o.gen[t][z*T+i] = a; co2 += a*q.co2[t][z]*sh.wt[i]; cost += a*q.mc[t][z*T+i]*sh.wt[i]; }
  for (const [z, i, j] of ix.v) o.vre[z*T+i] = v(j); for (const [z, i, j] of ix.u) o.short[z*T+i] += v(j); for (const [z, i, j] of ix.x) o.flexed[z*T+i] = v(j); for (const [z, i, j] of ix.h) o.hydro[z*T+i] = v(j); for (const [k, i, s, j] of ix.f) o.flow[k][i] += s*v(j); for (const [z, i, j] of ix.c) o.charge[z*T+i] += v(j); for (const [z, i, j] of ix.d) o.discharge[z*T+i] += v(j);
  o.price = g(); for (let k = 0; k < N*T; k++) o.price[k] = y[k]*1e3/sh.wt[k % T]; o.co2 = co2/1e6; o.cost = cost/1e9; let a = 0, b = 0, vt = 0, vu = 0; for (let k = 0; k < N*T; k++) { const w = sh.wt[k % T]; a += o.short[k]*w; b += q.load[k]*w; vt += q.vre[k]*w; vu += o.vre[k]*w; } o.shortMWh = a; o.loadMWh = b; o.spill = vt-vu; o.vreAvail = q.vre; return o;
}

if (typeof importScripts === 'function') {
  let H = null, C = null; importScripts('highs.js');
  onmessage = async e => {
    const {id, sy, sh, constants} = e.data; try {
      if (constants) C = constants; if (!H) { postMessage({id, step: 'Loading the solver'}); const load = self.Module || self.loadHighs || self.highs; H = await load({locateFile: f => new URL(f, location.href).href}); }
      if (sy) { postMessage({id, step: 'Solving'}); postMessage({id, result: solveGrid(H, sy, sh, C)}); } else postMessage({id, ready: true});
    } catch (err) { postMessage({id, error: String(err && err.message || err)}); }
  };
} else if (typeof module !== 'undefined') module.exports = {inputs, build, solveGrid, TT};
