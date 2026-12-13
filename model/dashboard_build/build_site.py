import json, numpy as np
main=json.load(open('out/data_main.json')); pol=json.load(open('out/data_policy.json')); tr=json.load(open('out/results_trickle.json'))
pol["trickle"]=tr
CSS=r"""
:root{/* layout: header, control strip, tabs, 2-col chart grid */
--bg:#ffffff;--ink:#1c1b1a;--ink2:#55524d;--ink3:#8a8680;--line:#e7e4df;--soft:#f7f5f2;--accent:#9B1C1C;--accent-soft:#f6e9e9;
--good:#0b6b2e;--warn:#9a5b00;--display:'Playfair Display',Georgia,serif;--body:'DM Sans',system-ui,sans-serif;--mono:'DM Mono',ui-monospace,monospace;color-scheme:light}
*{box-sizing:border-box}html,body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--body);font-size:14px;line-height:1.5}
header{padding:22px 24px 12px;border-bottom:1px solid var(--line)}
.brand{font-family:var(--mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
h1{font-family:var(--display);font-weight:700;font-size:26px;margin:4px 0 4px;text-wrap:balance}
h2{font-family:var(--display);font-weight:600;font-size:18px;margin:0 0 4px}
h3{font-family:var(--body);font-weight:600;font-size:13px;margin:0 0 6px;color:var(--ink)}
p{margin:0 0 8px;max-width:72ch}.sub{color:var(--ink2);font-size:13px;max-width:90ch}
.num{font-family:var(--mono);font-variant-numeric:tabular-nums}
nav{display:flex;gap:4px;flex-wrap:wrap;padding:0 24px;border-bottom:1px solid var(--line);background:var(--bg);position:sticky;top:0;z-index:5}
nav button{font:500 13px var(--body);background:none;border:0;border-bottom:2px solid transparent;padding:12px 12px 10px;color:var(--ink2);cursor:pointer}
nav button[aria-selected=true]{color:var(--accent);border-bottom-color:var(--accent)}
nav button:focus-visible,select:focus-visible,input:focus-visible,a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.controls{display:flex;gap:18px;flex-wrap:wrap;align-items:flex-end;padding:14px 24px;background:var(--soft);border-bottom:1px solid var(--line)}
.ctl{display:flex;flex-direction:column;gap:4px;min-width:170px}.ctl label{font-size:11px;color:var(--ink2);text-transform:uppercase;letter-spacing:.06em}
select,input[type=range]{font:14px var(--body);accent-color:var(--accent)}select{padding:6px 8px;border:1px solid var(--line);border-radius:6px;background:#fff;color:var(--ink);max-width:340px}
.ctl small{color:var(--ink3);font-size:11px}.ctl a{color:var(--accent)}
main{padding:20px 24px 48px;max-width:1280px}
section[hidden]{display:none}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:14px 0 18px}
.tile{border:1px solid var(--line);border-radius:8px;padding:12px 14px}.tile .k{font-size:11px;color:var(--ink2);text-transform:uppercase;letter-spacing:.05em}
.tile .v{font-family:var(--mono);font-size:24px;margin-top:2px}.tile .s{font-size:11px;color:var(--ink3);font-family:var(--mono)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(420px,1fr));gap:18px}
.card{border:1px solid var(--line);border-radius:8px;padding:14px 14px 10px;min-width:0}.card .cap{font-size:12px;color:var(--ink2);margin-bottom:6px}
.ch{position:relative;height:270px}
.tw{overflow-x:auto;border:1px solid var(--line);border-radius:8px;margin:10px 0 16px}
table{border-collapse:collapse;width:100%;font-size:13px}th,td{padding:7px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
th{font-size:11px;text-transform:uppercase;letter-spacing:.05em;color:var(--ink2);background:var(--soft);position:sticky;top:0}
td:first-child{min-width:150px}td.n,th.n{text-align:right;font-family:var(--mono);font-variant-numeric:tabular-nums;white-space:nowrap}
tr.hl td{background:var(--accent-soft)}tr:target td{background:var(--accent-soft)}
.pill{display:inline-block;font-size:11px;padding:1px 8px;border-radius:99px;border:1px solid var(--line);white-space:nowrap}
.pill.v{color:var(--good);border-color:#b9dcc6}.pill.m{color:var(--warn);border-color:#ecd3a6}.pill.c{color:#1c5cab;border-color:#b7d3f6}
.note{border-left:3px solid var(--accent);background:var(--soft);padding:10px 14px;margin:12px 0;font-size:13px;max-width:90ch}
.legend{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:12px;color:var(--ink2);margin:6px 0}.sw{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:5px;vertical-align:-1px}
ol.find{padding-left:20px;max-width:80ch}ol.find li{margin-bottom:10px}
.bar{display:flex;height:34px;border-radius:6px;overflow:hidden;gap:2px;margin:8px 0}.bar div{display:flex;align-items:center;justify-content:center;color:#fff;font:12px var(--mono);min-width:0}
canvas#grid{max-width:100%;border:1px solid var(--line);border-radius:8px}
@media (max-width:520px){.grid{grid-template-columns:1fr}header,nav,.controls,main{padding-left:16px;padding-right:16px}}
"""
HEAD=lambda title:f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
<style>{CSS}</style><script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.min.js"></script></head><body>"""
COMMON_JS=r"""
const PAL=['#2a78d6','#eb6834','#1baf7a','#eda100','#e87ba4','#008300','#6250d6','#e34948'];
const INK='#55524d',GRID='#eeebe6';
Chart.defaults.font.family="'DM Sans',system-ui,sans-serif";Chart.defaults.font.size=11;Chart.defaults.color=INK;
const charts={};
function line(id,labels,sets,o={}){const ds=sets.map((s,i)=>Object.assign({borderWidth:2,pointRadius:0,pointHoverRadius:4,tension:.15,borderColor:s.color||PAL[i],backgroundColor:s.fill||s.color||PAL[i],fill:false},s));
 const cfg={type:o.type||'line',data:{labels,datasets:ds},options:{responsive:true,maintainAspectRatio:false,animation:false,interaction:{mode:'index',intersect:false},
 plugins:{legend:{display:ds.filter(d=>!d.band).length>1,position:'top',align:'start',labels:{boxWidth:10,boxHeight:10,filter:(it,d)=>!d.datasets[it.datasetIndex].band}},tooltip:{filter:it=>!it.dataset.band,callbacks:o.tip?{label:o.tip}:{}}},
 scales:{x:{title:{display:!!o.xl,text:o.xl},grid:{display:false},ticks:{maxTicksLimit:11}},y:{type:o.log?'logarithmic':'linear',title:{display:!!o.yl,text:o.yl},grid:{color:GRID},beginAtZero:!o.log&&!o.free}}}};
 if(o.indexAxis){cfg.options.indexAxis=o.indexAxis;cfg.options.scales={x:{grid:{color:GRID},beginAtZero:true},y:{grid:{display:false}}};cfg.options.plugins.legend.display=false;}
 if(charts[id]){charts[id].destroy()} charts[id]=new Chart(document.getElementById(id),cfg);}
function band(mean,ci,color){return [{label:'hi',data:mean.map((m,i)=>m+ci[i]),borderWidth:0,band:true,color:color},{label:'lo',data:mean.map((m,i)=>m-ci[i]),borderWidth:0,band:true,fill:'-1',fill2:1,backgroundColor:color+'26',color:color}];}
function f(x,d=1){return (x==null||isNaN(x))?'n/a':Number(x).toLocaleString('en-IN',{minimumFractionDigits:d,maximumFractionDigits:d});}
function pm(a,d=2){return (a[0]>0?'+':'')+f(a[0],d)+' ± '+f(a[1],d);}
function pillFor(s){const c=s.startsWith('Verified')?'v':(s.startsWith('Calibrated')?'c':'m');return `<span class="pill ${c}">${s}</span>`;}
function regTable(reg,el){el.innerHTML='<table><thead><tr><th>ID</th><th>Parameter</th><th class="n">Value</th><th>Unit</th><th>Status</th><th>Source</th><th>Plausible range</th><th>Note</th></tr></thead><tbody>'+reg.map(r=>`<tr id="reg-${r.id}"><td class="num">${r.id}</td><td>${r.name}</td><td class="n">${r.value}</td><td>${r.unit}</td><td>${pillFor(r.status)}</td><td>${r.source}</td><td class="num">${r.range}</td><td>${r.note}</td></tr>`).join('')+'</tbody></table>';}
function tabs(names){const nav=document.querySelector('nav');function show(n){if(!names.includes(n))n=names[0];document.querySelectorAll('main>section').forEach(s=>s.hidden=s.id!=='t-'+n);nav.querySelectorAll('button').forEach(b=>b.setAttribute('aria-selected',b.dataset.t===n));window.dispatchEvent(new Event('tabshown'));}
 nav.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{try{location.hash=b.dataset.t}catch(e){} show(b.dataset.t)}));window.addEventListener('hashchange',()=>show(location.hash.slice(1)));show(location.hash.slice(1));return show;}
function goReg(id,show){show('sources');try{location.hash='sources'}catch(e){}const r=document.getElementById('reg-'+id);if(r){document.querySelectorAll('tr.hl').forEach(x=>x.classList.remove('hl'));r.classList.add('hl');r.scrollIntoView({block:'center'});}}
"""
SRC_NOTE="""<p class="sub">Every parameter in the model code carries the ID shown here. <span class="pill v">Verified</span> means the value was checked against the publisher or a report of the primary source in this project. <span class="pill c">Calibrated</span> means the value was set to hit a cited target. <span class="pill m">Modelling choice</span> means no defensible source was found; these are tested in the sensitivity analysis. Money is in real FY2025-26 rupees, deflated with CPI-Combined annual averages (RBI Handbook of Statistics). Table and page references for the survey figures are still owed for entries marked as verified via secondary report.</p>"""
# ------------------------------------------------------------------ main dashboard
LEVERS={"info_share":("B13a","Farmers who know the wholesale price","share of farmers","0 to 1"),"buyers_mean":("B15","Buyers a farmer can sell to","mean count","1 to 8"),
"theta":("C03","Pass-through of growth to the lowest incomes","0 = none, 1 = equal","0 to 1"),"exit_debt_multiple":("F01","Exit threshold, debt over income","multiple","2 to 6"),
"retail_markup":("H09","Retail markup over wholesale","ratio","0.3 to 1.5"),"growth":("C05","Real growth of top incomes","per year","0.01 to 0.05")}
lev_vals={k:sorted([float(x.split("|")[1]) for x in main["B"] if x.startswith(k+"|")]) for k in LEVERS}
main_html=HEAD("Agricultural Value Chain ABM")+f"""
<header><div class="brand">Alabaster Research</div><h1>India's agricultural value chain: who gains, who stays poor</h1>
<p class="sub">Agent-based model, version 6. 10,000 rural households over 50 years, real FY2025-26 rupees. Each line is the mean of 30 seeded runs. Shaded bands are 95% confidence intervals. The model shows what follows from its assumptions. It is not a forecast.</p></header>
<nav role="tablist"><button data-t="inequality">Inequality &amp; Asymmetry</button><button data-t="savings">Savings Dynamics</button><button data-t="money-flow">Money Flow</button><button data-t="agents">Agent Grid</button><button data-t="sources">Sources &amp; Assumptions</button></nav>
<div class="controls">
<div class="ctl"><label for="selP">Policy</label><select id="selP"></select><small>Amounts: <a href="#" data-reg="G01">G01</a> <a href="#" data-reg="G03">G03</a> <a href="#" data-reg="G07">G07</a> <a href="#" data-reg="G09a">G09a</a></small></div>
<div class="ctl"><label for="selC">Climate</label><select id="selC"></select><small>Source and range: <a href="#" data-reg="E01">E01</a> <a href="#" data-reg="E03b">E03b</a></small></div>
<div class="ctl"><label for="selL">Structural lever (one at a time)</label><select id="selL"><option value="">None</option></select><small id="levSrc">Applies to the current package under historical climate.</small></div>
<div class="ctl"><label for="rngL">Lever value: <span class="num" id="levVal">default</span></label><input type="range" id="rngL" min="0" max="0" step="1" value="0" disabled><small id="levRange">&nbsp;</small></div>
<div class="ctl"><label for="rngY">Year: <span class="num" id="yrVal">1</span></label><input type="range" id="rngY" min="1" max="50" step="1" value="1"><small>Tiles and the Money Flow and Agent Grid tabs follow this year.</small></div>
</div>
<main>
<section id="t-inequality"><h2>Inequality &amp; Asymmetry</h2><p class="sub" id="scenLabel"></p>
<div class="tiles" id="tiles"></div>
<div class="grid">
<div class="card"><h3>Households below the poverty line</h3><div class="cap">Share of households, %. Consumption against the World Bank $3.00 and $4.20 lines (2021 PPP).</div><div class="ch"><canvas id="cPov"></canvas></div></div>
<div class="card"><h3>Poverty by household type</h3><div class="cap">Share below the $4.20 line, %.</div><div class="ch"><canvas id="cPovT"></canvas></div></div>
<div class="card"><h3>Inequality</h3><div class="cap">Gini coefficient of household consumption and of income after transfers.</div><div class="ch"><canvas id="cGini"></canvas></div></div>
<div class="card"><h3>Income shares</h3><div class="cap">Share of total income, %.</div><div class="ch"><canvas id="cShare"></canvas></div></div>
<div class="card"><h3>Farmer's share of the consumer rupee</h3><div class="cap">Farm revenue as % of consumer food spending.</div><div class="ch"><canvas id="cFS"></canvas></div></div>
<div class="card"><h3>Mean income by class</h3><div class="cap">Rs thousand per household per year, log scale.</div><div class="ch"><canvas id="cInc"></canvas></div></div>
</div>
<div class="note">Income shares here are for a rural sample without top urban incomes. They cannot be compared with World Inequality Lab national shares (top 10%: 57.7% in 2022-23).</div></section>
<section id="t-savings"><h2>Savings Dynamics</h2><p class="sub">Financial savings and debt by class. Exits are farm households that left farming after debt stayed above the exit threshold.</p>
<div class="grid">
<div class="card"><h3>Mean financial savings by class</h3><div class="cap">Rs thousand per household, log scale.</div><div class="ch"><canvas id="cSav"></canvas></div></div>
<div class="card"><h3>Mean debt by class</h3><div class="cap">Rs thousand per household.</div><div class="ch"><canvas id="cDebt"></canvas></div></div>
<div class="card"><h3>Farm indebtedness</h3><div class="cap">% of farm households with debt, and institutional share of their debt, %.</div><div class="ch"><canvas id="cInd"></canvas></div></div>
<div class="card"><h3>Farm households that exited farming</h3><div class="cap">Cumulative count out of 5,400 farm households.</div><div class="ch"><canvas id="cEx"></canvas></div></div>
<div class="card"><h3>Wealth shares</h3><div class="cap">Share of net worth (land, savings, less debt), %.</div><div class="ch"><canvas id="cW"></canvas></div></div>
<div class="card"><h3>Households by class</h3><div class="cap">Count. Non-farm households move between tiers as consumption crosses the $4.20 line and four times that line.</div><div class="ch"><canvas id="cCnt"></canvas></div></div>
</div></section>
<section id="t-money-flow"><h2>Money Flow</h2><p class="sub">Every rupee of consumer food spending is paid to a farmer, a trader or a processor. Year <span class="num" id="mfYear"></span>.</p>
<h3>Where Rs 100 of consumer food spending goes</h3><div class="bar" id="mfBar"></div><div class="legend" id="mfLeg"></div>
<div class="tw"><table id="mfTab"></table></div>
<div class="grid"><div class="card"><h3>Value chain flows over time</h3><div class="cap">Rs thousand per household in the model per year.</div><div class="ch"><canvas id="cFlow"></canvas></div></div>
<div class="card"><h3>Government spending by scheme</h3><div class="cap">Rs thousand per household in the model per year.</div><div class="ch"><canvas id="cFisc"></canvas></div></div></div>
<div class="note">Institutional interest, trading costs and processing costs leave the model. The rest of the economy is not represented.</div></section>
<section id="t-agents"><h2>Agent Grid</h2><p class="sub">500 households from one run (seed 1, current package, historical climate). Year <span class="num" id="agYear"></span>. Square size shows consumption against the $4.20 line. A crimson outline marks debt above usual annual income.</p>
<div class="legend" id="agLeg"></div><canvas id="grid" width="1000" height="330"></canvas></section>
<section id="t-sources"><h2>Sources &amp; Assumptions</h2>{SRC_NOTE}<div class="tw" id="regT" style="max-height:70vh;overflow:auto"></div></section>
</main>
<script>const D={json.dumps(main,separators=(",",":"))};const LEV={json.dumps(LEVERS)};const LV={json.dumps(lev_vals)};
{COMMON_JS}
const yrs=Array.from({{length:50}},(_,i)=>i+1);const CL=D.classes;const show=tabs(['inequality','savings','money-flow','agents','sources']);
const selP=document.getElementById('selP'),selC=document.getElementById('selC'),selL=document.getElementById('selL'),rngL=document.getElementById('rngL'),rngY=document.getElementById('rngY');
for(const k in D.POLN)selP.add(new Option(D.POLN[k],k));for(const k in D.CLN)selC.add(new Option(D.CLN[k],k));for(const k in LEV)selL.add(new Option(LEV[k][1],k));
selP.value='sq';selC.value='base';
document.querySelectorAll('a[data-reg]').forEach(a=>a.addEventListener('click',e=>{{e.preventDefault();goReg(a.dataset.reg,show)}}));
function scen(){{const l=selL.value;if(l){{const v=LV[l][+rngL.value];let key=l+'|'+v;if(!D.B[key])key=Object.keys(D.B).find(k=>k.startsWith(l+'|')&&parseFloat(k.split('|')[1])===v);return [D.B[key],D.POLN.sq+' · '+D.CLN.base+' · '+LEV[l][1]+' = '+v];}}
 return [D.A[selP.value+'|'+selC.value],D.POLN[selP.value]+' · '+D.CLN[selC.value]];}}
function cls(s,k,o={{}}){{return CL.map((n,i)=>({{label:n,data:s.cls[k][i].map(v=>(o.log&&v<=0)?null:v)}}));}}
function draw(){{const [s,lab]=scen();document.getElementById('scenLabel').textContent='Scenario: '+lab;
 line('cPov',yrs,[{{label:'Below $3.00',data:s.hc3,color:PAL[7]}},...band(s.hc3,s.ci.hc3,PAL[7]),{{label:'Below $4.20',data:s.hc42,color:PAL[0]}},...band(s.hc42,s.ci.hc42,PAL[0])],{{xl:'Year',yl:'%'}});
 line('cPovT',yrs,[{{label:'Farm households',data:s.hc42_farm,color:PAL[2]}},{{label:'Non-farm households',data:s.hc42_nonfarm,color:PAL[6]}}],{{xl:'Year',yl:'%'}});
 line('cGini',yrs,[{{label:'Consumption',data:s.gini_cons,color:PAL[0]}},{{label:'Income',data:s.gini_inc,color:PAL[1]}}],{{xl:'Year',free:true}});
 line('cShare',yrs,[{{label:'Top 10%',data:s.top10,color:PAL[1]}},{{label:'Bottom 50%',data:s.bot50,color:PAL[0]}}],{{xl:'Year',yl:'%'}});
 line('cFS',yrs,[{{label:"Farmer's share",data:s.farmer_share,color:PAL[2]}}],{{xl:'Year',yl:'%'}});
 line('cInc',yrs,cls(s,'inc',{{log:true}}),{{xl:'Year',log:true}});
 line('cSav',yrs,cls(s,'sav',{{log:true}}),{{xl:'Year',log:true}});line('cDebt',yrs,cls(s,'debt'),{{xl:'Year'}});
 line('cInd',yrs,[{{label:'Farm households with debt',data:s.indebted_farm,color:PAL[1]}},{{label:'Institutional share of farm debt',data:s.inst_share,color:PAL[0]}}],{{xl:'Year',yl:'%'}});
 line('cEx',yrs,[{{label:'Exits',data:s.exits,color:PAL[7]}},...band(s.exits,s.ci.exits,PAL[7])],{{xl:'Year'}});
 line('cW',yrs,[{{label:'Top 10%',data:s.w_top10,color:PAL[1]}},{{label:'Bottom 50%',data:s.w_bot50,color:PAL[0]}}],{{xl:'Year',yl:'%'}});
 line('cCnt',yrs,cls(s,'count'),{{xl:'Year'}});
 const N=D.N;line('cFlow',yrs,[{{label:'Consumer food spending',data:s.f_cons.map(v=>v/N)}},{{label:'Farm revenue',data:s.f_farm.map(v=>v/N),color:PAL[2]}},{{label:'Trader margin',data:s.f_trader.map(v=>v/N),color:PAL[3]}},{{label:'Processing and retail margin',data:s.f_proc.map(v=>v/N),color:PAL[4]}}],{{xl:'Year'}});
 line('cFisc',yrs,[{{label:'PM-KISAN',data:s.c_pk.map(v=>v/N)}},{{label:'Fertiliser subsidy',data:s.c_fert.map(v=>v/N)}},{{label:'PMFBY premium subsidy',data:s.c_pmfby.map(v=>v/N)}},{{label:'DBT',data:s.c_dbt.map(v=>v/N)}}],{{xl:'Year'}});
 year();}}
function year(){{const [s]=scen();const y=+rngY.value-1;document.getElementById('yrVal').textContent=y+1;
 const T=[['Below $3.00 line',f(s.hc3[y])+'%','± '+f(s.ci.hc3[y],2)],['Below $4.20 line',f(s.hc42[y])+'%','± '+f(s.ci.hc42[y],2)],['Consumption Gini',f(s.gini_cons[y],3),'HCES rural 2023-24: 0.237'],['Top 10% income share',f(s.top10[y])+'%','rural sample'],['Bottom 50% income share',f(s.bot50[y])+'%','rural sample'],["Farmer's share of consumer rupee",f(s.farmer_share[y])+'%','RBI: 33-37% vegetables, ~70% milk'],['Farm exits to date',f(s.exits[y],0),'of 5,400 farm households']];
 document.getElementById('tiles').innerHTML=T.map(t=>`<div class="tile"><div class="k">${{t[0]}}</div><div class="v">${{t[1]}}</div><div class="s">${{t[2]}}</div></div>`).join('');
 document.getElementById('mfYear').textContent=y+1;const c=s.f_cons[y],parts=[['Farmers',s.f_farm[y],PAL[2]],['Traders',s.f_trader[y],PAL[3]],['Processing and retail',s.f_proc[y],PAL[4]]];
 document.getElementById('mfBar').innerHTML=parts.map(p=>`<div style="flex:${{p[1]}};background:${{p[2]}}" title="${{p[0]}}">${{f(p[1]/c*100)}}</div>`).join('');
 document.getElementById('mfLeg').innerHTML=parts.map(p=>`<span><span class="sw" style="background:${{p[2]}}"></span>${{p[0]}}: Rs ${{f(p[1]/c*100)}}</span>`).join('');
 const N=D.N,rows=[['Consumer food spending','Consumers','Retail',c],['Farm revenue','Traders','Farmers',s.f_farm[y]],['Trader gross margin','Wholesale buyers','Traders',s.f_trader[y]],['Processing and retail margin','Consumers','Processors and retailers',s.f_proc[y]],['Interest on non-institutional debt (due)','Borrowers','Traders, as lenders',s.f_int_inf[y]],['Interest on institutional debt (due)','Borrowers','Banks, outside the model',s.f_int_inst[y]],['PM-KISAN','Government','Eligible farm households',s.c_pk[y]],['Fertiliser subsidy','Government','Farmers, as lower input cost',s.c_fert[y]],['PMFBY premium subsidy','Government','Insurers, for enrolled farmers',s.c_pmfby[y]],['DBT','Government','Households identified as poor',s.c_dbt[y]]];
 document.getElementById('mfTab').innerHTML='<thead><tr><th>Flow</th><th>From</th><th>To</th><th class="n">Rs thousand per household</th></tr></thead><tbody>'+rows.map(r=>`<tr><td>${{r[0]}}</td><td>${{r[1]}}</td><td>${{r[2]}}</td><td class="n">${{f(r[3]/N,2)}}</td></tr>`).join('')+'</tbody>';
 grid(y);}}
function grid(y){{document.getElementById('agYear').textContent=y+1;const cv=document.getElementById('grid'),g=cv.getContext('2d');g.clearRect(0,0,cv.width,cv.height);const G=D.grid[y],cols=40,cs=25;
 for(let i=0;i<G[0].length;i++){{const x=(i%cols)*cs,yy=Math.floor(i/cols)*cs,r=Math.max(.28,Math.min(1,G[1][i]/3)),sz=(cs-5)*r,o=(cs-sz)/2;g.fillStyle=PAL[G[0][i]];g.fillRect(x+o,yy+o,sz,sz);if(G[2][i]){{g.strokeStyle='#9B1C1C';g.lineWidth=1.5;g.strokeRect(x+2,yy+2,cs-4,cs-4);}}}}}}
document.getElementById('agLeg').innerHTML=CL.map((n,i)=>`<span><span class="sw" style="background:${{PAL[i]}}"></span>${{n}}</span>`).join('');
selL.addEventListener('change',()=>{{const l=selL.value;if(l){{rngL.disabled=false;rngL.max=LV[l].length-1;const P0={{info_share:.3,buyers_mean:3,theta:.5,exit_debt_multiple:4,retail_markup:.6,growth:.03}}[l];rngL.value=LV[l].indexOf(P0);selP.disabled=selC.disabled=true;document.getElementById('levSrc').innerHTML='Register <a href="#" id="levA">'+LEV[l][0]+'</a> · '+LEV[l][2];document.getElementById('levA').addEventListener('click',e=>{{e.preventDefault();goReg(LEV[l][0],show)}});document.getElementById('levRange').textContent='Plausible range: '+LEV[l][3];}}else{{rngL.disabled=true;selP.disabled=selC.disabled=false;document.getElementById('levSrc').textContent='Applies to the current package under historical climate.';document.getElementById('levRange').innerHTML='&nbsp;';}}upL();draw();}});
function upL(){{const l=selL.value;document.getElementById('levVal').textContent=l?LV[l][+rngL.value]:'default';}}
rngL.addEventListener('input',()=>{{upL();draw()}});selP.addEventListener('change',draw);selC.addEventListener('change',draw);rngY.addEventListener('input',year);
regTable(D.reg,document.getElementById('regT'));draw();
</script></body></html>"""
open('site/abm_alabaster_v3.html','w').write(main_html)
# ------------------------------------------------------------------ policy page: key findings text from data
R=pol["race"]["base"]; rb={r["p"]:r for r in R}
mixb=pol["mix"]["base"]; B=pol["budget"]
sens=pol["sens"]; ok=sum(1 for d in sens.values() if d["dbt"]["d"][2]<d["pk"]["d"][2]<d["fert"]["d"][2]); tot=len(sens)
exr=sum(1 for d in sens.values() if min(("pk","fert","dbt"),key=lambda p:d[p]["d"][3])=="dbt")
ev=pol["ev"]; T=tr
def pmt(a,d=2): return f"{a[0]:+.{d}f} ± {a[1]:.{d}f}"
per=lambda p:rb[p]["d42"][0]/rb[p]["cost"]
find=f"""<ol class="find">
<li><b>No instrument has a threshold.</b> Poverty and farm exits respond almost in proportion to the amount spent. PM-KISAN at Rs 6k lowers the share of households below the $4.20 line by {abs(rb['pk']['d42'][0]):.2f} points (95% CI ± {rb['pk']['d42'][1]:.2f}) on average over 20 years. Doubling the amount roughly doubles the effect. The v5 thresholds of Rs 12k and Rs 13k are withdrawn.</li>
<li><b>Per rupee, a transfer targeted at poor households reduces poverty most.</b> Each Rs 1,000 per household per year lowers $4.20 poverty by {abs(per('dbt')):.2f} points through the targeted transfer, {abs(per('pk')):.2f} through PM-KISAN and {abs(per('fert')):.2f} through the fertiliser subsidy. The fertiliser subsidy is paid per hectare, so most of it reaches larger farms. PM-KISAN reaches only farm households. Non-farm rural households are poorer on average in the model and get neither.</li>
<li><b>With the budget of the current package (Rs {B:.1f}k per household per year), the best mix tested puts all of it into the targeted transfer.</b> That lowers $3.00 poverty by {abs(mixb['0.0|0.0|1.0|0']['d'][0]):.1f} points and $4.20 poverty by {abs(mixb['0.0|0.0|1.0|0']['d'][1]):.1f} points over 20 years. All of it into PM-KISAN gives {abs(mixb['1.0|0.0|0.0|0']['d'][0]):.1f} and {abs(mixb['1.0|0.0|0.0|0']['d'][1]):.1f}. All of it into fertiliser gives {abs(mixb['0.0|1.0|0.0|0']['d'][0]):.1f} and {abs(mixb['0.0|1.0|0.0|0']['d'][1]):.1f}. The order holds under all three climate regimes tested and in {ok} of {tot} sensitivity runs on modelling choices.</li>
<li><b>This ranking rests on assumptions the model does not test.</b> Targeting is assumed to miss 20% of poor households and include 10% of others. Farmers do not change fertiliser use or yields when the subsidy changes. Transfers are not invested. If any of these is wrong in the direction that favours farm support, the gap narrows.</li>
<li><b>For keeping farmers in farming, PM-KISAN and the targeted transfer are close.</b> At equal budget each prevents about {abs(mixb['1.0|0.0|0.0|0']['d'][3]):.0f} of roughly {mixb['none']['mean'][3]:.0f} exits over 20 years. The order between them changes with the exit rule, which is a modelling choice. The targeted transfer prevents the most exits in {exr} of {tot} sensitivity runs.</li>
<li><b>PMFBY at current enrolment barely moves poverty.</b> The effect on $4.20 poverty is {pmt(rb['pmfby']['d42'])} points. Per rupee of premium subsidy it is comparable to PM-KISAN, but the scheme is small and pays on area yield, not on a household's own loss. The model understates PMFBY's fiscal cost, so this result is weak.</li>
<li><b>No instrument, as designed, absorbs a large shock.</b> One nationwide event with a 30% yield loss raises $4.20 poverty by {ev['none|0.3']['peak42'][0]:.0f} points in that year with no policy and by {ev['sq|0.3']['peak42'][0]:.0f} points with the current package. A 15% loss adds {ev['none|0.15']['peak42'][0]:.0f} points and a 50% loss {ev['none|0.5']['peak42'][0]:.0f} points. Farm households lose output and non-farm households pay more for food; in a 30% event the wholesale price rises by about 57%. The model has no public distribution system, buffer stocks or imports, so it overstates these price spikes.</li>
<li><b>Harsher climate raises poverty but does not change the ranking.</b> With shocks twice as frequent and 1.5 times as severe, average $4.20 poverty with no policy is {pol['race']['ext'][0]['hc42']:.1f}% against {pol['race']['base'][0]['hc42']:.1f}% under historical climate. Per rupee, PM-KISAN and the fertiliser subsidy do slightly more under harsher climate and the targeted transfer slightly less.</li>
<li><b>Growth at the top reaches the poor only through the pass-through parameter.</b> With no pass-through, raising top-income growth from 0 to 5% a year lowers $4.20 poverty from {T['0.0|0.0']['m'][1]:.1f}% to {T['0.0|0.05']['m'][1]:.1f}% through food demand and farm prices, but raises $3.00 poverty from {T['0.0|0.0']['m'][0]:.1f}% to {T['0.0|0.05']['m'][0]:.1f}% because food costs more. With full pass-through the same growth lowers $3.00 poverty to {T['1.0|0.05']['m'][0]:.1f}%. The model does not say which pass-through is right. It shows that the result depends on it.</li>
</ol>"""
pol_html=HEAD("Agricultural Policy Analysis")+f"""
<header><div class="brand">Alabaster Research</div><h1>Which farm and welfare policies reduce rural poverty most?</h1>
<p class="sub">Policy analysis from the version 6 agent-based model. Effects are differences from the same seeded runs with no policy, so climate histories are identical. Figures are means over 30 seeds (20 for mixes) with 95% confidence intervals. Unless stated, effects are averages over years 1 to 20.</p></header>
<nav role="tablist"><button data-t="horse-race">Policy Horse Race</button><button data-t="sensitivity">Subsidy Sensitivity</button><button data-t="equal-budget">Equal Budget</button><button data-t="climate-events">Climate Events</button><button data-t="key-findings">Key Findings</button><button data-t="sources">Sources &amp; Assumptions</button></nav>
<main>
<section id="t-horse-race"><h2>Policy Horse Race</h2><p class="sub">Each policy at its current design. Costs differ widely, so compare the last column, not the levels.</p>
<div class="controls" style="padding:10px 14px;border:1px solid var(--line);border-radius:8px"><div class="ctl"><label for="hrC">Climate</label><select id="hrC"></select><small>Register <a href="#" data-reg="E01">E01</a>, <a href="#" data-reg="E03b">E03b</a></small></div></div>
<div class="tw"><table id="hrT"></table></div>
<div class="grid"><div class="card"><h3>Poverty reduction per Rs 1,000 per household per year</h3><div class="cap">Percentage points of households lifted above the $4.20 line.</div><div class="ch"><canvas id="hrB"></canvas></div></div>
<div class="card"><h3>Reduction in the poverty gap per Rs 1,000 per household per year</h3><div class="cap">Points of the $4.20 poverty gap index.</div><div class="ch"><canvas id="hrG"></canvas></div></div></div></section>
<section id="t-sensitivity"><h2>Subsidy Sensitivity</h2><p class="sub">One instrument at a time, historical climate. The slider snaps to the amounts that were simulated.</p>
<div class="controls" style="padding:10px 14px;border:1px solid var(--line);border-radius:8px"><div class="ctl"><label for="seI">Instrument</label><select id="seI"></select><small id="seSrc"></small></div>
<div class="ctl"><label for="seR">Amount: <span class="num" id="seV"></span></label><input type="range" id="seR" min="0" max="1" step="1" value="0"><small id="seRange"></small></div></div>
<div class="tiles" id="seTiles"></div>
<div class="grid"><div class="card"><h3>Change in poverty headcount</h3><div class="cap">Percentage points against no policy.</div><div class="ch"><canvas id="seP"></canvas></div></div>
<div class="card"><h3>Change in farm exits by year 20</h3><div class="cap">Households, out of 5,400 farm households.</div><div class="ch"><canvas id="seE"></canvas></div></div>
<div class="card"><h3>Fiscal cost</h3><div class="cap">Rs thousand per household in the model per year.</div><div class="ch"><canvas id="seC"></canvas></div></div>
<div class="card"><h3>Poverty reduction per Rs 1,000</h3><div class="cap">Points of $4.20 headcount per Rs 1,000 per household. A flat line means no threshold.</div><div class="ch"><canvas id="seX"></canvas></div></div></div></section>
<section id="t-equal-budget"><h2>Equal Budget</h2><p class="sub">Every mix spends at most the cost of the current package: Rs <span class="num">{B:.2f}</span> thousand per household per year. Shares go to PM-KISAN, the fertiliser subsidy and the targeted transfer. PMFBY is an add-on at full enrolment with no farmer premium. Transfers to poor households spend less than budgeted when fewer households are poor.</p>
<div class="controls" style="padding:10px 14px;border:1px solid var(--line);border-radius:8px"><div class="ctl"><label for="mxC">Climate</label><select id="mxC"></select></div><div class="ctl"><label for="mxS">Rank by</label><select id="mxS"><option value="2">Poverty gap ($4.20)</option><option value="0">Headcount below $3.00</option><option value="1">Headcount below $4.20</option><option value="3">Farm exits by year 20</option></select></div></div>
<div class="tw"><table id="mxT"></table></div>
<h3>Does the ranking survive the modelling choices?</h3><p class="sub">Each row changes one modelling choice to the low or high end of its range and reruns the three single-instrument options at equal budget (10 seeds).</p><div class="tw" style="max-height:60vh;overflow:auto"><table id="snT"></table></div></section>
<section id="t-climate-events"><h2>Climate Events</h2><p class="sub">One nationwide event in year 10, on top of the historical climate. Lines show the change in the share of households below the $4.20 line against the same runs without the event.</p>
<div class="controls" style="padding:10px 14px;border:1px solid var(--line);border-radius:8px"><div class="ctl"><label for="evP">Policy</label><select id="evP"></select></div></div>
<div class="grid"><div class="card"><h3>Extra poverty after the event</h3><div class="cap">Percentage points, $4.20 line.</div><div class="ch"><canvas id="evL"></canvas></div></div>
<div class="card"><h3>Extra poverty in the event year, by policy</h3><div class="cap">Percentage points, $4.20 line, 30% yield loss.</div><div class="ch"><canvas id="evB"></canvas></div></div></div>
<div class="tw"><table id="evT"></table></div>
<div class="note">The model has no public distribution system, buffer stocks or trade. Food prices rise sharply when national output falls. Read these as upper bounds on the price channel.</div></section>
<section id="t-key-findings"><h2>Key Findings</h2><p class="sub">What the model shows under its assumptions. None of this is a forecast, and none of it replaces evaluation evidence.</p>{find}</section>
<section id="t-sources"><h2>Sources &amp; Assumptions</h2>{SRC_NOTE}<div class="tw" id="regT" style="max-height:70vh;overflow:auto"></div></section>
</main>
<script>const D={json.dumps(pol,separators=(",",":"))};
{COMMON_JS}
const show=tabs(['horse-race','sensitivity','equal-budget','climate-events','key-findings','sources']);
document.querySelectorAll('a[data-reg]').forEach(a=>a.addEventListener('click',e=>{{e.preventDefault();goReg(a.dataset.reg,show)}}));
const PC={{pk:PAL[0],fert:PAL[1],pmfby:PAL[2],dbt:PAL[3],sq:PAL[6],all:PAL[4]}};
const hrC=document.getElementById('hrC'),mxC=document.getElementById('mxC');for(const k in D.CLN)hrC.add(new Option(D.CLN[k],k));hrC.value='base';
for(const k of ['base','freq','ext'])mxC.add(new Option(D.CLN[k],k));
function race(){{const R=D.race[hrC.value];document.getElementById('hrT').innerHTML='<thead><tr><th style="min-width:240px">Policy</th><th class="n">Cost, Rs k per household</th><th class="n">Below $3.00, %</th><th class="n">Change</th><th class="n">Below $4.20, %</th><th class="n">Change</th><th class="n">Poverty gap, change</th><th class="n">Exits by year 20, change</th><th class="n">$4.20 points per Rs 1k</th></tr></thead><tbody>'+R.map(r=>`<tr><td>${{D.POLN[r.p]}}</td><td class="n">${{f(r.cost,2)}}</td><td class="n">${{f(r.hc3,2)}}</td><td class="n">${{r.p=='none'?'':pm(r.d3)}}</td><td class="n">${{f(r.hc42,2)}}</td><td class="n">${{r.p=='none'?'':pm(r.d42)}}</td><td class="n">${{r.p=='none'?'':pm(r.dg,3)}}</td><td class="n">${{r.p=='none'?f(r.ex,0):pm(r.dex,1)}}</td><td class="n">${{r.cost>0?f(-r.d42[0]/r.cost,2):''}}</td></tr>`).join('')+'</tbody>';
 const X=R.filter(r=>r.cost>0);const mk=(id,fn,d)=>line(id,X.map(r=>D.POLN[r.p].replace(' (PM-KISAN + fertiliser + PMFBY)','')),[{{label:'per Rs 1,000',data:X.map(fn),backgroundColor:X.map(r=>PC[r.p]),borderWidth:0,borderRadius:4,maxBarThickness:28}}],{{type:'bar',indexAxis:'y',tip:c=>f(c.parsed.x,d)}});
 mk('hrB',r=>-r.d42[0]/r.cost,2);mk('hrG',r=>-r.dg[0]/r.cost,3);}}
hrC.addEventListener('change',race);race();
const SI={{pk_amount:['PM-KISAN amount','Rs thousand per eligible farm household per year','G01',6,'0 to 36 simulated. Current: 6.'],fert_rate:['Fertiliser subsidy','Rs thousand per operated hectare per year','G03',10.9,'0 to 32.7 simulated. Current: about 10.9.'],pmfby_enrol:['PMFBY enrolment','share of farmers enrolled','G07',0.27,'0 to 1. Current: about 0.27.'],dbt_amount:['Targeted transfer amount','Rs thousand per identified poor household per year','G09a',6,'0 to 36 simulated. Hypothetical scheme.']}};
const seI=document.getElementById('seI'),seR=document.getElementById('seR');for(const k in SI)seI.add(new Option(SI[k][0],k));
function sens(reset){{const k=seI.value,S=D.sweep[k],x=S.map(r=>r.v);if(reset){{seR.max=S.length-1;seR.value=x.indexOf(SI[k][3]);}}const r=S[+seR.value];
 document.getElementById('seV').textContent=r.v+' ('+SI[k][1]+')';document.getElementById('seSrc').innerHTML='Source: register <a href="#" id="seA">'+SI[k][2]+'</a>';document.getElementById('seA').addEventListener('click',e=>{{e.preventDefault();goReg(SI[k][2],show)}});document.getElementById('seRange').textContent='Range: '+SI[k][4];
 document.getElementById('seTiles').innerHTML=[['Cost per household','Rs '+f(r.cost,2)+'k',''],['Below $3.00, change',f(r.d3[0],2)+' pts','± '+f(r.d3[1],2)],['Below $4.20, change',f(r.d42[0],2)+' pts','± '+f(r.d42[1],2)],['Poverty gap, change',f(r.dg[0],3),'± '+f(r.dg[1],3)],['Exits by year 20, change',f(r.dex[0],1),'± '+f(r.dex[1],1)]].map(t=>`<div class="tile"><div class="k">${{t[0]}}</div><div class="v">${{t[1]}}</div><div class="s">${{t[2]}}</div></div>`).join('');
 const pr=S.map((q,i)=>i==+seR.value?6:2);
 line('seP',x,[{{label:'Below $3.00',data:S.map(q=>q.d3[0]),color:PAL[7],pointRadius:pr}},...band(S.map(q=>q.d3[0]),S.map(q=>q.d3[1]),PAL[7]),{{label:'Below $4.20',data:S.map(q=>q.d42[0]),color:PAL[0],pointRadius:pr}},...band(S.map(q=>q.d42[0]),S.map(q=>q.d42[1]),PAL[0])],{{xl:SI[k][1],yl:'points',free:true}});
 line('seE',x,[{{label:'Exits',data:S.map(q=>q.dex[0]),color:PAL[7],pointRadius:pr}},...band(S.map(q=>q.dex[0]),S.map(q=>q.dex[1]),PAL[7])],{{xl:SI[k][1],free:true}});
 line('seC',x,[{{label:'Cost',data:S.map(q=>q.cost),color:PAL[6],pointRadius:pr}}],{{xl:SI[k][1]}});
 line('seX',x.slice(1),[{{label:'Points per Rs 1,000',data:S.slice(1).map(q=>-q.d42[0]/q.cost),color:PAL[2],pointRadius:3}}],{{xl:SI[k][1]}});}}
seI.addEventListener('change',()=>sens(true));seR.addEventListener('input',()=>sens(false));sens(true);
function mixName(k){{const [a,b,c,i]=k.split('|').map(Number);const p=[];if(a)p.push(a*100+'% PM-KISAN');if(b)p.push(b*100+'% fertiliser');if(c)p.push(c*100+'% targeted transfer');return p.join(' + ')+(i?' + PMFBY for all':'');}}
function mix(){{const M=D.mix[mxC.value],j=+document.getElementById('mxS').value;const rows=Object.entries(M).filter(e=>e[0]!='none').sort((a,b)=>a[1].d[j]-b[1].d[j]);
 document.getElementById('mxT').innerHTML='<thead><tr><th>Rank</th><th>Mix</th><th class="n">Actual cost, Rs k per household</th><th class="n">Below $3.00, change</th><th class="n">Below $4.20, change</th><th class="n">Poverty gap, change</th><th class="n">Exits by year 20, change</th></tr></thead><tbody>'+rows.slice(0,12).concat(rows.slice(-3)).map((e,i)=>{{const v=e[1];return `<tr${{i==0?' class="hl"':''}}><td class="n">${{i<12?i+1:rows.length-14+i}}</td><td>${{mixName(e[0])}}</td><td class="n">${{f(v.mean[4],2)}}</td><td class="n">${{pm([v.d[0],v.ci[0]])}}</td><td class="n">${{pm([v.d[1],v.ci[1]])}}</td><td class="n">${{pm([v.d[2],v.ci[2]],3)}}</td><td class="n">${{pm([v.d[3],v.ci[3]],1)}}</td></tr>`}}).join('')+'</tbody>';}}
mxC.addEventListener('change',mix);document.getElementById('mxS').addEventListener('change',mix);mix();
(function(){{const N={{pk:'PM-KISAN',fert:'Fertiliser',dbt:'Targeted transfer'}};document.getElementById('snT').innerHTML='<thead><tr><th>Modelling choice</th><th class="n">Value</th><th class="n">Gap change: PM-KISAN</th><th class="n">Fertiliser</th><th class="n">Targeted transfer</th><th>Order on poverty gap</th><th>Most exits prevented</th></tr></thead><tbody>'+Object.entries(D.sens).map(([k,d])=>{{const [nm,tag,v]=k.split('|');const o=['pk','fert','dbt'].sort((a,b)=>d[a].d[2]-d[b].d[2]).map(p=>N[p]).join(' > ');const e=['pk','fert','dbt'].sort((a,b)=>d[a].d[3]-d[b].d[3])[0];const r=D.reg.find(r=>r.key==nm);return `<tr><td>${{r?r.id+' · '+r.name:nm}}</td><td class="n">${{v}}</td><td class="n">${{f(d.pk.d[2],2)}}</td><td class="n">${{f(d.fert.d[2],2)}}</td><td class="n">${{f(d.dbt.d[2],2)}}</td><td>${{o}}</td><td>${{N[e]}}</td></tr>`}}).join('')+'</tbody>';}})();
const evP=document.getElementById('evP');for(const k in D.POLN)evP.add(new Option(D.POLN[k],k));evP.value='sq';
function evd(){{const p=evP.value,y=Array.from({{length:25}},(_,i)=>i+1);line('evL',y,[['0.15','15% yield loss',PAL[3]],['0.3','30% yield loss',PAL[1]],['0.5','50% yield loss',PAL[7]]].map(a=>({{label:a[1],data:D.ev[p+'|'+a[0]].d42,color:a[2]}})),{{xl:'Year',yl:'points',free:true}});
 const ks=Object.keys(D.POLN);line('evB',ks.map(k=>D.POLN[k].replace(' (PM-KISAN + fertiliser + PMFBY)','')),[{{label:'points',data:ks.map(k=>D.ev[k+'|0.3'].peak42[0]),backgroundColor:ks.map(k=>PC[k]||'#8a8680'),borderWidth:0,borderRadius:4,maxBarThickness:24}}],{{type:'bar',indexAxis:'y'}});
 document.getElementById('evT').innerHTML='<thead><tr><th>Policy</th><th>Yield loss</th><th class="n">Extra $4.20 poverty, event year</th><th class="n">Extra $3.00 poverty, event year</th><th class="n">Point-years of extra $4.20 poverty, years 10-20</th><th class="n">Extra exits by year 25</th></tr></thead><tbody>'+ks.flatMap(k=>['0.15','0.3','0.5'].map(L=>{{const v=D.ev[k+'|'+L];return `<tr><td>${{D.POLN[k]}}</td><td class="n">${{L*100}}%</td><td class="n">${{pm(v.peak42)}}</td><td class="n">${{pm(v.peak3)}}</td><td class="n">${{f(v.cum42,1)}}</td><td class="n">${{pm(v.dex,1)}}</td></tr>`}})).join('')+'</tbody>';}}
evP.addEventListener('change',evd);evd();regTable(D.reg,document.getElementById('regT'));
</script></body></html>"""
open('site/policy_analysis_v2.html','w').write(pol_html)
open('out/key_findings.html','w').write(find)
import os; print(os.path.getsize('site/abm_alabaster_v3.html'),os.path.getsize('site/policy_analysis_v2.html'), ok, tot, exr)
