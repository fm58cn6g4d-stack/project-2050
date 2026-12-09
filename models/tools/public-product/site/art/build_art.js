// Role: draws the front door's illustrations for direction C (flat graphic), one SVG per family moment in
// day/day.json, to the briefs in design/briefs.md (stage H step H10). Original work: flat shapes, the C palette,
// people from design/people/people.js. No words in any picture, no real places, people, flags or emblems.
// Status: draft art for review, December 9, 2026. Not published.
// Usage: node models/tools/public-product/site/art/build_art.js   (writes <family>-<scene>.svg next to this file)
// Each picture is 1200 x 800 (3:2). The main moment sits in the middle (x 300-900) so the phone's 3:4 crop keeps it.
// Fills use classes so the SVG's own dark-mode rule can swap the walls (cream, butter) for the dark tokens.
'use strict';
const fs = require('fs'), path = require('path');
const { person, CAST } = require('../../design/people/people.js');

const W = 1200, H = 800, FLOOR = 752, ADULT = 430;
const INK = '#14213D', CREAM = '#FFF8E6', BUTTER = '#FFE9A8', SUN = '#FFC93C', BRICK = '#B5371B',
  CORAL = '#FF8A6B', TEAL = '#2A9D8F', VIOLET = '#6B4E9B', SLATE = '#3D4A66', WOOD = '#8A5A3C', NIGHT = '#1B2A4A';
const SW = 'stroke="' + INK + '" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"';
const f1 = n => (Math.round(n * 10) / 10).toString();

// ------------------------------------------------------------------ primitives
// A fill written 'wall:#...' is a wall: the picture's dark-mode rule swaps it for the dark surface tokens.
const cls = c => (c.startsWith('wall:') ? ` class="${c.slice(5) === BUTTER ? 'wall2' : 'wall'}"` : '');
const col = c => c.replace(/^wall:/, '');
const R = (x, y, w, h, fill, line = true) => `<rect x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(h)}" fill="${col(fill)}"${cls(fill)}${line ? ' ' + SW : ''}/>`;
const C = (x, y, r, fill, line = true) => `<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(r)}" fill="${col(fill)}"${cls(fill)}${line ? ' ' + SW : ''}/>`;
const P = (d, fill, line = true) => `<path d="${d}" fill="${col(fill)}"${cls(fill)}${line ? ' ' + SW : ''}/>`;
const L = (x1, y1, x2, y2, w = 4, col = INK) => `<path d="M${f1(x1)} ${f1(y1)} L${f1(x2)} ${f1(y2)}" stroke="${col}" stroke-width="${w}" stroke-linecap="round" fill="none"/>`;
const inner = s => s.replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '');

// A person standing with feet on `foot`, centered on cx, `h` tall for an adult (children are scaled by build).
function fig(p, cx, foot = FLOOR, h = ADULT, flip = false) {
  const hh = h * (p.kind === 'child' ? 0.62 : 1), ww = hh * 120 / 250, k = hh / 250;
  const t = flip ? `translate(${f1(cx + ww / 2)} ${f1(foot - hh)}) scale(${-k.toFixed(4)} ${k.toFixed(4)})`
    : `translate(${f1(cx - ww / 2)} ${f1(foot - hh)}) scale(${k.toFixed(4)})`;
  return `<g transform="${t}">${inner(person(p))}</g>`;
}
// A swaddled newborn at (x, y), scale k (people.js draws the same bundle in Maya's arms).
const bundle = (x, y, k = 1.6) => `<g transform="translate(${f1(x)} ${f1(y)}) scale(${k})"><path d="M-24 2 Q-24 -12 -4 -12 L20 -10 Q28 -6 26 4 Q24 14 4 14 L-14 14 Q-24 12 -24 2 Z" fill="${BUTTER}" ${SW.replace('4', '2.5')}/><circle cx="-18" cy="-4" r="9" fill="#B07A52" ${SW.replace('4', '2.5')}/><circle cx="-21" cy="-4" r="1.2" fill="${INK}"/><circle cx="-15" cy="-4" r="1.2" fill="${INK}"/></g>`;

