import json, numpy as np, model_v6 as M
R=json.load(open('out/results_main.json')); X=json.load(open('out/results_mix.json'))
A,B,C,E=R["A"],R["B"],R["C"],R["E"]
def cost(a,y0=0,y1=20): return float(np.mean(np.array(a["c_pk"][y0:y1])+np.array(a["c_fert"][y0:y1])+np.array(a["c_pmfby"][y0:y1])+np.array(a["c_dbt"][y0:y1]))/1e4)
def paired(a,b,k,y0=0,y1=20,last=False):
    xa=np.array(a["seed"][k]); xb=np.array(b["seed"][k])
    x=(xa[:,y1-1]-xb[:,y1-1]) if last else (xa[:,y0:y1].mean(1)-xb[:,y0:y1].mean(1))
    return [round(float(x.mean()),3), round(float(1.96*x.std(ddof=1)/np.sqrt(len(x))),3)]
def lvl(a,k,y0=0,y1=20): return round(float(np.mean(a[k][y0:y1])),3)
POLN={"none":"No policy","pk":"PM-KISAN","fert":"Fertiliser subsidy","pmfby":"PMFBY","dbt":"DBT to poor households","sq":"Current package (PM-KISAN + fertiliser + PMFBY)","all":"Current package + DBT"}
CLN={"none":"No climate shocks","base":"Historical climate","freq":"Shocks twice as frequent","sev":"Shocks 1.5x as severe","ext":"Twice as frequent and 1.5x as severe"}
# horse race
race={}
for c in CLN:
    b=A[f"none|{c}"]; rows=[]
    for p in POLN:
        a=A[f"{p}|{c}"]; co=cost(a)
        rows.append(dict(p=p,cost=round(co,2),hc3=lvl(a,"hc3"),hc42=lvl(a,"hc42"),gap=lvl(a,"gap42"),ex=round(a["exits"][19],1),
            d3=paired(a,b,"hc3"),d42=paired(a,b,"hc42"),dg=paired(a,b,"gap42"),dex=paired(a,b,"exits",last=True),
            d3_50=paired(a,b,"hc3",0,50),d42_50=paired(a,b,"hc42",0,50)))
    race[c]=rows
# sweeps
sweep={}
for nm in ["pk_amount","fert_rate","pmfby_enrol","dbt_amount"]:
    ks=sorted([k for k in C if k.startswith(nm+"|")],key=lambda k:float(k.split("|")[1])); b=A["none|base"]; rows=[]
    for k in ks:
        a=C[k]; rows.append(dict(v=float(k.split("|")[1]),cost=round(cost(a),2),d3=paired(a,b,"hc3"),d42=paired(a,b,"hc42"),dg=paired(a,b,"gap42"),dex=paired(a,b,"exits",last=True)))
    sweep[nm]=rows
# events: effect of a single nationwide event in year 10 relative to the same seeds without it
ev={}
for p in ["none","pk","fert","pmfby","dbt","sq","all"]:
    b=A[f"{p}|base"]
    for L in ["0.15","0.3","0.5"]:
        a=E[f"{p}|{L}"]
        xa=np.array(a["seed"]["hc42"]); xb=np.array(b["seed"]["hc42"])[:,:25]; d=xa-xb
        x3=np.array(a["seed"]["hc3"])-np.array(b["seed"]["hc3"])[:,:25]
        ex=np.array(a["seed"]["exits"])[:,24]-np.array(b["seed"]["exits"])[:,24]
        ev[f"{p}|{L}"]=dict(d42=[round(float(v),3) for v in d.mean(0)], d3=[round(float(v),3) for v in x3.mean(0)],
            peak42=[round(float(d[:,9].mean()),2),round(float(1.96*d[:,9].std(ddof=1)/np.sqrt(30)),2)],
            peak3=[round(float(x3[:,9].mean()),2),round(float(1.96*x3[:,9].std(ddof=1)/np.sqrt(30)),2)],
            cum42=round(float(d[:,9:20].sum(1).mean()),2), dex=[round(float(ex.mean()),1),round(float(1.96*ex.std(ddof=1)/np.sqrt(30)),1)])
