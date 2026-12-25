// Solves the page's design-mode model under Node for given systems and prints the numbers tests/test_web.py compares with the Python model.
const fs = require('fs'), path = require('path'), W = path.join(__dirname, '../web'), S = require(W+'/solver.js'), J = f => JSON.parse(fs.readFileSync(W+'/data/design/'+f+'.json'));
const src = fs.readFileSync(W+'/design.js', 'utf8'), body = src.slice(src.indexOf('function unpackShape'), src.indexOf('async function runDesign')); const unpackShape = new Function(body+';return unpackShape')();
(async () => {
  const load = require(W+'/highs.js'); const H = await (load.default || load)({locateFile: f => path.join(W, f)}); const C = J('constants'); C.links = C.links.map(l => ({a: l[0], b: l[1], f: l[2], r: l[3], h: l[4], loss: l[5]})); const out = [];
  for (const a of process.argv.slice(2)) { const [sys, i] = a.split(':'), t = Date.now(), r = S.solveGrid(H, J(sys), unpackShape(J('shape_'+i)), C); out.push({a, co2: r.co2, cost: r.cost, short: r.shortMWh, load: r.loadMWh, sec: (Date.now()-t)/1000, status: r.status}); }
  console.log(JSON.stringify(out));
})();