function room(wall, floor = CREAM, floorY = 640) {
  return R(0, 0, W, H, 'wall:' + wall, false) + R(-4, floorY, W + 8, H - floorY + 4, floor);
}
function windowPane(x, y, w, h, sky, extras = '') {
  return R(x, y, w, h, sky) + extras + L(x + w / 2, y, x + w / 2, y + h) + L(x, y + h / 2, x + w, y + h / 2);
}
const sunDisc = (x, y, r) => C(x, y, r, SUN);
function table(x, y, w, h = 150, top = WOOD) {
  return R(x, y, w, 22, top) + R(x + 18, y + 22, 18, h, INK, false) + R(x + w - 36, y + 22, 18, h, INK, false);
}
function counter(x, y, w, h) {
  return R(x, y, w, h, CORAL) + R(x - 10, y - 18, w + 20, 18, CREAM) + R(x + w * 0.1, y + 30, w * 0.35, h - 60, CORAL) + R(x + w * 0.55, y + 30, w * 0.35, h - 60, CORAL);
}
// A phone in a hand-sized card, screen lit, with a check mark: the routine payment notice.
function phoneCard(x, y, s = 1, mark = 'check') {
  const w = 54 * s, h = 92 * s;
  let o = R(x, y, w, h, INK) + R(x + 6 * s, y + 10 * s, w - 12 * s, h - 22 * s, SUN, false);
  if (mark === 'check') o += `<path d="M${f1(x + 15 * s)} ${f1(y + 46 * s)} l${f1(9 * s)} ${f1(10 * s)} l${f1(16 * s)} ${f1(-20 * s)}" fill="none" stroke="${INK}" stroke-width="${f1(5 * s)}" stroke-linecap="round" stroke-linejoin="round"/>`;
  if (mark === 'lines') for (let i = 0; i < 4; i++) o += R(x + 12 * s, y + (20 + i * 14) * s, (i % 2 ? 22 : 30) * s, 5 * s, INK, false);
  return o;
}
function paper(x, y, w, h, lines = 4, tilt = 0) {
  let o = R(x, y, w, h, CREAM);
  for (let i = 0; i < lines; i++) o += R(x + w * 0.12, y + h * (0.18 + i * 0.17), w * (i === lines - 1 ? 0.45 : 0.76), Math.max(4, h * 0.05), SLATE, false);
  return tilt ? `<g transform="rotate(${tilt} ${f1(x + w / 2)} ${f1(y + h / 2)})">${o}</g>` : o;
}
function mug(x, y, fill = CREAM) { return P(`M${x + 30} ${y + 10} q16 0 16 14 q0 14 -16 14`, 'none') + R(x, y, 32, 40, fill); }
function plant(x, y, s = 1) {
  return P(`M${x} ${y} q${-40 * s} ${-60 * s} ${-10 * s} ${-110 * s} q${10 * s} ${50 * s} ${10 * s} ${110 * s} Z`, TEAL)
    + P(`M${x} ${y} q${40 * s} ${-50 * s} ${20 * s} ${-90 * s} q${-20 * s} ${40 * s} ${-20 * s} ${90 * s} Z`, TEAL)
    + R(x - 26 * s, y, 52 * s, 50 * s, BRICK);
}
function clouds(y, col = SLATE) {
  return P(`M-20 ${y} q80 -90 190 -30 q60 -90 170 -10 q90 -70 190 10 q80 -60 200 0 q90 -80 190 -10 q80 -60 210 20 L1240 ${y - 40} L1240 -20 L-20 -20 Z`, col, false);
}
function rain(x0, x1, y0, y1, col = CREAM) {
  let o = '';
  for (let x = x0, i = 0; x < x1; x += 46, i++) { const y = y0 + (i % 3) * 30; o += L(x, y, x - 14, Math.min(y + 46, y1), 4, col); }
  return o;
}
function heartSign(x, y, r) {
  const k = r / 24;
  return C(x, y, r, TEAL) + `<path transform="translate(${f1(x)} ${f1(y)}) scale(${k.toFixed(3)})" d="M0 12 C-14 2 -14 -12 -6 -12 C-2 -12 0 -9 0 -7 C0 -9 2 -12 6 -12 C14 -12 14 2 0 12 Z" fill="${CREAM}"/>`;
}
function frame(x, y, w, h, inside = '') { return R(x, y, w, h, WOOD) + R(x + 10, y + 10, w - 20, h - 20, BUTTER) + inside; }
function stars(n, y1, seed = 3) {
  let o = '', s = seed;
  for (let i = 0; i < n; i++) { s = (s * 9301 + 49297) % 233280; const x = (s / 233280) * W; s = (s * 9301 + 49297) % 233280; o += C(x, (s / 233280) * y1, 3, CREAM, false); }
  return o;
}
function lamp(x, y) { return L(x, y, x, y + 200, 6) + P(`M${x - 50} ${y} L${x + 50} ${y} L${x + 30} ${y - 60} L${x - 30} ${y - 60} Z`, SUN); }
function chair(x, y, col = BRICK) { return R(x, y, 120, 20, col) + R(x + 6, y - 110, 20, 110, col) + R(x + 8, y + 20, 14, 92, INK, false) + R(x + 98, y + 20, 14, 92, INK, false); }
function doorway(x, y, w, h, col = CREAM) { return R(x, y, w, h, col) + R(x - 14, y - 14, w + 28, 14, WOOD); }