# trim series for the main dashboard
KEEP=["hc3","hc42","gap42","gini_inc","gini_cons","top10","bot50","w_top10","w_bot50","farmer_share","price","exits","indebted_farm","inst_share","debt_farm","shock_regions","f_farm","f_trader","f_proc","f_cons","f_int_inf","f_int_inst","c_pk","c_fert","c_pmfby","c_dbt","hc42_farm","hc42_nonfarm"]
def trim(a):
    d={k:[round(v,3 if k.startswith('gini') else 2) for v in a[k]] for k in KEEP}; d["ci"]={k:[round(v,2) for v in a["ci"][k]] for k in ["hc3","hc42","gap42","exits"]}
    d["cls"]={k:[[round(v) if k!="hc42c" else round(v,1) for v in row] for row in a["cls"][k]] for k in ["inc","cons","sav","debt","count","hc42c"]}
    return d
main=dict(A={k:trim(v) for k,v in A.items()},B={k:trim(v) for k,v in B.items()},POLN=POLN,CLN=CLN,classes=M.CLASSES,lines=[round(M.LINE3*4.5,1),round(M.LINE42*4.5,1)],N=10000)
g=M.run(1,years=50,sample=500,pk_on=True,fert_on=True,pmfby_on=True)["grid"]
main["grid"]=[[yr[0],[round(v,1) for v in yr[1]],yr[2]] for yr in g]
import register_v6 as RG
main["reg"]=RG.REG
json.dump(main,open("out/data_main.json","w"),separators=(",",":"))
pol=dict(race=race,sweep=sweep,ev=ev,mix=X["mix"],sens=X["sens"],budget=round(X["budget_per_hh"],2),POLN=POLN,CLN=CLN,reg=RG.REG)
json.dump(pol,open("out/data_policy.json","w"),separators=(",",":"))
import os; print(os.path.getsize("out/data_main.json")/1e6, os.path.getsize("out/data_policy.json")/1e6)
print("SWEEPS (vs no policy, historical climate, mean yrs 1-20)")
for nm,rows in sweep.items():
    for r in rows: print(f"  {nm:12s} {r['v']:6.2f} cost/hh {r['cost']:5.2f} dHC3 {r['d3'][0]:6.2f}±{r['d3'][1]:.2f} dHC42 {r['d42'][0]:6.2f}±{r['d42'][1]:.2f} dGap {r['dg'][0]:6.3f} dExits {r['dex'][0]:6.1f}±{r['dex'][1]:.1f}", "per Rs1k: HC42 %.2f gap %.3f"%((r['d42'][0]/r['cost'], r['dg'][0]/r['cost']) if r['cost']>0 else (0,0)))
print("EVENTS: peak change in HC42 / HC3 in event year, exits by yr 25")
for k,v in ev.items(): print("  ",k,v["peak42"],v["peak3"],"cum pp-years",v["cum42"],"exits",v["dex"])
print("MIX budget/hh",X["budget_per_hh"])
for c,d in X["mix"].items():
    items=[(k,v) for k,v in d.items() if k!="none"]
    print(" ",c,"none",d["none"]["mean"])
    for crit,idx in (("gap",2),("hc3",0),("hc42",1),("exits",3)):
        best=sorted(items,key=lambda kv:kv[1]["d"][idx])[:3]
        print("    best by",crit,[(k,v["d"][idx],v["ci"][idx],v["mean"][4]) for k,v in best])
    for k in ["1.0|0.0|0.0|0","0.0|1.0|0.0|0","0.0|0.0|1.0|0","0.0|0.0|1.0|1","0.25|0.0|0.75|0","0.5|0.0|0.5|0"]:
        v=d[k]; print("    ",k,"d[hc3,hc42,gap,exits]",v["d"][:4],"ci",v["ci"][:4],"cost",v["mean"][4])
print("SENS: ranking by gap reduction (pk, fert, dbt) and by hc42")
for k,d in X["sens"].items():
    g_={p:d[p]["d"][2] for p in ["pk","fert","dbt"]}; h={p:d[p]["d"][1] for p in ["pk","fert","dbt"]}; e={p:d[p]["d"][3] for p in ["pk","fert","dbt"]}
    print("  %-28s gap order %s | hc42 order %s | exits order %s | gap %s"%(k,">".join(sorted(g_,key=g_.get)),">".join(sorted(h,key=h.get)),">".join(sorted(e,key=e.get)),{p:round(x,2) for p,x in g_.items()}))
print("B sliders: hc42 yrs1-20, exits yr20, farmer share, gini yr50")
for k,a in B.items(): print("  %-26s hc3 %.2f hc42 %.2f gap %.2f exits20 %.0f fshare %.1f gini50 %.3f top10_50 %.1f"%(k,np.mean(a["hc3"][:20]),np.mean(a["hc42"][:20]),np.mean(a["gap42"][:20]),a["exits"][19],np.mean(a["farmer_share"][:20]),a["gini_cons"][49],a["top10"][49]))
