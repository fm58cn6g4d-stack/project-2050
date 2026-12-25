/* Any two scenarios side by side: the country by year, and region by region where the run has regional detail. */
const CMP = {a: 'plan', b: 'current', m: 'clean', y: 2035};
const CRNG = {demand: ['Demand grows', 'slower', 'faster'], gas: ['Gas prices', 'low', 'high'], capcost: ['Building costs', 'low', 'high'], build: ['Building limits', 'tighter', 'looser'], conn_growth_law: ['Grid connections grow', 'slower', 'faster'], conn_growth_baaja: ['The permitting law’s boost to connections', 'small', 'large'], wacc: ['Interest rates', 'low', 'high'], coal_stick_iou: ['Coal owners’ patience', 'short', 'long'], coal_pace: ['Coal plants close', 'at a typical pace', 'as fast as any region has'], coal_look_years: ['Coal owners look ahead', '3 years', '10 years'], build_look_years: ['Builders look ahead', '5 years', '15 years'], turbine_growth: ['Gas turbine output grows', 'slower', 'faster'], wind_growth: ['Wind industry grows', 'slower', 'faster'], wind_zone_growth: ['Wind in states new to it grows', 'slower', 'faster']};
const CREG = [['Clean share, %', z => z.gclean/Math.max(z.gall, .01)*100, 0], ['CO2, million tons', z => z.co2, 0], ['Coal, GW', z => z.c_coal, 0], ['Gas, GW', z => z.c_gas, 0], ['Wind and solar, GW', z => z.c_wind+z.c_solar, 0], ['Storage, GW', z => z.c_battery, 0]];