// ------------------------------------------------------------------ the supporting cast (never a real person)
const extra = {
  teacher: { skin: '#C98E5E', hair: '#1E1410', hairStyle: 'afro', top: TEAL, lower: 'skirt', bottom: SLATE, w: 1.15, cardigan: SUN },
  electrician: { skin: '#7A4E36', hair: '#D9D9D9', hairStyle: 'short', beard: true, top: SLATE, bottom: '#3D4A66', w: 1.3, hardhat: true, vest: SUN },
  doctor: { skin: '#E0B08A', hair: '#5A2E1A', hairStyle: 'bun', top: CREAM, bottom: SLATE, w: 1.0, stethoscope: true, glasses: true },
  aide: { skin: '#4E3324', hair: '#1E1410', hairStyle: 'crop', top: VIOLET, bottom: INK, w: 1.1, shortSleeve: true },
  candidate: { skin: '#B07A52', hair: '#1E1410', hairStyle: 'long', top: CORAL, cardigan: SLATE, lower: 'skirt', bottom: INK, w: 1.05 },
  counselor: { skin: '#A8714D', hair: '#2B1B14', hairStyle: 'short', top: SUN, bottom: SLATE, w: 1.1, lanyard: true },
  crew: { skin: '#F0C9A8', hair: '#C27A3A', hairStyle: 'crop', top: SLATE, bottom: '#3D4A66', w: 1.2, hardhat: true, vest: CORAL },
  citizen1: { skin: '#6B4430', hair: '#1E1410', hairStyle: 'short', top: CORAL, bottom: SLATE, w: 1.1 },
  citizen2: { skin: '#E0B08A', hair: '#B8B8B8', hairStyle: 'bun', top: TEAL, lower: 'skirt', bottom: INK, w: 1.2 },
  neighbor: { skin: '#C98E5E', hair: '#2B1B14', hairStyle: 'pony', top: SUN, bottom: SLATE, w: 1.0 },
};
const X = (k, more = {}) => ({ ...extra[k], ...more });
const cast = (k, more = {}) => ({ ...CAST[k], ...more });
const robe = { top: VIOLET, sleeve: VIOLET, bottom: VIOLET, lower: 'dress' };

// ------------------------------------------------------------------ the pictures, one per family moment
const art = {};

// 1. A secure floor
art['maya-sam-floor'] = () =>
  room(BUTTER, CREAM, 640) + windowPane(470, 90, 260, 220, SUN, sunDisc(600, 220, 60)) +
  counter(760, 470, 380, 170) + R(800, 420, 60, 50, BRICK) +
  fig(cast('sam', { vest: false, top: TEAL }), 880, FLOOR) + R(830, 455, 40, 20, CREAM) +
  table(240, 560, 330, 160) + R(330, 520, 46, 40, CREAM) +
  fig(cast('theo', { top: SUN, sleeve: SUN, bottom: SUN }), 360, FLOOR) +
  fig(cast('maya', { ...robe, holding: 'baby', armsUp: true }), 600, FLOOR) +
  `<g transform="rotate(-12 660 410)">${phoneCard(650, 380, 0.8)}</g>`;

art['carol-dev-floor'] = () =>
  room(CREAM, BUTTER, 640) + windowPane(80, 90, 240, 220, SUN, sunDisc(200, 230, 54)) +
  R(980, 200, 160, 120, BRICK) + table(380, 580, 440, 150) + mug(440, 540) +
  fig(cast('dev'), 700, FLOOR) + fig(cast('carol', { reach: true }), 560, FLOOR) +
  paper(640, 360, 90, 120, 4, -6) +
  fig(cast('eli'), 980, FLOOR) + R(1010, 470, 26, 40, SUN);

