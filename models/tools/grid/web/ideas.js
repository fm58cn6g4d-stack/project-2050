/* Tests on top of the adopted plan: choices the plan leaves open and ideas nobody has adopted. Each is run in the full model with the rest of the plan on. */
const IDEA = {
  'before_dec23': 'no December 23 decisions', 'idea=notexas': 'Texas turning the offer down', 'idea=midwest20': '20 GW of lines from the Midwest', 'idea=flexall': 'all unmatched data center use turning down', 'idea=flexnow': 'data centers connecting now covered too', 'idea=flexnowall': 'every new data center turning down first',
  'demand=pjm': 'demand growing as PJM forecasts', 'pps_year=2035': 'coal closed by 2035',
  'idea=conn2': 'connections growing 2 points faster', 'idea=conn4': 'connections growing 4 points faster', 'idea=conn6': 'connections growing 6 points faster', 'idea=connm2': 'connections growing 2 points slower',
  'idea=package4': 'faster connections (4 points) and every new data center turning down', 'idea=package6': 'faster connections (6 points) and every new data center turning down'
};
const TESTS = [
  ['Your December 23 decisions', 'These are now part of the adopted plan: one connection queue in more regions, the 35 GW where it pays, the Texas offer, and data centers that bring clean power or go first.', [
    ['before_dec23', 'The plan without them', 'What you would lose by leaving all of them out.', 'DEC-2026-12-23-01 to -04'],
    ['idea=notexas', 'Texas turns the offer down', 'Its 20 GW moves, mostly to lines from the Midwest to the Mid-Atlantic and New York.', 'CLI-10.04. Where the lines go is this model’s assumption'],
    ['idea=midwest20', '20 GW from the Midwest to the Mid-Atlantic', 'Federal regulators may raise this link from 8 GW to as much as 20.', 'CLI-6A.01']]],
  ['Data centers', 'The plan’s rule covers sites that connect after 2030, and assumes half of their use can be turned down.', [
    ['idea=flexall', 'All unmatched use turns down', 'The rule allows turning down all of the use a site hasn’t matched with new clean supply.', 'CLI-6A.03'],
    ['idea=flexnow', 'Cover sites connecting now', 'Applies the same rule to data centers that connect from 2027.', 'Not decided'],
    ['demand=pjm', 'Demand grows as PJM forecasts', 'PJM expects about 30 GW more peak demand in 2035 than the project’s forecast, mostly data centers.', 'PJM load forecast, January 2026']]],
  ['Two changes together', 'Faster connections help clean power most, and data centers turning down help the Mid-Atlantic most. These run both at once.', [
    ['idea=package4', 'Connections 4 points faster, every new data center turns down', 'Regions connect plants 4 points a year faster from 2029, and data centers connecting from 2027 can turn down all of their new use.', 'Not decided'],
    ['idea=package6', 'Connections 6 points faster, every new data center turns down', 'The same, with 6 points a year.', 'Not decided']]],
  ['A check on coal', 'The project’s own model has coal gone by 2035. This simulator keeps much of it as storm backup.', [
    ['pps_year=2035', 'Close all coal by 2035', 'Every unit without capture closes at the end of 2034, to see what steps in.', 'A check on this model, not a policy']]]
];
const DIAL = [['idea=connm2', -2], [null, 0], ['idea=conn2', 2], ['idea=conn4', 4], ['idea=conn6', 6]];

