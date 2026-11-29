const fs=require('node:fs');const vm=require('node:vm');const assert=require('node:assert/strict');
const file='/workspace/analysis-2050/output/fy2029-cash-picture.html';const html=fs.readFileSync(file,'utf8');
const blocks=[...html.matchAll(/<script type="application\/json" data-viz-chart data-key="([^"]+)">([\s\S]*?)<\/script>/g)].map(m=>({dataset:{key:m[1]},textContent:m[2]}));
assert.equal(blocks.length,36);
const readouts=html.match(/<script type="application\/json" data-readouts>([\s\S]*?)<\/script>/)[1];
const expected=JSON.parse(readouts);const controlSource=html.match(/<script type="module">([\s\S]*?)<\/script>/)[1].replace(/^\s*import[^\n]+\n/,'');
function run(saved){
 const scenarios=[...new Set(blocks.map(b=>b.dataset.key.split('|')[0]))];const metrics=['debt','deficit','revenue','outlays'];const saves=[];const events={};let mounts=0;
 function select(options){return {options:options.map(value=>({value})),value:'',disabled:true,handlers:{},addEventListener(k,cb){this.handlers[k]=cb;}};}
 const scenario=select(scenarios),metric=select(metrics),readout={textContent:''},container={};
 const el={'[data-scenario]':scenario,'[data-metric]':metric,'[data-readout]':readout,'[data-viz-container]':container,'[data-readouts]':{textContent:readouts}};
 const root={querySelector:q=>{assert.ok(el[q],q);return el[q]},querySelectorAll:q=>{assert.equal(q,'[data-viz-chart]');return blocks}};const chart={config:null};
 const ctx={document:{getElementById:id=>{assert.equal(id,'fy29-financial-picture');return root}},window:{openai:{widgetState:saved,setWidgetState:s=>{saves.push(s);return Promise.resolve();}},addEventListener:(event,cb)=>{events[event]=cb}},mountChart:(cont,config)=>{assert.equal(cont,container);mounts++;chart.config=config;return chart},Intl,Promise,Set,Map,Array,JSON};
 vm.runInNewContext(controlSource,ctx);assert.equal(mounts,1);assert.equal(saves.length,0);assert.equal(scenario.disabled,false);assert.equal(metric.disabled,false);
 for(const sc of scenarios)for(const m of metrics){scenario.value=sc;metric.value=m;scenario.handlers.change();assert.equal(chart.config.title,JSON.parse(blocks.find(b=>b.dataset.key===sc+'|'+m).textContent).title);assert.ok(readout.textContent.includes(new Intl.NumberFormat('en-US',{maximumFractionDigits:1}).format(expected[sc].primary)));assert.equal(saves.at(-1).modelContent.scenario,sc);assert.equal(saves.at(-1).modelContent.metric,m);assert.equal(mounts,1);}
 const count=saves.length;events['openai:set_globals']({detail:{globals:{widgetState:{modelContent:{version:1,scenario:'july',metric:'deficit'}}}}});assert.equal(scenario.value,'july');assert.equal(metric.value,'deficit');assert.equal(saves.length,count);
 events['openai:set_globals']({detail:{globals:{widgetState:{modelContent:{version:99,scenario:'july',metric:'deficit'}}}}});assert.equal(scenario.value,'april');assert.equal(metric.value,'debt');assert.equal(saves.length,count);
 return {scenario,metric};
}
run(null);run({modelContent:{version:1,scenario:'july',metric:'deficit'}});run({modelContent:{version:1,scenario:'invalid',metric:'invalid'}});
console.log('36 control combinations, readouts, single mount, saved-state restore and echo handling passed in an offline runtime harness. Browser rendering was not inspected.');