// 2. Child care and pre-K
art['maya-sam-childcare'] = () =>
  room(BUTTER, CREAM, 600) + windowPane(60, 80, 220, 200, '#BFE3DE') + windowPane(920, 80, 220, 200, '#BFE3DE') +
  R(340, 90, 520, 130, TEAL) + [0, 1, 2, 3, 4, 5].map(i => C(380 + i * 88, 155, 26, [SUN, CORAL, CREAM, BRICK, VIOLET, SUN][i])).join('') +
  P('M880 720 q140 -60 280 0 L1160 760 L880 760 Z', VIOLET) + fig(X('teacher', { armsUp: true }), 1010, 742, 400) +
  table(110, 600, 240, 110, CORAL) + R(150, 570, 40, 30, SUN) + R(230, 575, 60, 25, TEAL) +
  fig(cast('theo', { jacket: BRICK }), 560, FLOOR) +
  fig(cast('sam', { vest: false }), 700, FLOOR + 120, ADULT * 0.95) + R(-4, 760, W + 8, 44, CREAM);

// 3. Health
art['jordan-clinic'] = () =>
  room(SUN, CREAM, 640) + windowPane(80, 80, 300, 220, '#BFE3DE') + heartSign(980, 150, 72) +
  chair(80, 520) + P('M130 520 Q130 470 180 470 Q230 470 230 520 Z', SUN) +
  R(820, 460, 300, 180, CREAM) + R(860, 400, 220, 60, TEAL) +
  fig(cast('jordan', { hardhat: false, toolbelt: false, reach: true, bandage: true }), 520, FLOOR) +
  fig(cast('nurse'), 760, FLOOR, ADULT, true);

art['maya-sam-clinic'] = () =>
  room(BUTTER, CREAM, 640) + heartSign(160, 150, 64) + R(860, 120, 260, 180, CREAM) +
  [0, 1, 2].map(i => C(920 + i * 70, 210, 22, [CORAL, TEAL, SUN][i])).join('') +
  table(820, 520, 320, 120, TEAL) + R(880, 470, 200, 50, CREAM) + P('M900 470 q80 -60 160 0 Z', SUN) +
  fig(cast('maya', { armsUp: true, holding: 'baby' }), 520, FLOOR) +
  fig(X('doctor', { reach: true }), 720, FLOOR, ADULT, true);

art['carol-dev-clinic'] = () =>
  room(CREAM, BUTTER, 640) + doorway(940, 140, 200, 500, BUTTER) + P('M960 140 L1080 180 L1080 640 L960 640 Z', TEAL) +
  plant(120, 600, 1.2) + plant(860, 600, 0.9) + heartSign(700, 140, 56) +
  R(380, 470, 420, 170, CORAL) + R(370, 452, 440, 22, CREAM) + paper(560, 400, 100, 60, 3) +
  fig(cast('eli'), 520, FLOOR) + fig(X('counselor'), 700, FLOOR + 10, ADULT * 0.9, true) +
  fig(cast('dev'), 300, FLOOR);

// 4. Long-term care
art['maya-sam-longterm'] = () =>
  room(BUTTER, CREAM, 640) + frame(120, 110, 150, 120) + frame(300, 90, 120, 150) + frame(860, 110, 180, 130) +
  R(820, 470, 340, 170, VIOLET) + R(800, 420, 380, 60, VIOLET) + table(150, 580, 220, 130, WOOD) + mug(200, 540) + mug(280, 540) +
  fig(cast('lupe', { cane: false, cardigan: false, top: CREAM }), 560, FLOOR) +
  fig(X('aide', { reach: true }), 700, FLOOR, ADULT, true) +
  P('M505 448 L560 448 L560 560 L492 560 Z', VIOLET) +
  fig(cast('hector', { mug: true }), 980, FLOOR);

art['carol-dev-longterm'] = () =>
  room(CREAM, BUTTER, 640) + windowPane(860, 80, 260, 220, '#BFE3DE', sunDisc(990, 200, 44)) +
  fig(cast('carol', { reach: true }), 470, FLOOR + 10) + fig(cast('dev', { reach: true }), 780, FLOOR + 10, ADULT, true) +
  R(260, 560, 700, 30, WOOD) + R(300, 590, 24, 170, INK, false) + R(900, 590, 24, 170, INK, false) +
  R(380, 520, 360, 40, '#BFE3DE') + P('M400 540 q60 -30 120 0 q40 20 90 -10 q60 -30 110 10 L720 556 L400 556 Z', SUN) +
  paper(760, 520, 70, 40, 2, 8) + paper(300, 524, 70, 36, 2, -8);