function ideasView() {
  const el = $('#v-ideas'), R = runs(), run = k => R[k ? 'plan~'+k : 'plan'], P = R.plan, g = (r, k, y) => at(mOf(r, k), y), pts = DIAL.filter(d => run(d[0]));
  const need = t => {   // how much faster connections must grow to reach a clean share in 2035, read between the runs
    for (let i = 1; i < pts.length; i++) {
      const a = g(run(pts[i-1][0]), 'clean', 2035), b = g(run(pts[i][0]), 'clean', 2035);
      if (a < t && b >= t) return pts[i-1][1]+(t-a)/(b-a)*(pts[i][1]-pts[i-1][1]);
    }
    return null;
  };
  const reach = t => {
    const n = need(t), here = g(P, 'clean', 2035);
    if (here >= t) return `The plan already passes ${t}%.`;
    return n == null ? `${t}% isn’t reached even at 6 points a year faster.` : `Reaching ${t}% takes growth ${fmt(n, 1)} points a year faster, every year from 2029.`;
  };
  const built = r => { let t = 0; for (let y = 2027; y <= 2035; y++) t += g(r, 'build_gas', y); return t; }, gas = r => { const s = sgn(built(r)-built(P), 0); return ['Gas plants built, 2027-35', s === 'no change' ? s : s+' GW']; };
  const card = ([k, n, d, src]) => {
    const r = run(k); if (!r) return '';
    const row = (m, y) => { const q = METRICS[m], s = sgn(g(r, m, y)-g(P, m, y), m === 'clean' ? 1 : q[2]); return [`${q[0]}, ${y}`, s === 'no change' ? s : `${s} ${q[3]}`]; };
    return `<div class="found"><h3>${esc(n)}</h3><p class="small">${esc(d)}</p>${dl([row('clean', 2035), row('clean', 2040), row('co2', 2035), row('cap_coal', 2035), gas(r), row('short', 2035), row('cost_mwh', 2035)])}<p class="note">${esc(src)}.</p><div><button data-idea="${k}">Show it on the map</button></div></div>`;
  };
  const bars = pts.map(([k, v]) => { const c = g(run(k), 'clean', 2035); return `<div class="bar"><span>${v === 0 ? '<b style="text-align:left">The plan as adopted</b>' : `${Math.abs(v)} points a year ${v > 0 ? 'faster' : 'slower'}`}</span><span class="t"><i style="left:0;width:${c}%;background:var(--${v === 0 ? 'ink' : 'hydro'});border-radius:0 4px 4px 0"></i></span><b>${fmt(c, 1)}%</b></div>`; }).join('');
  const rows = pts.map(([k, v]) => { const r = run(k); return [v === 0 ? 'As adopted' : (v > 0 ? '+' : '−')+Math.abs(v)+' points', fmt(at(r.nat.lim_conn, 2035)), fmt(g(r, 'clean', 2040))+'%', fmt(g(r, 'acp_twh', 2035)), fmt(g(r, 'cap_coal', 2035))]; });
  el.innerHTML = `<div class="wrap"><div class="stack"><h2>What if</h2><p class="lead">Changes on top of the adopted plan, each run in full to show what it would do.</p></div>
  <div class="stack"><h3>What if regions connected plants faster?</h3><p>This limit holds the plan back most, and it is the least certain number in the model. The plan reaches ${fmt(g(P, 'clean', 2035))}% clean in 2035. ${[70, 75, 80].map(reach).join(' ')}</p>
  <div class="cols"><div><h4>Clean share in 2035</h4>${bars}</div><div class="stack">${table(['', 'Can connect in 2035, GW', 'Clean, 2040', 'Bought out in 2035, TWh', 'Coal still open in 2035, GW'], rows, [1, 2, 3, 4])}<p class="note">Regions opened 49 GW in 2025, with batteries counted at half. From 2005 to 2025 that grew 6.4% a year.</p></div></div></div>
  ${TESTS.map(([t, d, c]) => `<div class="stack"><h3>${t}</h3><p>${d}</p><div class="cols">${c.map(card).join('')}</div></div>`).join('')}${D.regional ? regionalPart() : ''}</div>`;
  if ($('#rg-y')) $('#rg-y').onchange = e => { S.rgy = e.target.value; ideasView(); $('#rg-y').focus(); };
  $$('[data-idea]').forEach(b => b.onclick = () => { S.sel = null; $('#v-map').dataset.p = 'story'; phoneTabs(); S.on = new Set(POL.map(p => p.k)); S.variant = b.dataset.idea; if (S.year < 2035) setYear(2035); location.hash = 'map'; changed(); });
}

function regionalPart() {   // two independent models of the same plan, region by region
  const s = S.rgy || '35', y = '20'+s, R = D.regional, big = R.map(r => [r, r['here'+s].clean-r['draft'+s].clean]).sort((a, b) => Math.abs(b[1])-Math.abs(a[1])).slice(0, 3);
  const pair = (r, k) => `${fmt(r['here'+s][k])} <span style="color:var(--soft)">/ ${fmt(r['draft'+s][k])}</span>`;
  return `<div class="stack"><h3>Next to the regional design</h3><p>The regional design checked the same plan with a separate, simpler model: 14 regions and 13 weeks of 2025. Each cell shows this simulator first, then the regional design in gray. They differ most on ${big.map(([r, d]) => `${esc(r.n)} (${sgn(d)} points clean here)`).join(', ')}.</p>
  <div class="ctl"><label for="rg-y">Year<select id="rg-y"><option value="35" ${s === '35' ? 'selected' : ''}>2035</option><option value="40" ${s === '40' ? 'selected' : ''}>2040</option></select></label></div>
  ${table(['Region', 'Clean share, %', 'Power used, TWh', 'Solar, GW', 'Wind, GW', 'Storage, GW'], R.map(r => [esc(r.n), ...['clean', 'load', 'solar', 'wind', 'storage'].map(k => pair(r, k))]), [1, 2, 3, 4, 5])}
  <p class="note">Results for ${y}. The regional design must build all the wind, solar and storage in the project’s national model; this simulator builds what each region can connect. Region edges differ a little. The regional design uses your 35 GW layout in 2040 and its own cheapest one in 2035.</p></div>`;
}
