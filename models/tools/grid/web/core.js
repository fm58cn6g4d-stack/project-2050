/* Shared state, data loading, and the numbers behind every view.
   Runs come from the reference model (gridsim/). A policy mix that was run is shown exactly; any other mix is estimated from the single and pair runs. */
const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
const fmt = (v, d = 0) => v == null || Number.isNaN(v) ? '–' : (Object.is(Math.round(v*10**d)/10**d, -0) ? 0 : v).toLocaleString('en-US', {maximumFractionDigits: d, minimumFractionDigits: d});
const sgn = (v, d = 0) => { const r = +v.toFixed(d); return r === 0 ? 'no change' : (r > 0 ? '+' : '−')+fmt(Math.abs(r), d); };
const D = {}, S = {year: 2026, on: null, variant: null, layer: 'clean', show: {coal: true, build: true, lines: true, flow: false, plants: false, geology: false, wires: true}, sel: null, playing: false};
const FUEL = [['coal', 'Coal'], ['hydro', 'Hydro'], ['gas', 'Gas'], ['nuclear', 'Nuclear'], ['wind', 'Wind'], ['solar', 'Solar'], ['battery', 'Storage'], ['other', 'Other']];
const css = v => getComputedStyle(document.documentElement).getPropertyValue(v).trim();
const probe = document.createElement('i'); probe.hidden = true; document.documentElement.append(probe);
const col = v => { probe.style.color = `var(--${v})`; return getComputedStyle(probe).color; };
const calm = () => matchMedia('(prefers-reduced-motion:reduce)').matches;

async function get(url, on) {
  const r = await fetch(url); if (!r.ok) throw new Error(`${url} did not load (${r.status})`);
  if (!on || !r.body) return r.json(); const rd = r.body.getReader(), parts = []; let n = 0;
  for (;;) { const {done, value} = await rd.read(); if (done) break; parts.push(value); n += value.length; on(n); }
  return JSON.parse(await new Blob(parts).text());
}