// 5. Work
art['jordan-work'] = () =>
  R(0, 0, W, H, '#BFE3DE', false) + sunDisc(170, 170, 80) + R(-4, 620, W + 8, 184, BUTTER) +
  R(640, 230, 520, 390, CREAM) + [0, 1, 2, 3].map(i => R(680 + i * 118, 290, 90, 150, SUN)).join('') + R(640, 210, 520, 30, SLATE) +
  [0, 1, 2, 3, 4, 5, 6, 7, 8].map(i => L(40 + i * 66, 470, 40 + i * 66, 640, 5)).join('') + L(20, 480, 600, 480, 4) + L(20, 560, 600, 560, 4) +
  C(1040, 640, 70, WOOD) + C(1040, 640, 26, CREAM) +
  `<path d="M430 520 Q620 430 820 560" fill="none" stroke="${INK}" stroke-width="10" stroke-linecap="round"/>` +
  fig(cast('jordan', { armsUp: true }), 440, FLOOR) + fig(X('electrician', { armsUp: true }), 800, FLOOR, ADULT, true) +
  R(250, 690, 90, 60, TEAL) + C(295, 705, 10, SUN);

art['maya-sam-work'] = () =>
  room(CREAM, BUTTER, 640) + [0, 1, 2, 3].map(i => R(40 + i * 110, 160, 96, 480, i % 2 ? TEAL : SLATE)).join('') +
  [0, 1, 2, 3].map(i => C(118 + i * 110, 400, 6, CREAM)).join('') +
  R(980, 180, 170, 460, BRICK) + R(1000, 210, 130, 230, INK) + [0, 1, 2].map(i => R(1015, 225 + i * 70, 100, 50, [SUN, CORAL, CREAM][i])).join('') +
  R(560, 110, 340, 220, WOOD) + paper(600, 140, 120, 150, 5, -3) + paper(740, 150, 120, 120, 4, 4) +
  fig(cast('sam'), 700, FLOOR) + paper(735, 520, 70, 90, 4, -10);

// 6. Clean power
art['jordan-power'] = () =>
  R(0, 0, W, H, SLATE, false) + clouds(260, INK) + rain(0, 1200, 300, 640, '#BFE3DE') + R(-4, 640, W + 8, 164, BUTTER) +
  R(680, 290, 480, 350, CREAM) + R(680, 270, 480, 30, INK) + [0, 1, 2].map(i => R(720 + i * 140, 340, 110, 160, SUN)).join('') +
  C(170, 650, 90, WOOD) + C(170, 650, 32, CREAM) + C(170, 650, 60, 'none') +
  fig(X('crew', { armsUp: true }), 330, FLOOR, ADULT * 0.92) +
  fig(cast('jordan'), 580, FLOOR) + `<g transform="rotate(8 660 520)">${phoneCard(630, 470, 0.85)}</g>`;

art['maya-sam-power'] = () =>
  R(0, 0, W, H, SLATE, false) + clouds(240, INK) + R(0, 430, W, 220, '#BFE3DE', false) +
  R(780, 480, 300, 110, SUN) + R(1000, 450, 80, 70, SUN) + C(840, 600, 34, INK) + C(1030, 600, 34, INK) + L(900, 480, 950, 380, 8) +
  R(-4, 560, 720, 244, WOOD) + R(-4, 560, 720, 24, CREAM) + [0, 1, 2, 3, 4, 5].map(i => R(40 + i * 120, 330, 18, 230, CREAM)).join('') + R(-4, 300, 720, 30, CREAM) +
  C(150, 720, 26, INK) + C(250, 720, 26, INK) + P('M120 700 L280 700 L300 610 L140 610 Z', TEAL) +
  C(560, 730, 18, INK) + C(640, 730, 18, INK) + P('M560 730 L600 670 L640 730', 'none') + R(585, 650, 30, 20, CORAL) +
  fig(cast('maya', { armsUp: true, holding: 'baby', lower: 'trousers' }), 420, FLOOR);

