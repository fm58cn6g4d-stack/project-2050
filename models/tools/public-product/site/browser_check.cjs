// Role: the site's browser checks (stage H step H10): every page at 320, 390, 768, 1024 and 1440 px, the keyboard
// path, JavaScript off, reduced motion and dark mode, with the review screenshots. Serves public/site/ on a local
// port only and refuses every other request, so it also proves the pages make no outside request.
// Status: current (a manual step before each release; it needs Playwright, so the project's checks do not run it).
// Usage: node models/tools/public-product/site/browser_check.cjs            # check only
//        node models/tools/public-product/site/browser_check.cjs --shots    # also write public/site/review-*.png and review-sha256.txt
// Needs Playwright with Chromium (pre-installed in the project's cloud sessions; PLAYWRIGHT_CHROMIUM for another).
'use strict';
const http = require('http'), fs = require('fs'), path = require('path'), crypto = require('crypto');
const { chromium } = require('playwright');

const SITE = path.resolve(__dirname, '../../../../public/site');
const PAGES = ['index.html', 'plan.html', 'toolkit.html', 'claims.html'];
const WIDTHS = [320, 390, 768, 1024, 1440];
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml',
  '.woff2': 'font/woff2', '.json': 'application/json', '.png': 'image/png', '.txt': 'text/plain' };
const SHOTS = process.argv.includes('--shots');
const failures = [];
const fail = (where, msg) => failures.push(`${where}: ${msg}`);

function serve() {
  const server = http.createServer((req, res) => {
    const p = path.join(SITE, decodeURIComponent(req.url.split('?')[0].split('#')[0]).replace(/^\/$/, '/index.html'));
    if (!p.startsWith(SITE) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { 'Content-Type': TYPES[path.extname(p)] || 'application/octet-stream' });
    fs.createReadStream(p).pipe(res);
  });
  return new Promise(r => server.listen(0, '127.0.0.1', () => r(server)));
}