/* ---- scenarios */
const NOOP = new Set(['certfix']);
let POL = [], ACT = [];
const setKey = on => { // the name of an exact run for this policy mix, if there is one
  const a = ACT.filter(k => on.has(k)), off = ACT.filter(k => !on.has(k)); let n = null;
  if (!off.length) n = 'plan'; else if (!a.length) n = 'prebaaja'; else if (a.length === 1 && a[0] === 'baaja') n = 'current';
  else if (off.length <= 3) n = 'plan-'+off.join('-'); else if (on.has('baaja') && a.length <= 4) n = 'cl+'+a.filter(k => k !== 'baaja').join('+');
  return n && D.surface.runs[n]?.nat.clean.length === D.surface.years.length ? n : null;
};
const VARS = {
  price: [['price_scale=0.5', 'Half the price'], ['price_scale=1.5', 'Half again as high'], ['price_first=2033', 'Starts in 2033'], ['price_repeal=2033', 'Repealed from 2033'], ['expect_share=0.5', 'Owners count on half its rise'], ['expect_share=0.0', 'Owners look only at this year’s price']],
  ces: [['ces=70_90', '70% in 2035, 90% in 2040'], ['ces_cap=20.0', '$20 payment cap'], ['ces_cap=80.0', '$80 payment cap'], ['ces_first=2033', 'First year 2033']],
  credits: [['credits_from=2031.0', 'Law passes in 2031']], pps: [['pps_year=2035', 'Coal ends by 2035'], ['pps_year=2045', 'Coal ends by 2045'], ['coal_early=True', 'Coal owners give notice as soon as the carbon price is law'], ['switch_end=2045', 'Switched plants stop burning gas in 2045']], gridlaw: [['gridlaw_gw=17.5', 'Half as much'], ['gridlaw_gw=70.0', 'Twice as much'], ['idea=notexas', 'Texas turns the offer down'], ['idea=midwest20', '20 GW from the Midwest']], largeload: [['idea=flexall', 'All unmatched use turns down'], ['idea=flexnow', 'Also covers sites connecting now']],
  builder: [['builder_first=2039', 'First power 2039']], ccs45q: [['capture=0.9', 'Capture reaches 90%']], delivery: [['delivery_lead=1', 'A year earlier'], ['delivery_lead=2', 'Two years earlier']], refi: [['switch_loan=False', 'No federal loans for plants that switch to gas'], ['loan_dates=False', 'Loans without closing dates']], staffing: [['staffing=E', 'Early path, from 2027']]
};
const runs = () => D.surface.runs;
/* the estimate for a mix that wasn't run: start from the nearer of today's law and the full plan, add each policy's own effect, each pair's overlap, then what threes add beyond their pairs */
function estimate(on, pick) {
  const a = ACT.filter(k => k !== 'baaja' && on.has(k)), off = ACT.filter(k => !on.has(k)), R = runs(), g = n => R[n] && pick(R[n]); const add = (x, y, s = 1) => x.map((v, i) => v+s*y[i]), sub = (x, y) => x.map((v, i) => v-y[i]);
  const expand = (base, list, one, two, three) => { const b = g(base); if (!b) return null; let o = b.slice(); const d = {}; for (const k of list) { const r = g(one(k)); if (!r) return null; d[k] = sub(r, b); o = add(o, d[k]); } for (let i = 0; i < list.length; i++) for (let j = i+1; j < list.length; j++) { const r = g(two(list[i], list[j])); if (r) { const e = b.map((_, t) => { const q = Math.min(t, r.length-1); return r[q]-b[q]-d[list[i]][q]-d[list[j]][q]; }); o = add(o, d[i+' '+j] = e); } }
    for (let i = 0; i < list.length; i++) for (let j = i+1; j < list.length; j++) if (d[i+' '+j]) for (let k = j+1; k < list.length; k++) { const r = g(three(list[i], list[j], list[k])), p = [d[i+' '+j], d[i+' '+k], d[j+' '+k]]; if (r && r.length === b.length && p[1] && p[2]) o = o.map((v, t) => v+r[t]-b[t]-d[list[i]][t]-d[list[j]][t]-d[list[k]][t]-p[0][t]-p[1][t]-p[2][t]); } return o; };
  const P = expand('plan', off, k => 'plan-'+k, (i, j) => `plan-${i}-${j}`, (i, j, k) => `plan-${i}-${j}-${k}`), C = on.has('baaja') ? expand('current', a, k => 'cl+'+k, (i, j) => `cl+${i}+${j}`, (i, j, k) => `cl+${i}+${j}+${k}`) : null;
  if (!C) return P; if (!P) return C; const wc = 1/(a.length*a.length+.01), wp = 1/(off.length*off.length+.01); return P.map((v, i) => (v*wp+C[i]*wc)/(wp+wc));
}
const curId = () => S.variant ? 'plan~'+S.variant : setKey(S.on);
const isPlanSet = () => ACT.every(k => S.on.has(k));
/* a yearly series for the whole country or one region, exact or estimated */
function series(key, reg = null, id = curId()) {
  const pick = r => reg == null ? r.nat[key] : r.reg[key].map(v => v[reg]); if (id && runs()[id]) return pick(runs()[id]); return estimate(S.on, pick);
}
const BASE = id => (key, reg = null) => series(key, reg, id);
const cl = BASE('current'), plan = BASE('plan');
function at(arr, y = S.year) { const Y = D.surface.years; if (!arr) return NaN; if (y <= Y[0]) return arr[0]; for (let i = 1; i < Y.length; i++) if (y <= Y[i]) return arr[i-1]+(arr[i]-arr[i-1])*(y-Y[i-1])/(Y[i]-Y[i-1]); return arr[arr.length-1]; }
const yi = (y = S.year) => { const Y = D.surface.years; let k = 0; Y.forEach((v, i) => { if (v <= y) k = i; }); return k; };