art['carol-dev-power'] = () =>
  R(0, 0, W, H, SLATE, false) + clouds(250, INK) + R(-4, 600, W + 8, 204, WOOD) + R(-4, 600, W + 8, 22, CREAM) +
  [0, 1, 2, 3, 4, 5, 6, 7, 8].map(i => R(30 + i * 140, 330, 18, 270, CREAM)).join('') + R(-4, 300, W + 8, 30, CREAM) +
  L(330, 300, 330, 470) + L(870, 300, 870, 470) + R(300, 470, 600, 30, TEAL) + R(300, 400, 600, 26, TEAL) +
  fig(cast('carol'), 500, 720) + fig(cast('dev'), 700, 720, ADULT, true) + R(300, 500, 600, 40, TEAL) +
  `<g transform="rotate(-6 560 520)">${phoneCard(530, 470, 0.9)}</g>` +
  P('M820 740 q20 -60 80 -50 q60 -10 70 40 l10 20 l-20 0 l0 -10 l-110 0 l0 10 l-20 0 Z', BUTTER) + C(960, 690, 26, BUTTER) + P('M968 670 l18 -18 l6 22 Z', WOOD);

// 7. Immigration
art['jordan-immigration'] = () =>
  room(CREAM, BUTTER, 640) + R(380, 60, 440, 220, TEAL) + C(600, 170, 70, SUN) + C(600, 170, 36, TEAL) +
  R(40, 120, 18, 520, WOOD) + P('M58 130 L220 150 L220 320 L58 300 Z', BRICK) + R(1142, 120, 18, 520, WOOD) + P('M1142 130 L980 150 L980 320 L1142 300 Z', SUN) +
  fig(X('citizen1', { armsUp: true }), 340, FLOOR, ADULT * 0.96) +
  fig(cast('dani', { armsUp: true }), 520, FLOOR) +
  fig(X('citizen2', { armsUp: true }), 700, FLOOR, ADULT * 0.98) +
  fig(cast('jordan', { hardhat: false, reach: true }), 930, FLOOR, ADULT, true) + `<g transform="rotate(-10 840 510)">${phoneCard(820, 470, 0.8, 'lines')}</g>`;

art['maya-sam-immigration'] = () =>
  room(BUTTER, CREAM, 690) + windowPane(60, 90, 220, 200, '#BFE3DE') +
  R(380, 40, 440, 680, CREAM) + R(380, 360, 440, 14, INK, false) + R(770, 120, 20, 160, SLATE) + R(770, 430, 20, 200, SLATE) +
  paper(410, 70, 110, 130, 0, -6) + `<path d="M430 170 l30 -60 l30 60 Z" fill="${SUN}" ${SW}/>` + C(480, 100, 14, CORAL) +
  paper(650, 80, 100, 120, 0, 5) + C(700, 130, 30, TEAL) + P('M660 190 q40 -40 80 0 Z', SUN) +
  paper(420, 420, 120, 110, 0, 4) + P('M440 500 q40 -60 80 0 Z', CORAL) + C(480, 460, 18, SUN) +
  paper(640, 400, 110, 140, 0, -4) + R(660, 430, 70, 60, BRICK) +
  frame(500, 200, 200, 170, `<g transform="translate(560 214) scale(0.33)">${inner(person(cast('hector', { mug: false, glasses: false, hair: '#1E1410', hairStyle: 'short', reach: true, top: CORAL })))}</g>` + R(642, 286, 36, 24, '#BFE3DE')) +
  fig(cast('hector', { mug: false, reach: true }), 990, FLOOR, ADULT, true);

// 8. Housing
art['jordan-home'] = () =>
  room(BUTTER, CREAM, 620) + windowPane(860, 80, 240, 210, NIGHT, C(950, 140, 4, CREAM, false) + C(1040, 190, 4, CREAM, false)) +
  P('M40 640 L460 640 L460 700 L40 700 Z', TEAL) + R(40, 610, 420, 40, CREAM) + R(40, 600, 110, 30, CREAM) +
  table(620, 540, 420, 200) + R(720, 430, 180, 110, SLATE) + R(735, 445, 150, 80, SUN, false) +
  [0, 1, 2].map(i => R(750, 456 + i * 22, i === 2 ? 60 : 110, 8, INK, false)).join('') + R(700, 530, 220, 12, INK, false) +
  fig(cast('jordan', { hardhat: false, toolbelt: false, top: SLATE }), 560, FLOOR) +
  P('M1080 740 l0 -50 q0 -12 14 -12 l20 0 l0 62 Z M1130 740 l0 -50 q0 -12 14 -12 l20 0 l0 62 Z', WOOD);

