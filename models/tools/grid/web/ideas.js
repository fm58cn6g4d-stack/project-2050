/* Tests: Espen's December 23 answers on the regional design, and ideas nobody has adopted. Each is run in the full model with the rest of the plan on. */
const IDEA = {
  'idea=dec23': 'your December 23 choices', 'idea=queue_all': 'one connection queue in every region but Texas', 'idea=ties35': 'the 35 GW laid out as you chose', 'idea=dcflex50': 'data centers turning down first', 'pps_year=2035': 'coal closed by 2035',
  'idea=conn2': 'connections growing 2 points faster', 'idea=conn4': 'connections growing 4 points faster', 'idea=conn6': 'connections growing 6 points faster', 'idea=connm2': 'connections growing 2 points slower'
};
const CHOSEN = [
  ['dec23', 'All three together', 'The three changes below, at once, with everything else in the plan.', 'The Texas offer is assumed to be accepted'],
  ['queue_all', 'One connection queue beyond the grid operators', 'The permitting law gives grid-operator regions a single queue with a fixed fee. This extends it to the Southeast and the rest of the West from 2031. Texas stays out.', 'Your answer 2, new provision CLI-6A.04'],
  ['ties35', 'The 35 GW laid out as you chose', '20 GW on Texas’s borders, 8 GW from the Midwest to the Mid-Atlantic, 7 GW elsewhere, instead of the list federal reliability engineers drew up. The lines open in 2038-40 here, so nothing can change by 2035.', 'Your answers 1 and 3, CLI-6A.01 and CLI-10.04'],
  ['dcflex50', 'Data centers turn down first', 'From 2030, new data centers can cut half of their power use on the worst storm days. The other half of the rule, bringing new clean supply, isn’t tested here. It means fewer new gas plants, which leaves grid connections for solar. Coal then runs a little more, so CO2 barely moves.', 'Your answer 4, CLI-6A.03. Half is the regional design’s own test']
];
const COAL35 = ['pps_year=2035', 'Close all coal by 2035', 'The project’s own model has coal gone by 2035. This simulator keeps much of it as storm backup. Here every unit without capture closes at the end of 2034, to see what steps in.', 'A check on this model’s coal result, not a policy'];
const DIAL = [['connm2', -2], [null, 0], ['conn2', 2], ['conn4', 4], ['conn6', 6]];

function ideasView() {
  const el = $('#v-ideas'), R = runs(), run = k => R[k ? 'plan~'+(k.includes('=') ? k : 'idea='+k) : 'plan'], P = R.plan, g = (r, k, y) => at(mOf(r, k), y), pts = DIAL.filter(d => run(d[0]));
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
  el.innerHTML = `<div class="wrap"><div class="stack"><h2>Changes to test</h2><p class="lead">Changes on top of the adopted plan, each run in full to show what it would do.</p></div>
  <div class="stack"><h3>What if regions connected plants faster?</h3><p>This limit holds the plan back most, and it is the least certain number in the model. The plan reaches ${fmt(g(P, 'clean', 2035))}% clean in 2035. ${[70, 75, 80].map(reach).join(' ')}</p>
  <div class="cols"><div><h4>Clean share in 2035</h4>${bars}</div><div class="stack">${table(['', 'Can connect in 2035, GW', 'Clean, 2040', 'Bought out in 2035, TWh', 'Coal still open in 2035, GW'], rows, [1, 2, 3, 4])}<p class="note">Regions opened 49 GW in 2025, with batteries counted at half. From 2005 to 2025 that grew 6.4% a year.</p></div></div></div>
  <div class="stack"><h3>Your December 23 choices</h3><p>You said yes to these on the regional design. They aren’t in the plan’s official text yet, so “The adopted plan” on the map leaves them out.</p><div class="cols">${CHOSEN.map(card).join('')}</div></div>
  <div class="stack"><h3>A check on coal</h3><div class="cols">${card(COAL35)}</div></div>${D.regional ? regionalPart() : ''}</div>`;
  if ($('#rg-y')) $('#rg-y').onchange = e => { S.rgy = e.target.value; ideasView(); $('#rg-y').focus(); };
  $$('[data-idea]').forEach(b => b.onclick = () => { S.sel = null; $('#v-map').dataset.p = 'story'; phoneTabs(); S.on = new Set(POL.map(p => p.k)); S.variant = b.dataset.idea.includes('=') ? b.dataset.idea : 'idea='+b.dataset.idea; if (S.year < 2035) setYear(2035); location.hash = 'map'; changed(); });
}

function regionalPart() {   // two independent models of the same plan, region by region
  const s = S.rgy || '35', y = '20'+s, R = D.regional, big = R.map(r => [r, r['here'+s].clean-r['draft'+s].clean]).sort((a, b) => Math.abs(b[1])-Math.abs(a[1])).slice(0, 3);
  const pair = (r, k) => `${fmt(r['here'+s][k])} <span style="color:var(--soft)">/ ${fmt(r['draft'+s][k])}</span>`;
  return `<div class="stack"><h3>Next to the regional design</h3><p>The regional design checked the same plan with a separate, simpler model: 14 regions and 13 weeks of 2025. Each cell shows this simulator first, then the regional design in gray. They differ most on ${big.map(([r, d]) => `${esc(r.n)} (${sgn(d)} points clean here)`).join(', ')}.</p>
  <div class="ctl"><label for="rg-y">Year<select id="rg-y"><option value="35" ${s === '35' ? 'selected' : ''}>2035</option><option value="40" ${s === '40' ? 'selected' : ''}>2040</option></select></label></div>
  ${table(['Region', 'Clean share, %', 'Power used, TWh', 'Solar, GW', 'Wind, GW', 'Storage, GW'], R.map(r => [esc(r.n), ...['clean', 'load', 'solar', 'wind', 'storage'].map(k => pair(r, k))]), [1, 2, 3, 4, 5])}
  <p class="note">Results for ${y}. The regional design must build all the wind, solar and storage in the project’s national model; this simulator builds what each region can connect. Region edges differ a little. The regional design uses your 35 GW layout in 2040 and its own cheapest one in 2035.</p></div>`;
}
