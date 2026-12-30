// Works every control on the page at phone and laptop sizes, light and dark, and reports errors, sideways scroll, small targets and small text.
//   python3 -m http.server -d web 8000 &   then   node tests/page.js http://localhost:8000/ [folder for screenshots]
const {chromium} = require('playwright');
const url = process.argv[2] || 'http://localhost:8000/', dir = process.argv[3], bad = [];
let steps = 0;

// runs in the page
function inspect() {
  const o = [], vis = e => { const b = e.getBoundingClientRect(); return b.width > 0 && b.height > 0 && getComputedStyle(e).visibility !== 'hidden'; };
  if (document.documentElement.scrollWidth > innerWidth+1) o.push('sideways scroll '+document.documentElement.scrollWidth);
  for (const e of document.querySelectorAll('button,select,input,summary,nav a')) {
    if (!vis(e) || e.closest('#mx')) continue;
    const box = (e.type === 'checkbox' && e.closest('label') || e).getBoundingClientRect();
    if (box.height < 43.5) o.push(`target ${Math.round(box.height)}px high: ${(e.id || e.textContent || e.className).slice(0, 40)}`);
  }
  for (const e of document.querySelectorAll('main *,header *')) {
    if (vis(e) && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && parseFloat(getComputedStyle(e).fontSize) < 13) o.push(`text ${getComputedStyle(e).fontSize}: ${e.textContent.trim().slice(0, 30)}`);
  }
  const m = document.querySelector('main').innerText.match(/.{0,40}\b(NaN|undefined|null|Infinity)\b.{0,30}/);
  if (m) o.push('bad value: '+m[0]);
  return [...new Set(o)].slice(0, 6);
}

async function menus(p, tag) {   // every choice a menu offers must be a run the page holds
  const miss = await p.evaluate(() => { const R = D.surface.runs, a = Object.values(VARS).flat().map(v => v[0]).concat(TESTS.flatMap(t => t[2]).map(c => c[0]), DIAL.map(d => d[0]).filter(Boolean)).map(v => 'plan~'+v).concat(PJL.map(l => l[0]), PJB.map(l => l[0])); return [...new Set(a)].filter(x => !R[x] || !(D.surface.detail[x])); });
  for (const x of miss) bad.push(`${tag} menu offers a run the page doesn’t have: ${x}`);
}