art['carol-dev-home'] = () =>
  room(BUTTER, CREAM, 640) + R(30, 560, 380, 90, TEAL) + R(30, 520, 120, 50, CREAM) + R(30, 650, 26, 100, INK, false) +
  R(420, 90, 240, 200, CREAM) + [0, 1, 2].map(r => [0, 1, 2, 3].map(c => R(440 + c * 54, 120 + r * 54, 40, 40, BUTTER, false) + ((r * 4 + c) % 5 === 1 ? C(460 + c * 54, 140 + r * 54, 26, 'none') : '')).join('')).join('') +
  table(360, 580, 340, 160, WOOD) + R(390, 540, 100, 40, BRICK) + paper(540, 548, 120, 34, 2) +
  doorway(860, 170, 300, 470) +
  fig(cast('eli'), 560, FLOOR) + fig(cast('carol'), 930, FLOOR, ADULT, true) + fig(cast('dev'), 1080, FLOOR, ADULT, true);

// 9. Democratic renewal
art['jordan-democracy'] = () =>
  room(CREAM, BUTTER, 620) + [0, 1, 2, 3].map(i => R(40 + i * 60, 140, 50, 480, [TEAL, BRICK, SUN, VIOLET][i])).join('') +
  [0, 1, 2, 3].map(i => R(46 + i * 60, 200 + (i % 2) * 40, 38, 30, CREAM, false)).join('') +
  R(470, 90, 360, 220, SUN) + R(500, 120, 300, 20, INK, false) + R(500, 160, 220, 20, INK, false) + R(500, 200, 260, 20, INK, false) +
  fig(X('candidate', { armsUp: true }), 650, 650, ADULT * 0.82) + R(600, 540, 100, 110, WOOD) +
  fig(X('neighbor'), 360, FLOOR, ADULT * 0.92) + fig(cast('jordan', { hardhat: false, reach: true }), 960, FLOOR, ADULT, true) +
  `<g transform="rotate(-8 890 510)">${paper(860, 470, 70, 96, 4)}</g>` +
  [0, 1, 2].map(i => chair(250 + i * 180, 660, TEAL)).join('');

art['carol-dev-democracy'] = () =>
  room(CREAM, BUTTER, 640) + doorway(80, 140, 220, 500, BUTTER) + frame(860, 120, 200, 150) +
  R(640, 470, 260, 26, WOOD) + R(660, 496, 22, 150, INK, false) + R(858, 496, 22, 150, INK, false) +
  R(680, 420, 90, 50, SLATE) + `<path d="M690 420 q35 -40 70 0" fill="none" stroke="${INK}" stroke-width="8"/>` +
  paper(790, 440, 90, 30, 1) + R(800, 430, 70, 12, SUN, false) +
  fig(cast('dev', { reach: true }), 520, FLOOR) + R(570, 330, 26, 50, INK) + `<path d="M600 350 Q660 420 700 440" fill="none" stroke="${INK}" stroke-width="4"/>` +
  paper(420, 470, 70, 90, 4, -6);

// 10. Transportation
art['jordan-transit'] = () =>
  R(0, 0, W, H, NIGHT, false) + stars(30, 200) +
  P('M-10 420 Q300 300 600 420 Q900 300 1210 420', 'none') + L(-10, 420, 1210, 420, 8, SUN) +
  [0, 1, 2, 3, 4].map(i => L(100 + i * 250, 420, 100 + i * 250, 330, 6, CREAM) + C(100 + i * 250, 320, 16, SUN, false)).join('') +
  R(-4, 0, W + 8, 120, SLATE) + R(-4, 520, W + 8, 284, SLATE) + R(-4, 120, 40, 400, SLATE, false) + R(400, 120, 40, 400, SLATE, false) + R(800, 120, 40, 400, SLATE, false) + R(1160, 120, 44, 400, SLATE, false) +
  L(0, 170, W, 170, 8, SUN) + [200, 600, 1000].map(x => L(x, 170, x, 230, 6, SUN)).join('') +
  R(440, 560, 360, 240, TEAL) + R(440, 520, 120, 280, TEAL) +
  fig(cast('jordan', { hardhat: false, toolbelt: false }), 620, 860, ADULT * 1.1) + R(430, 640, 380, 170, TEAL);