const holds = (y = S.year) => { const id = curId(); return runs()[id && runs()[id] ? id : detailId()[0]].reg.hold[yi(y)]; };   // what holds each region back; a mix that wasn't run shows its nearest full run
/* zone detail for the map: exact when the run has it, else the nearest run that does, and the page says so */
const detail = {};
function detailId() { const id = curId(); if (id && D.surface.detail[id]) return [id, true]; const a = ACT.filter(k => k !== 'baaja' && S.on.has(k)), off = ACT.filter(k => !S.on.has(k)); if (off.length <= a.length) { const k = off.map(k => 'plan-'+k).filter(k => D.surface.detail[k])[0]; return [k || 'plan', false]; } const k = a.map(k => 'cl+'+k).filter(k => D.surface.detail[k])[0]; return [S.on.has('baaja') ? (k || 'current') : 'prebaaja', false]; }
async function loadDetail(id) { if (!detail[id]) detail[id] = get(`data/s/${D.surface.detail[id]}.json`).catch(e => { delete detail[id]; throw e; }); return detail[id]; }
const zAt = (Z, key, z, y = S.year) => at(Z.z[key].map(r => r[z]), y);

/* coal units: what each is doing in a year */
const CST = {run: 'Running', held: 'Kept open by federal order', soon: 'Closing', closed: 'Closed', gas: 'Burning gas instead', ccs: 'Capturing carbon', build: 'Adding capture'};
function coalState(d, i, y) { const c = d.coal[i], u = D.meta.coal[i], h = D.meta.held[u.pid+'|'+u.g]; if (c[2] != null) return y >= c[2] ? 'ccs' : y >= c[2]-7 ? 'build' : 'run'; if (c[0] != null && c[0] <= y+.5) return c[1] ? 'gas' : 'closed'; if (h && y < 2029) return 'held'; if (c[0] != null && c[0] <= y+2.5) return 'soon'; return 'run'; }
const STG = ['need identified', 'cost shared', 'permits', 'equipment ordered', 'construction', 'energized'];
const STN = {'need identified': 'Being planned', 'cost shared': 'Sharing the cost', permits: 'In permitting', 'equipment ordered': 'Equipment ordered', construction: 'Being built', energized: 'Carrying power', stalled: 'Stalled', none: 'Not started', cancelled: 'Cancelled'};
function lineStage(l, y) { if (l.s === 'cancelled') return 'cancelled'; if (l.d != null && l.d <= y+.5) return 'energized'; if (l.st && l.st > y) return 'none'; if (l.s === 'stalled') return 'stalled'; if (l.d == null) return l.stage || 'need identified'; let s = l.o === 'named' ? l.stage : 'need identified'; for (const k of STG) if (l.c[k] != null && l.c[k] <= y+.5) s = k; return s === 'energized' ? 'construction' : s; }
const HOLDN = {none: 'Nothing: more wouldn’t pay', conn: 'Grid connection', crew: 'Line crews and builders', equip: 'Transformers and switchgear', turbine: 'Gas turbines', wind: 'Wind industry size', siting: 'Local siting limits', permits: 'Power lines waiting on permits'};
const HOLDL = {none: '–', conn: 'G', crew: 'C', equip: 'E', turbine: 'T', wind: 'W', siting: 'S', permits: 'P'};
const HOLDC = {none: 'land', conn: 'hydro', crew: 'gas', equip: 'nuclear', turbine: 'coal', wind: 'wind', siting: 'solar', permits: 'battery'};
const HOLDT = {none: 'Developers could build more here, but at these prices it would not earn its cost.', conn: 'More plants would pay their way, but the region can only study and connect so many each year.', crew: 'Electricians and line workers are fully booked nationwide, so regions compete for them.', equip: 'Large transformers and switchgear are sold out nationwide.', turbine: 'Gas turbine makers are sold out, so new gas plants wait.', wind: 'Wind building can only grow so fast from today’s small base.', siting: 'The best sites are used up or closed off by local rules, or the area is new to wind and can only build it up slowly.', permits: 'Cheaper power sits next door, but the line to bring it is still in permitting or stalled.'};