async function run(b, w, h, scheme) {
  const tag = `${w}-${scheme}`, p = await b.newPage({viewport: {width: w, height: h}, colorScheme: scheme, reducedMotion: 'reduce'});
  p.on('pageerror', e => bad.push(`${tag} error: ${e.message} ${(e.stack || '').split('\n')[1] || ''}`));
  p.on('console', m => m.type() === 'error' && bad.push(`${tag} console: ${m.text()}`));
  p.on('response', r => r.status() >= 400 && bad.push(`${tag} ${r.status()} ${r.url()}`));
  const wait = ms => p.waitForTimeout(ms), values = s => p.$$eval(s+' option', e => e.map(x => x.value));
  const shot = async n => { if (dir) await p.screenshot({path: `${dir}/${tag}-${n}.png`}); };
  const look = async n => { steps++; for (const x of await p.evaluate(inspect)) bad.push(`${tag} ${n}: ${x}`); };
  const tab = async t => { await p.click(`#tabs a[data-k=${t}]`); await wait(700); };
  const phone = w < 1081, policies = async () => { if (phone) await p.click('[data-pt=policy]'); }, story = async () => { if (phone) await p.click('[data-pt=story]'); };
  const t0 = Date.now(); await p.goto(url); await p.waitForFunction(() => !document.querySelector('#loading')); console.log(tag, 'loaded in', Date.now()-t0, 'ms'); await menus(p, tag);

  if (await p.isVisible('#tour')) {
    for (let i = 0; i < 6; i++) { await look('tour '+(i+1)); if (i < 2) await shot('tour'+(i+1)); await p.click('#t-next'); await wait(80); }
  } else bad.push(tag+' tour did not open on a first visit');

  await story(); await shot('map');
  for (let y = 2026; y <= 2050; y++) {
    await p.evaluate(v => { const e = document.querySelector('#year'); e.value = v; e.dispatchEvent(new Event('input')); }, y); await wait(90);
    if (y%4 === 3 || y === 2050) await look('year '+y);
  }
  await p.evaluate(() => { const e = document.querySelector('#year'); e.value = 2035; e.dispatchEvent(new Event('input')); }); await wait(120);

  await policies(); const slow = [];
  for (const k of await p.$$eval('[data-tog]', e => e.map(x => x.dataset.tog))) {
    const t = Date.now(); await p.click('#t-'+k); await p.waitForFunction(() => !document.querySelector('#stage').hasAttribute('aria-busy')); if (Date.now()-t > 1000) slow.push(`${k} ${Date.now()-t}`);
    await p.click(`[data-open=${k}]`); await look('policy '+k);
    if (await p.$(`[data-var=${k}]`)) for (const o of (await values(`[data-var=${k}]`)).filter(Boolean)) { await p.selectOption(`[data-var=${k}]`, o); await wait(150); await look('version '+o); }
    await p.click('#p-plan'); await wait(60);
    if (await p.$(`[data-open=${k}][aria-expanded=true]`)) await p.click(`[data-open=${k}]`);
  }
  if (slow.length) bad.push(`${tag} slow policy changes: ${slow}`);
  for (const k of ['price', 'credits', 'baaja', 'gridlaw', 'heat']) await p.click('#t-'+k);
  await wait(200); await look('mix'); await shot('mix'); await p.click('#p-cur'); await wait(150); await look('today'); await p.click('#p-plan'); await wait(100);
  for (const m of await values('#pm')) { await p.selectOption('#pm', m); await wait(40); await look('metric '+m); }
  if (!await p.$('#lay[open]')) await p.click('#lay summary');
  for (const l of await values('#layer')) {
    await p.selectOption('#layer', l); await wait(80); await look('layer '+l);
    if (l === 'hold' || l === 'price') { if (phone) await p.evaluate(() => scrollTo(0, 0)); await shot('layer-'+l); }
  }
  for (const c of await p.$$eval('[data-sh]', e => e.map(x => x.id))) { await p.click('#'+c); await wait(120); }
  await look('layers flipped'); await shot('layers');

  await story();
  for (const [q, n] of [['Campbell', 'coal'], ['Georgia', 'zone'], ['Grain Belt', 'line']]) {
    if (await p.$('#back')) await p.click('#back');
    await p.fill('#find', q); await wait(60); const f = await p.$$('[data-f]');
    if (!f.length) { bad.push(`${tag} search found nothing for ${q}`); continue; }
    await f[0].click(); await wait(150); await look('story '+n); await shot('story-'+n);
  }
  await p.click('#play'); await wait(1500); await p.click('#play'); await p.focus('#map');
  for (const k of ['ArrowLeft', '+', '-', '0']) await p.keyboard.press(k);
  for (const z of ['#zin', '#zout', '#zfit']) await p.click(z);

  for (const t of ['interactions', 'assume', 'compare', 'midatlantic', 'ideas', 'limits', 'sources', 'bills', 'week', 'sure', 'design', 'about']) { await tab(t); await look(t); await shot(t); }
  await tab('interactions');
  for (const q of await p.$$eval('[data-seed]', e => e.map(x => x.dataset.seed))) { await p.click(`[data-seed="${q}"]`); await wait(60); await look('seed '+q); if (await p.$('#ixbox .warn')) bad.push(`${tag} seed ${q} has no result`); }
  await shot('seed');
  for (const q of ['cl', 'plan']) { await p.selectOption('#ixbase', q); for (const m of await values('#ixm')) await p.selectOption('#ixm', m); await look('interactions '+q); }
  await tab('midatlantic'); for (const c of await values('#pj-c')) { await p.selectOption('#pj-c', c); await wait(60); await look('mid-atlantic '+c); }
  for (const c of await values('#al-c')) { await p.selectOption('#al-c', c); await wait(60); await look('alone '+c); }
  for (const r of ['0', '4', '10']) { await p.selectOption('#al-r', r); await wait(40); await look('alone region '+r); }
  await tab('assume'); for (const q of ['b', 'm', 'c', 'r']) for (const v of await values('#a-'+q)) { await p.selectOption('#a-'+q, v); await wait(20); await look(`assumptions ${q} ${v}`); }
  await tab('compare'); const all = [...new Set(await values('#c-b'))];
  for (const c of phone ? all.filter((_, i) => i % 6 === 0) : all) { await p.selectOption('#c-b', c); await p.waitForFunction(() => !/Loading the regions/.test(document.querySelector('#c-reg').textContent)); await look('compare '+c); }
  await p.selectOption('#c-b', 'current'); for (const m of await values('#c-m')) { await p.selectOption('#c-m', m); await wait(40); await look('compare metric '+m); }
  await tab('sources'); for (const y of await values('#so-y')) { await p.selectOption('#so-y', y); await wait(40); await look('sources '+y); } for (const r of await values('#so-r')) { await p.selectOption('#so-r', r); await wait(30); await look('worth '+r); }
  await tab('bills'); for (const y of await values('#bl-y')) { await p.selectOption('#bl-y', y); await wait(30); await look('bills '+y); }
  await tab('ideas'); for (const y of ['40', '35']) { await p.selectOption('#rg-y', y); await wait(60); await look('regions 20'+y); }
  for (const s of ['full', 'part']) for (const b of ['current', 'plan']) { await p.selectOption('#pp-s', s); await p.selectOption('#pp-b', b); for (const k of ['load', 'short', 'lines', 'spend']) { await p.selectOption('#pp-k', k); for (const y of await values('#pp-y')) { await p.selectOption('#pp-y', y); await look(`people ${s} ${b} ${k} ${y}`); } } }
  const ideas = await p.$$eval('[data-idea]', e => e.map(x => x.dataset.idea)); if (ideas.length !== 9) bad.push(`${tag} ${ideas.length} cards of changes, not 9`);
  for (const i of ideas) { await tab('ideas'); await p.click(`[data-idea="${i}"]`); await wait(900); await look('change '+i); if (!/The plan, with/.test(await p.innerText('#main-panel'))) bad.push(`${tag} change ${i} did not reach the map`); }
  await shot('change');
  await tab('limits');      // every combination of the four settings must be a run the page holds, and every control must work
  const gone = await p.evaluate(() => { const o = DRQ.map(q => Object.keys(q[1])), all = o.reduce((a, b) => a.flatMap(x => b.map(y => [...x, y])), [[]]).map(x => x.join('.')); return all.concat(Object.keys(DRONE).map(k => 'one.'+k)).filter(k => !D.drivers.runs[k]); }); for (const k of gone) bad.push(`${tag} Building offers a run the page doesn’t have: ${k}`);
  if (!gone.length) { for (let i = 0; i < 4; i++) for (const v of await values('#dr-'+i)) { await p.selectOption('#dr-'+i, v); await wait(40); await look(`building ${i} ${v}`); } await p.click('#v-limits [data-dr]'); await wait(40); await look('building change'); await p.click('#dr-mid'); if (await p.$('#dr-mid')) bad.push(tag+' Building did not go back to the middle case'); }
  await tab('week');
  for (const c of ['plan', 'current']) for (const y of await values('#wy')) { await p.selectOption('#wc', c); await p.selectOption('#wy', y); await wait(250); await look(`week ${c} ${y}`); }
  for (const r of ['-1', '3', '5']) { await p.selectOption('#wr', r); await wait(100); await look('week region '+r); }
  await tab('sure'); await p.click('#sb-cur'); await look('sure today'); await p.fill('#asq', 'coal'); await look('assumptions');
  await tab('design'); await p.click('#g-addp'); await p.click('#g-addl'); await p.fill('#g-cq', 'WY'); await wait(80); await (await p.$$('[data-cu]'))[0].selectOption('gas');
  await p.click('#g-run'); await p.waitForFunction(() => /Result for|didn/.test(document.querySelector('#g-res')?.textContent || ''), null, {timeout: 120000});
  await look('design result'); await shot('design-result'); if (/didn/.test(await p.textContent('#g-res'))) bad.push(tag+' design test failed');
  const has = () => p.$eval('#g-res', e => e.textContent.trim().length > 0), run2 = async () => { await p.click('#g-run'); await p.waitForFunction(() => /Result for|didn/.test(document.querySelector('#g-res')?.textContent || ''), null, {timeout: 120000}); };
  await p.click('#g-addl'); if (await has()) bad.push(tag+' an old result stayed after the design changed'); await p.click('#g-undo'); if (await has()) bad.push(tag+' an old result came back after undo');
  if (w > 1000 && scheme === 'light') {      // removing gas plants must reach the ones already there, and save upkeep only
    const z = await p.$eval('#g-z', e => [...e.options].find(o => /Texas/.test(o.textContent)).value); await p.selectOption('#g-z', z); await p.selectOption('#g-k', 'gascc'); await p.fill('#g-gw', '-5'); const c0 = await p.evaluate(async () => { await designData(); return applied(await designData()).cost; }); await p.click('#g-addp');
    const [c1, gone] = await p.evaluate(async i => { const q = await designData(), a = applied(q), t = o => o.cap.gascc[i]+o.cap.gascc_new[i]; return [a.cost, t(q)-t(a.s)]; }, +z); if (Math.abs(gone-5000) > 1 || Math.abs(c0-c1-5*.035) > .001) bad.push(`${tag} removing 5 GW of gas removed ${gone} MW and saved $${(c0-c1).toFixed(3)} bn`);
    await p.click('#g-undo');
    const left = await p.evaluate(async i => { const keep = G.edits, q = await designData(), r = []; for (const k of Object.keys(KIND)) { G.edits = {plants: [], lines: [], coal: {}}; const c = applied(q).cost; G.edits.plants = [[i, k, 1], [i, k, -1]]; r.push([k, Math.abs(applied(q).cost-c)]); } G.edits = keep; return r.filter(x => x[1] > 1e-9); }, +z); if (left.length) bad.push(`${tag} adding then removing a plant left a cost: ${JSON.stringify(left)}`);
  }
  await run2();
  await p.fill('#g-name', 'Test'); await p.click('#g-save'); await look('saved'); await p.click('#g-copy'); await p.click('[data-load="0"]'); await p.click('[data-del="0"]'); await p.click('#g-undo'); await p.click('#g-clear'); await look('cleared');
  await p.close();
}

(async () => {
  const b = await chromium.launch(), sizes = [[1366, 768, 'light'], [375, 812, 'light'], [1366, 768, 'dark'], [375, 812, 'dark']];
  await Promise.all(sizes.map(a => run(b, ...a).catch(e => bad.push(`${a[0]}-${a[2]} stopped: ${e.message.split('\n')[0]} ${(e.stack || '').split('\n').find(l => l.includes('page.js')) || ''}`))));
  await b.close(); const seen = {}, u = bad.filter(x => { const k = x.replace(/ (tour|year|policy|version|metric|layer|seed|week|interactions)( [^:]*)?:/, ' :'); return seen[k] ? false : (seen[k] = 1); }); console.log(steps, 'states looked at,', u.length, 'problems'); console.log(u.slice(0, 60).join('\n')); process.exit(u.length ? 1 : 0);
})();