function cmpGroups() {   // every full run a person might want, in plain words
  const R = runs(), nm = k => POL.find(p => p.k === k).name, V = {}, out = [['Starting points', [['plan', 'The adopted plan'], ['current', 'Today’s law'], ['prebaaja', 'Before the 2026 permitting law'], ['mix', 'Your mix from the map']]]];
  for (const [k, l] of Object.entries(VARS)) for (const [v, n] of l) V[v] = `${nm(k)}: ${n}`; for (const [v, n] of Object.entries(IDEA)) V[v] = `The plan, with ${n}`;
  out.push(['Changes to the plan', Object.entries(V).filter(([v]) => R['plan~'+v]).map(([v, n]) => ['plan~'+v, n])], ['The plan without one policy', ACT.map(k => ['plan-'+k, 'Without: '+nm(k)])], ['Today’s law plus one policy', ACT.filter(k => k !== 'baaja').map(k => ['cl+'+k, 'Adding: '+nm(k)])]);
  const rg = Object.entries(CRNG).flatMap(([k, [n, lo, hi]]) => [['low', lo], ['high', hi]].map(([x, w]) => [`plan?${k}=${x}`, `${n}: ${w}`])); out.push(['The plan, if the world turns out differently', [...rg, ['plan?linedelay=4', 'Power lines take four years longer']]]);
  return out.map(([g, l]) => [g, l.filter(([id]) => id === 'mix' || R[id])]);
}
function cmpRun(id) {   // [run, exact, id]
  if (id !== 'mix') return {get: k => mOf(runs()[id], k), exact: true, id}; const q = curId(); return q && runs()[q] ? {get: k => mOf(runs()[q], k), exact: true, id: q} : {get: k => estimate(S.on, r => mOf(r, k)), exact: false, id: null};
}
async function cmpRegions(id) {   // zones added up to regions
  const d = await loadDetail(id), n = D.meta.regions.length, o = Array.from({length: n}, () => ({})); const K = ['co2', 'c_coal', 'c_gas', 'c_wind', 'c_solar', 'c_battery'], G = ['g_coal', 'g_gas', 'g_nuclear', 'g_hydro', 'g_wind', 'g_solar', 'g_other'];
  D.meta.zones.forEach((z, i) => { const r = o[z.r]; for (const k of K) r[k] = (r[k] || 0)+zAt(d, k, i, CMP.y); const g = G.reduce((s, k) => s+zAt(d, k, i, CMP.y), 0); r.gall = (r.gall || 0)+g; r.gclean = (r.gclean || 0)+zAt(d, 'clean', i, CMP.y)/100*g; }); return o;
}
let cmpN = 0;
async function compareView() {
  const el = $('#v-compare'), GR = cmpGroups(), name = id => GR.flatMap(g => g[1]).find(q => q[0] === id)?.[1] || id, sel = (k, l) => `<label for="c-${k}">${l}<select id="c-${k}">${GR.map(([g, L]) => `<optgroup label="${esc(g)}">${L.map(([id, n]) => `<option value="${esc(id)}" ${CMP[k] === id ? 'selected' : ''}>${esc(n)}</option>`).join('')}</optgroup>`).join('')}</select></label>`;
  const A = cmpRun(CMP.a), B = cmpRun(CMP.b), m = METRICS[CMP.m], ys = [2030, 2035, 2040, 2050], YR = D.surface.years, my = ++cmpN, u = m[1].includes('$') ? '' : m[1].trim() === '%' ? '%' : '', d = m[2];
  const T = ys.map(y => [A.get(CMP.m), B.get(CMP.m)].map(v => at(v, y))), diff = (a, b, q) => { const s = sgn(a-b, q); return s === 'no change' ? '0' : s; };
  el.innerHTML = `<div class="wrap"><div class="stack"><h2>Compare two scenarios</h2><p class="lead">Pick any two. Everything here comes from full runs of the model unless it says estimated.</p></div>
  <div class="ctl">${sel('a', 'First')}${sel('b', 'Second')}<label for="c-m">What to show<select id="c-m">${Object.entries(METRICS).map(([k, q]) => `<option value="${k}" ${k === CMP.m ? 'selected' : ''}>${q[0]}</option>`).join('')}</select></label><label for="c-y">Year for the details<select id="c-y">${YR.map(y => `<option ${y === CMP.y ? 'selected' : ''}>${y}</option>`).join('')}</select></label></div>
  ${A.exact && B.exact ? '' : '<p class="warn">Your mix from the map wasn’t run in full, so its numbers are estimated and it has no regional detail.</p>'}
  ${CMP.a === CMP.b ? '<p class="warn">Both sides show the same scenario. Pick a different one to see what changes.</p>' : ''}
  <div class="stack"><h3>${esc(m[0])}</h3><svg class="chart" id="c-ch" role="img" aria-label="${esc(m[0])} by year in both scenarios"></svg><p class="small"><span style="margin-right:14px"><i class="sw" style="background:var(--hydro)"></i>First: ${esc(name(CMP.a))}</span><span><i class="sw" style="background:var(--gas)"></i>Second: ${esc(name(CMP.b))}</span></p>
  ${table(['', ...ys.map(String)], [['First', ...T.map(q => fmt(q[0], d)+u)], ['Second', ...T.map(q => fmt(q[1], d)+u)], ['<b>Difference</b>', ...T.map(q => `<b>${diff(q[0], q[1], Math.max(d, CMP.m === 'clean' ? 1 : d))}</b>`)]], [1, 2, 3, 4])}<p class="note">In ${CMP.m === 'clean' ? 'percent of power; the difference is in points' : esc(m[3])}.</p></div>
  <div class="stack"><h3>Everything in ${CMP.y}</h3>${table(['', 'First', 'Second', 'Difference'], Object.entries(METRICS).map(([k, q]) => { const a = at(A.get(k), CMP.y), b = at(B.get(k), CMP.y), z = Math.max(q[2], k === 'clean' ? 1 : 0); return [`${esc(q[0])}, ${k === 'clean' ? '%' : esc(q[3])}`, fmt(a, q[2]), fmt(b, q[2]), diff(a, b, z)]; }), [1, 2, 3])}</div>
  <div class="stack" id="c-reg"></div></div>`;
  lineChart($('#c-ch'), YR, [{n: 'First', c: 'hydro', v: A.get(CMP.m)}, {n: 'Second', c: 'gas', v: B.get(CMP.m)}], {h: 280, d, u, xt: [2026, 2030, 2035, 2040, 2045, 2050], mark: CMP.y, right: 64});
  for (const k of ['a', 'b', 'm', 'y']) $('#c-'+k).onchange = async e => { CMP[k] = k === 'y' ? +e.target.value : e.target.value; await compareView(); $('#c-'+k).focus(); };
  const has = q => q.id && D.surface.detail[q.id], box = $('#c-reg'); if (!has(A) || !has(B)) { box.innerHTML = '<h3>By region</h3><p>One of these runs has no regional detail. The adopted plan, today’s law, single-policy runs and changes to the plan all do.</p>'; return; }
  box.innerHTML = '<h3>By region</h3><p>Loading the regions</p>'; let ra, rb; try { [ra, rb] = await Promise.all([cmpRegions(A.id), cmpRegions(B.id)]); } catch (e) { if (my === cmpN) box.innerHTML = '<h3>By region</h3><p class="warn">The regional numbers didn’t load. Check your connection and pick the scenario again.</p>'; return; } if (my !== cmpN) return;
  box.innerHTML = `<h3>By region, ${CMP.y}</h3><p class="small">Each cell shows the first scenario, then how far it is from the second.</p>${table(['Region', ...CREG.map(c => c[0])], D.meta.regions.map((r, i) => [esc(r.n), ...CREG.map(([, f, q]) => { const a = f(ra[i]), b = f(rb[i]), s = sgn(a-b, q); return `${fmt(a, q)} <span style="color:var(--soft);white-space:nowrap">(${s === 'no change' ? 'same' : s})</span>`; })]), CREG.map((_, i) => i+1))}`;
}