art['maya-sam-transit'] = () =>
  R(0, 0, W, H, CORAL, false) + sunDisc(980, 220, 90) + R(-4, 600, W + 8, 204, SLATE) + [0, 1, 2, 3, 4].map(i => R(40 + i * 260, 690, 140, 14, CREAM, false)).join('') +
  R(40, 120, 40, 300, INK) + R(30, 120, 60, 170, INK) + C(60, 160, 18, BRICK) + C(60, 205, 18, '#5a4a2a') + C(60, 250, 18, '#2a4a3a') +
  P('M260 600 L300 470 Q320 420 380 420 L700 420 Q760 420 790 470 L880 520 Q930 530 930 580 L930 620 L250 620 Z', TEAL) +
  P('M330 520 L360 450 L530 450 L530 520 Z', '#BFE3DE') + P('M560 520 L560 450 L700 450 L760 520 Z', '#BFE3DE') +
  R(440, 470, 60, 50, SUN) + C(470, 466, 14, CORAL) + C(380, 630, 52, INK) + C(380, 630, 20, CREAM) + C(800, 630, 52, INK) + C(800, 630, 20, CREAM) +
  `<g transform="translate(640 465) scale(0.36)">${inner(person(cast('sam', { vest: false })))}</g>` + R(600, 500, 160, 30, TEAL, false) +
  C(1060, 520, 90, CREAM) + C(1060, 520, 70, NIGHT) + [0, 1, 2, 3, 4].map(i => R(1006 + i * 22, 500, 18, 34, CREAM, false)).join('') + C(1060, 520, 90, 'none');

// 11. The money
art['jordan-money'] = () =>
  R(0, 0, W, H, NIGHT, false) + windowPane(120, 80, 520, 380, INK, stars(14, 300, 7) +
    [0, 1, 2, 3, 4, 5].map(i => R(140 + i * 84, 300 - (i % 3) * 60, 60, 200, SLATE, false) + R(156 + i * 84, 330 - (i % 3) * 60, 12, 14, SUN, false) + R(180 + i * 84, 360 - (i % 3) * 60, 12, 14, SUN, false)).join('')) +
  R(-4, 600, W + 8, 204, SLATE) + P('M720 620 L1180 620 L1180 700 L720 700 Z', TEAL) + R(720, 590, 120, 40, CREAM) +
  fig(cast('jordan', { hardhat: false, toolbelt: false, top: SLATE, reach: true }), 820, FLOOR, ADULT, true) +
  `<g transform="rotate(-8 700 470)">${phoneCard(670, 420, 1.0, 'lines')}</g>`;

art['maya-sam-money'] = () =>
  R(0, 0, W, H, NIGHT, false) + windowPane(80, 80, 260, 240, INK, stars(8, 230, 11)) + lamp(1000, 160) +
  fig(cast('maya', { holding: null, armsUp: false, reach: true }), 420, FLOOR) + fig(cast('sam', { vest: false, reach: true }), 780, FLOOR, ADULT, true) +
  R(200, 560, 800, 30, WOOD) + R(240, 590, 24, 170, INK, false) + R(936, 590, 24, 170, INK, false) +
  R(500, 500, 180, 60, SLATE) + R(512, 380, 156, 120, SLATE) + R(524, 392, 132, 96, SUN, false) +
  paper(300, 530, 100, 30, 1, -6) + paper(310, 515, 100, 30, 1, 4) + mug(720, 520) + mug(780, 520, SUN) +
  R(880, 500, 50, 60, CREAM) + C(905, 520, 10, TEAL);

art['carol-dev-money'] = () =>
  R(0, 0, W, H, NIGHT, false) + frame(120, 120, 180, 140) + frame(860, 100, 200, 160) + lamp(1080, 230) +
  P('M220 600 L980 600 L980 720 L220 720 Z', VIOLET) + R(200, 470, 800, 140, VIOLET) +
  fig(cast('carol', { reach: true }), 500, 700) + fig(cast('dev'), 700, 700, ADULT, true) + R(220, 600, 760, 60, VIOLET) +
  paper(560, 470, 90, 110, 5, -4) + R(380, 700, 440, 24, WOOD) + mug(440, 660) + mug(520, 660, SUN) + mug(720, 660, CORAL);

// ------------------------------------------------------------------ write
const DARK = `<style>@media (prefers-color-scheme: dark){.wall{fill:#1B2A4A}.wall2{fill:#22355C}}</style>`;
const out = __dirname;
let n = 0;
for (const [name, draw] of Object.entries(art)) {
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" aria-hidden="true">${DARK}${draw()}</svg>\n`;
  fs.writeFileSync(path.join(out, name + '.svg'), svg);
  n++;
}
console.log(`Wrote ${n} pictures to ${path.relative(process.cwd(), out) || '.'}.`);
module.exports = { names: Object.keys(art) };
