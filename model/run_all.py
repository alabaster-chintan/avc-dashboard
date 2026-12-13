import json, sys, time, numpy as np
from multiprocessing import Pool
import model_v6 as M
SEEDS=list(range(1,31))
SQ=dict(pk_on=True,fert_on=True,pmfby_on=True)
POL={"none":{}, "pk":dict(pk_on=True), "fert":dict(fert_on=True), "pmfby":dict(pmfby_on=True), "dbt":dict(dbt_on=True), "sq":SQ, "all":dict(SQ,dbt_on=True)}
CLIM={"none":dict(climate_on=False), "base":{}, "freq":dict(freq_mult=2.0), "sev":dict(sev_mult=1.5), "ext":dict(freq_mult=2.0,sev_mult=1.5)}
SER=["hc3","hc42","gap42","gini_inc","gini_cons","top10","bot50","w_top10","w_bot50","farmer_share","price","exits","indebted_farm","inst_share","debt_farm","shock_regions","f_farm","f_trader","f_proc","f_cons","f_int_inf","f_int_inst","c_pk","c_fert","c_pmfby","c_dbt","pmfby_paid_share","pmfby_mean_claim","hc42_farm","hc42_nonfarm","hc3_farm","crop_inc_mean","farm_inc_mean"]
CL=["inc","cons","sav","debt","count","hc42c"]
def one(a):
    key,seed,years,kw=a
    o=M.run(seed,years=years,**kw)
    return key,seed,{k:o[k] for k in SER},{k:o[k] for k in CL},o["writeoff"]
def agg(res,years):
    S=np.array([[r[2][k] for k in SER] for r in res])   # seeds x series x years
    C=np.array([[r[3][k] for k in CL] for r in res])    # seeds x 6 x 8 x years
    n=S.shape[0]; m=S.mean(0); ci=1.96*S.std(0,ddof=1)/np.sqrt(n)
    d={k:[round(float(x),3) for x in m[i]] for i,k in enumerate(SER)}
    d["ci"]={k:[round(float(x),3) for x in ci[SER.index(k)]] for k in ["hc3","hc42","gap42","gini_cons","exits","farmer_share"]}
    cm=C.mean(0); d["cls"]={k:[[round(float(x),1) for x in cm[i][c]] for c in range(8)] for i,k in enumerate(CL)}
    d["seed"]={k:S[:,SER.index(k),:].tolist() for k in ["hc3","hc42","gap42","exits","c_pk","c_fert","c_pmfby","c_dbt","gini_cons"]}
    return d
def batch(jobs,years,pool):
    tasks=[(k,s,years,kw) for k,kw in jobs.items() for s in SEEDS]
    out={}
    for r in pool.imap_unordered(one,tasks,chunksize=4): out.setdefault(r[0],[]).append(r)
    return {k:agg(sorted(v,key=lambda r:r[1]),years) for k,v in out.items()}
if __name__=="__main__":
    t0=time.time(); pool=Pool(4)
    A={f"{p}|{c}":dict(POL[p],**CLIM[c]) for p in POL for c in CLIM}
    RA=batch(A,50,pool); print("A",time.time()-t0,flush=True)
    B={}
    for nm,vals in {"info_share":[0,.3,.6,1.0],"buyers_mean":[1,2,3,5,8],"theta":[0,.25,.5,.75,1.0],"exit_debt_multiple":[2,3,4,5,6],"retail_markup":[.3,.6,1.0,1.5],"growth":[.01,.02,.03,.04,.05]}.items():
        for v in vals: B[f"{nm}|{v}"]=dict(SQ,**{nm:v})
    RB=batch(B,50,pool); print("B",time.time()-t0,flush=True)
    Cj={}
    for nm,on,vals in [("pk_amount","pk_on",[0,3,6,9,12,18,24,36]),("fert_rate","fert_on",[0,5.45,10.9,16.35,21.8,32.7]),("pmfby_enrol","pmfby_on",[0,.27,.5,.75,1.0]),("dbt_amount","dbt_on",[0,3,6,9,12,18,24,36])]:
        for v in vals: Cj[f"{nm}|{v}"]={on:True,nm:v}
    RC=batch(Cj,50,pool); print("C",time.time()-t0,flush=True)
    Ej={}
    for p in ["none","pk","fert","pmfby","dbt","sq","all"]:
        for L in [0.15,0.30,0.50]: Ej[f"{p}|{L}"]=dict(POL[p],event_year=9,event_loss=L)
    RE=batch(Ej,25,pool); print("E",time.time()-t0,flush=True)
    json.dump(dict(A=RA,B=RB,C=RC,E=RE),open("out/results_main.json","w"))
    print("done",time.time()-t0)