/* ---- small chart helpers */
function areaChart(el, xs, sers, o = {}) {
  const w = el.clientWidth || 320, h = o.h || 170, L = o.left ?? 38, B = 22, T0 = 8, R = o.right ?? 4, tot = xs.map((_, i) => sers.reduce((a, s) => a+Math.max(0, s.v[i]), 0)), mx = o.max || Math.max(...tot, ...(o.line || [0]))*1.04, X = i => L+(w-L-R)*(xs[i]-xs[0])/(xs[xs.length-1]-xs[0]), Y = v => T0+(h-T0-B)*(1-v/mx); let acc = xs.map(() => 0), out = '';
  for (const t of ticks(0, mx, 4)) out += `<line x1="${L}" x2="${w-R}" y1="${Y(t)}" y2="${Y(t)}" stroke="var(--rule)"/><text x="${L-6}" y="${Y(t)+4}" text-anchor="end">${fmt(t)}</text>`;
  for (const s of sers) { const nx = acc.map((a, i) => a+Math.max(0, s.v[i])); out += `<path d="M${xs.map((_, i) => `${X(i).toFixed(1)},${Y(nx[i]).toFixed(1)}`).join('L')}L${xs.map((_, i) => `${X(xs.length-1-i).toFixed(1)},${Y(acc[xs.length-1-i]).toFixed(1)}`).join('L')}Z" fill="var(--${s.c})" stroke="var(--panel)" stroke-width="1"/>`; acc = nx; }
  if (o.line) out += `<path d="M${o.line.map((v, i) => `${X(i).toFixed(1)},${Y(v).toFixed(1)}`).join('L')}" fill="none" stroke="var(--ink)" stroke-width="2"/>`;
  for (const [i, l] of o.xt || []) out += `<text x="${X(i)}" y="${h-5}" text-anchor="middle">${l}</text>`; if (o.mark != null) { const x = L+(w-L-R)*(o.mark-xs[0])/(xs[xs.length-1]-xs[0]); out += `<line x1="${x}" x2="${x}" y1="${T0}" y2="${h-B}" stroke="var(--hot)" stroke-width="2"/>`; }
  el.setAttribute('viewBox', `0 0 ${w} ${h}`); el.setAttribute('height', h); el.innerHTML = out+`<rect x="${L}" y="0" width="${w-L-R}" height="${h-B}" fill="transparent"/>`;
  el.onpointermove = e => { const b = el.getBoundingClientRect(), v = xs[0]+(e.clientX-b.left-L)/(w-L-R)*(xs[xs.length-1]-xs[0]); let k = 0; xs.forEach((x, i) => { if (Math.abs(x-v) < Math.abs(xs[k]-v)) k = i; }); tip(e, `<b>${o.xn ? o.xn(k) : xs[k]}</b><br>${sers.filter(s => s.v[k] > .05).reverse().map(s => `${esc(s.n)}: ${fmt(s.v[k], o.d ?? 0)}`).join('<br>')}${o.line ? `<br>${esc(o.ln || 'Demand')}: ${fmt(o.line[k], o.d ?? 0)}` : ''}${o.u ? `<br>${o.u}` : ''}`); }; el.onpointerleave = () => tip();
}
function lineChart(el, xs, sers, o = {}) {
  const w = el.clientWidth || 320, h = o.h || 170, L = o.left ?? 38, R = o.right ?? 92, B = 22, T0 = 10, all = sers.flatMap(s => s.v).filter(v => v != null), mn = o.min ?? Math.min(0, ...all), mx = o.max ?? (Math.max(...all)*1.06 || 1), X = x => L+(w-L-R)*(x-xs[0])/(xs[xs.length-1]-xs[0]), Y = v => T0+(h-T0-B)*(1-(v-mn)/(mx-mn)); let out = '';
  for (const t of ticks(mn, mx, 4)) out += `<line x1="${L}" x2="${w-R}" y1="${Y(t)}" y2="${Y(t)}" stroke="var(--rule)"/><text x="${L-6}" y="${Y(t)+4}" text-anchor="end">${fmt(t)}</text>`;
  if (o.band) out += `<path d="M${xs.map((x, i) => `${X(x)},${Y(o.band[1][i])}`).join('L')}L${[...xs].reverse().map((x, i) => `${X(x)},${Y(o.band[0][xs.length-1-i])}`).join('L')}Z" fill="var(--hydro)" opacity=".18"/>`;
  const ends = sers.map(s => ({s, y: Y(s.v[s.v.length-1])})).sort((a, b) => a.y-b.y); ends.forEach((e, i) => { if (i && e.y-ends[i-1].y < 15) e.y = ends[i-1].y+15; });
  for (const s of sers) out += `<path d="M${s.v.map((v, i) => `${X(xs[i]).toFixed(1)},${Y(v).toFixed(1)}`).join('L')}" fill="none" stroke="var(--${s.c})" stroke-width="${s.w || 2.5}" ${s.dash ? `stroke-dasharray="${s.dash}"` : ''} stroke-linejoin="round"/>`;
  for (const [x, v] of o.pts || []) out += `<circle cx="${X(x)}" cy="${Y(v)}" r="5" fill="var(--panel)" stroke="var(--ink)" stroke-width="2"/>`; for (const e of ends) out += `<text class="s" x="${w-R+6}" y="${e.y+4}">${esc(e.s.n)}</text>`; for (const x of o.xt || [2030, 2040, 2050]) out += `<text x="${X(x)}" y="${h-5}" text-anchor="middle">${x}</text>`; if (o.mark != null) out += `<line x1="${X(o.mark)}" x2="${X(o.mark)}" y1="${T0}" y2="${h-B}" stroke="var(--hot)" stroke-width="2"/>`;
  el.setAttribute('viewBox', `0 0 ${w} ${h}`); el.setAttribute('height', h); el.innerHTML = out+`<rect x="${L}" y="0" width="${w-L-R}" height="${h-B}" fill="transparent"/>`;
  el.onpointermove = e => { const b = el.getBoundingClientRect(), v = xs[0]+(e.clientX-b.left-L)/(w-L-R)*(xs[xs.length-1]-xs[0]); let k = 0; xs.forEach((x, i) => { if (Math.abs(x-v) < Math.abs(xs[k]-v)) k = i; }); tip(e, `<b>${xs[k]}</b><br>${sers.map(s => `${esc(s.n)}: ${fmt(s.v[k], o.d ?? 0)}${o.u || ''}`).join('<br>')}`); }; el.onpointerleave = () => tip();
}
function ticks(a, b, n) { const r = (b-a)/n, p = 10**Math.floor(Math.log10(r)), s = [1, 2, 2.5, 5, 10].map(k => k*p).find(k => k >= r) || p*10, o = []; for (let v = Math.ceil(a/s)*s; v <= b+1e-9; v += s) o.push(+v.toFixed(6)); return o; }
function tip(e, html) { const t = $('#tip'); if (!e) { t.style.opacity = 0; return; } if (t.parentElement !== document.body) { document.body.append(t); t.style.position = 'fixed'; t.style.zIndex = 30; } t.innerHTML = html; t.style.opacity = 1; const w = t.offsetWidth, h = t.offsetHeight; t.style.left = Math.max(6, Math.min(innerWidth-w-6, e.clientX+14))+'px'; t.style.top = Math.max(6, e.clientY-h-12 < 6 ? e.clientY+18 : e.clientY-h-12)+'px'; }
const say = t => { $('#live').textContent = t; };
const table = (head, rows, num = []) => `<div class="tw"><table><thead><tr>${head.map((h, i) => `<th${num.includes(i) ? ' class="n"' : ''} scope="col">${esc(h)}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${r.map((c, i) => `<td${num.includes(i) ? ' class="n"' : ''}>${c}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