async function open(browser, base, page, opts = {}) {
  const ctx = await browser.newContext({ viewport: { width: opts.width || 1440, height: opts.height || 900 },
    javaScriptEnabled: opts.js !== false, reducedMotion: opts.reduced ? 'reduce' : 'no-preference',
    colorScheme: opts.dark ? 'dark' : 'light', deviceScaleFactor: opts.scale || 1 });
  const p = await ctx.newPage();
  const where = `${page} @${opts.width || 1440}${opts.js === false ? ' no-JS' : ''}${opts.dark ? ' dark' : ''}`;
  p.on('console', m => { if (m.type() === 'error') fail(where, 'console error: ' + m.text()); });
  p.on('pageerror', e => fail(where, 'script error: ' + e.message));
  await ctx.route('**/*', r => (r.request().url().startsWith(base) ? r.continue() : (fail(where, 'outside request: ' + r.request().url()), r.abort())));
  p.on('response', r => { if (r.status() >= 400) fail(where, `${r.status()} ${r.url()}`); });
  await p.goto(base + page + (opts.hash || ''), { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  return { p, ctx, where };
}

async function layout(browser, base) {
  for (const page of PAGES) for (const width of WIDTHS) {
    const { p, ctx, where } = await open(browser, base, page, { width });
    const r = await p.evaluate(() => {
      const imgs = [...document.querySelectorAll('img')];
      imgs.forEach(i => { i.loading = 'eager'; });
      return { sw: document.documentElement.scrollWidth, iw: window.innerWidth,
        body: parseFloat(getComputedStyle(document.body).fontSize),
        h1: document.querySelectorAll('h1').length, lang: document.documentElement.lang,
        noalt: imgs.filter(i => !i.hasAttribute('alt')).length };
    });
    if (r.sw > r.iw) fail(where, `horizontal scroll (${r.sw} > ${r.iw})`);
    if (r.body < 18) fail(where, `body text ${r.body}px, under 18`);
    if (r.h1 !== 1) fail(where, `${r.h1} h1 elements`);
    if (r.lang !== 'en') fail(where, 'no lang');
    if (r.noalt) fail(where, `${r.noalt} images without alt`);
    if (page === 'index.html') {
      await p.evaluate(async () => { for (const i of document.querySelectorAll('img')) { i.scrollIntoView(); await i.decode().catch(() => {}); } });
      const broken = await p.evaluate(() => [...document.querySelectorAll('img')].filter(i => !i.naturalWidth).map(i => i.src));
      if (broken.length) fail(where, 'images not loaded: ' + broken.join(', '));
      const small = await p.evaluate(() => [...document.querySelectorAll('.chip, .button, .strip a')]
        .filter(a => a.offsetParent && a.getBoundingClientRect().height < 44).length);
      if (small) fail(where, `${small} touch targets under 44px tall`);
    }
    if (page === 'plan.html') {
      const small = await p.evaluate(() => [...document.querySelectorAll('.toc a, .data summary')]
        .filter(a => a.offsetParent && a.getBoundingClientRect().height < 44).length);
      if (small) fail(where, `${small} touch targets under 44px tall`);
      const chart = await p.evaluate(() => { const s = document.querySelector('svg.chart'); const r = s.getBoundingClientRect();
        return { w: r.width, label: !!s.getAttribute('aria-labelledby'), rows: document.querySelectorAll('.data tbody tr').length }; });
      if (!chart.label || chart.rows < 20) fail(where, 'the debt chart lacks its label or its table view');
      if (chart.w > (await p.evaluate(() => window.innerWidth))) fail(where, 'the debt chart is wider than the screen');
    }
    // Links: every same-page and cross-page fragment points at an element that exists.
    const links = await p.evaluate(() => [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href')));
    for (const href of links) {
      if (/^https?:/.test(href)) { if (!href.startsWith('https://github.com/fm58cn6g4d-stack/project-2050/')) fail(where, 'outside link ' + href); continue; }
      const [file, frag] = href.split('#');
      const target = file || page;
      if (!fs.existsSync(path.join(SITE, target))) { fail(where, 'link to a missing file ' + href); continue; }
      if (frag && !fs.readFileSync(path.join(SITE, target), 'utf8').includes(`id="${frag}"`)) fail(where, 'link to a missing anchor ' + href);
    }
    await ctx.close();
  }
}

async function keyboard(browser, base) {
  const { p, ctx, where } = await open(browser, base, 'index.html', { width: 1440 });
  await p.keyboard.press('Tab');
  const first = await p.evaluate(() => document.activeElement.className);
  if (first !== 'skip') fail(where + ' keyboard', 'the first Tab does not reach the skip link');
  const ring = await p.evaluate(() => getComputedStyle(document.activeElement).outlineStyle);
  if (ring === 'none') fail(where + ' keyboard', 'no visible focus ring');
  let reached = false;
  for (let i = 0; i < 30 && !reached; i++) {
    await p.keyboard.press('Tab');
    reached = await p.evaluate(() => document.activeElement.getAttribute('data-family') === 'maya-sam');
  }
  if (!reached) { fail(where + ' keyboard', 'Tab never reaches the family selector'); await ctx.close(); return; }
  await p.keyboard.press('Enter');
  let s = await p.evaluate(() => ({ shown: [...document.querySelectorAll('article.family')].filter(a => !a.hidden).map(a => a.id),
    pressed: document.querySelector('.chip[data-family="maya-sam"]').getAttribute('aria-pressed'), focus: document.activeElement.textContent }));
  if (s.shown.join() !== 'maya-sam' || s.pressed !== 'true') fail(where + ' keyboard', 'Enter on a family does not choose it: ' + JSON.stringify(s));
  await p.focus('.chip[data-family="carol-dev"]');
  await p.keyboard.press(' ');
  s = await p.evaluate(() => [...document.querySelectorAll('article.family')].filter(a => !a.hidden).map(a => a.id).join());
  if (s !== 'carol-dev') fail(where + ' keyboard', 'Space on a family does not choose it: ' + s);
  // A scene's details open from the keyboard.
  await p.focus('#scene-clinic summary');
  await p.keyboard.press('Enter');
  if (!(await p.evaluate(() => document.querySelector('#scene-clinic details').open))) fail(where + ' keyboard', 'Enter does not open a scene');
  // A deep link to a moment chooses its family.
  await p.goto(base + 'index.html#jordan-clinic');
  s = await p.evaluate(() => [...document.querySelectorAll('article.family')].filter(a => !a.hidden).map(a => a.id).join());
  if (s !== 'jordan') fail(where + ' deep link', 'a link to Jordan\'s clinic shows ' + s);
  await ctx.close();
}

async function noScript(browser, base) {
  for (const width of [390, 1440]) {
    const { p, ctx, where } = await open(browser, base, 'index.html', { width, js: false, reduced: true });
    const shown = await p.evaluate(() => [...document.querySelectorAll('article.family')].filter(a => a.offsetParent).length);
    if (shown !== 3) fail(where, `${shown} of 3 families visible without JavaScript`);
    if (!(await p.evaluate(() => document.querySelector('#scene-money details').open))) fail(where, 'the money scene is not open without JavaScript');
    await p.click('#scene-clinic summary');
    if (!(await p.evaluate(() => document.querySelector('#scene-clinic details').open))) fail(where, 'a scene does not open without JavaScript');
    await p.click('a.chip[data-family="carol-dev"]');
    const y = await p.evaluate(() => document.getElementById('carol-dev').getBoundingClientRect().top);
    if (Math.abs(y) > 4) fail(where, 'the family link does not jump to its day');
    await ctx.close();
  }
}

async function brief(browser, base) {
  // The brief: the skip link and the contents are reached by keyboard, and it reads in full without JavaScript.
  let { p, ctx, where } = await open(browser, base, 'plan.html', { width: 1440, reduced: true });
  await p.keyboard.press('Tab');
  if ((await p.evaluate(() => document.activeElement.className)) !== 'skip') fail(where + ' keyboard', 'the first Tab does not reach the skip link');
  let reached = false;
  for (let i = 0; i < 40 && !reached; i++) {
    await p.keyboard.press('Tab');
    reached = await p.evaluate(() => document.activeElement.getAttribute('href') === '#open');
  }
  if (!reached) fail(where + ' keyboard', 'Tab never reaches the contents link to the open questions');
  else {
    await p.keyboard.press('Enter');
    const y = await p.evaluate(() => document.getElementById('open').getBoundingClientRect().top);
    if (Math.abs(y) > 12) fail(where + ' keyboard', 'Enter on a contents link does not jump to its section');
  }
  await p.focus('.data summary');
  await p.keyboard.press('Enter');
  if (!(await p.evaluate(() => document.querySelector('.data').open))) fail(where + ' keyboard', 'Enter does not open the chart\'s table');
  await ctx.close();
  ({ p, ctx, where } = await open(browser, base, 'plan.html', { width: 390, js: false }));
  const n = await p.evaluate(() => ['promises', 'households', 'budget', 'open'].filter(id => document.getElementById(id) && document.getElementById(id).offsetParent).length);
  if (n !== 4) fail(where, `${n} of 4 sections visible without JavaScript`);
  await ctx.close();
  ({ p, ctx, where } = await open(browser, base, 'plan.html', { dark: true }));
  const stroke = await p.evaluate(() => getComputedStyle(document.querySelector('.chart .plan')).stroke);
  if (stroke !== 'rgb(255, 248, 230)') fail(where, 'the plan line is not light on the dark background: ' + stroke);
  await ctx.close();
}

async function motionAndDark(browser, base) {
  let { p, ctx, where } = await open(browser, base, 'index.html', { reduced: true });
  const sb = await p.evaluate(() => getComputedStyle(document.documentElement).scrollBehavior);
  if (sb !== 'auto') fail(where + ' reduced motion', 'smooth scrolling is on');
  const anims = await p.evaluate(() => document.getAnimations().length);
  if (anims) fail(where + ' reduced motion', `${anims} animations running`);
  await ctx.close();
  ({ p, ctx, where } = await open(browser, base, 'index.html', { dark: true }));
  const bg = await p.evaluate(() => getComputedStyle(document.body).backgroundColor);
  if (bg !== 'rgb(16, 26, 48)') fail(where, 'dark mode background is ' + bg);
  await ctx.close();
}

async function shots(browser, base) {
  const out = [];
  const shot = async (name, page, opts, prep) => {
    const { p, ctx } = await open(browser, base, page, { scale: 2, reduced: true, ...opts });
    if (prep) await prep(p);
    await p.waitForTimeout(150);
    const file = path.join(SITE, `review-${name}.png`);
    await p.screenshot({ path: file });
    out.push(path.basename(file));
    await ctx.close();
  };
  const to = sel => async p => { await p.evaluate(s => { document.querySelector(s).scrollIntoView({ block: 'start' }); }, sel); };
  await shot('desktop', 'index.html', { width: 1440, height: 900 });
  await shot('desktop-scene', 'index.html', { width: 1440, height: 900, hash: '#carol-dev-home' }, to('#carol-dev-home'));
  await shot('mobile', 'index.html', { width: 390, height: 844, hash: '#maya-sam-childcare' }, to('#maya-sam-childcare'));
  await shot('money', 'index.html', { width: 1440, height: 1100 }, to('#scene-money'));
  await shot('dark', 'index.html', { width: 1440, height: 900, dark: true, hash: '#jordan-clinic' }, to('#jordan-clinic'));
  await shot('plan', 'plan.html', { width: 1440, height: 1100 });
  await shot('plan-open', 'plan.html', { width: 1440, height: 1100, hash: '#open' }, to('#open'));
  await shot('plan-budget', 'plan.html', { width: 1440, height: 1100, hash: '#budget' }, to('#budget'));
  await shot('plan-mobile', 'plan.html', { width: 390, height: 844, hash: '#households' }, to('#households'));
  await shot('plan-dark', 'plan.html', { width: 1440, height: 900, dark: true, hash: '#budget' }, to('.chart-fig'));
  await shot('toolkit', 'toolkit.html', { width: 1440, height: 1100 }, to('#MOD-budget'));
  await shot('toolkit-mobile', 'toolkit.html', { width: 390, height: 844 });
  await shot('claims', 'claims.html', { width: 1440, height: 900 });
  const lines = out.sort().map(f => crypto.createHash('sha256').update(fs.readFileSync(path.join(SITE, f))).digest('hex') + '  ' + f);
  fs.writeFileSync(path.join(SITE, 'review-sha256.txt'), lines.join('\n') + '\n');
  return out;
}

(async () => {
  const server = await serve();
  const base = `http://127.0.0.1:${server.address().port}/`;
  const browser = await chromium.launch(process.env.PLAYWRIGHT_CHROMIUM ? { executablePath: process.env.PLAYWRIGHT_CHROMIUM } : {});
  try {
    await layout(browser, base);
    await keyboard(browser, base);
    await noScript(browser, base);
    await brief(browser, base);
    await motionAndDark(browser, base);
    if (SHOTS && !failures.length) console.log('Review screenshots: ' + (await shots(browser, base)).join(', '));
  } finally {
    await browser.close();
    server.close();
  }
  if (failures.length) {
    console.error(`${failures.length} browser check(s) failed:\n  ` + failures.join('\n  '));
    process.exit(1);
  }
  console.log(`Browser checks pass: ${PAGES.length} pages at ${WIDTHS.join(', ')} px; keyboard, no-JavaScript, reduced motion, dark mode; no outside requests.`);
})();
