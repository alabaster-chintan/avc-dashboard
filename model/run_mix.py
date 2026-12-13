import json, time, itertools, numpy as np
from multiprocessing import Pool
import model_v6 as M
SEEDS=list(range(1,21)); YRS=20
# budget = fiscal cost of the status quo package in year 1 (pilot)
pil=M.run(1,years=1,pk_on=True,fert_on=True,pmfby_on=True,dbt_on=True)
B=pil["c_pk"][0]+pil["c_fert"][0]+pil["c_pmfby"][0]
n_el=pil["c_pk"][0]/6.0; land=pil["c_fert"][0]/10.9; n_dbt=pil["c_dbt"][0]/6.0
print("budget per hh",B/1e4,"elig",n_el,"land",land,"dbt recipients",n_dbt)
def kw_mix(wpk,wf,wd,ins,over):
    pm=dict(pmfby_on=True,pmfby_enrol=1.0,pmfby_farmer_rate=0.0) if ins else {}
    cost_ins=0.0
    if ins:
        cost_ins=M.run(1,years=1,**dict(over,**pm))["c_pmfby"][0]
    rest=B-cost_ins
    d=dict(over,**pm)
    if wpk>0: d.update(pk_on=True,pk_amount=wpk*rest/n_el)
    if wf>0: d.update(fert_on=True,fert_rate=wf*rest/land)
    if wd>0: d.update(dbt_on=True,dbt_amount=wd*rest/n_dbt)
    return d
def one(a):
    key,seed,kw=a; o=M.run(seed,years=YRS,**kw)
    cost=np.mean(np.array(o["c_pk"])+np.array(o["c_fert"])+np.array(o["c_pmfby"])+np.array(o["c_dbt"]))
    return key,seed,[np.mean(o["hc3"]),np.mean(o["hc42"]),np.mean(o["gap42"]),o["exits"][-1],cost/1e4,np.mean(o["hc42_farm"]),np.mean(o["hc42_nonfarm"])]
def runset(jobs,pool):
    tasks=[(k,s,kw) for k,kw in jobs.items() for s in SEEDS]; out={}
    for k,s,v in pool.imap_unordered(one,tasks,chunksize=4): out.setdefault(k,{})[s]=v
    return {k:np.array([v[s] for s in SEEDS]) for k,v in out.items()}
def summ(R,base):
    d={}
    for k,v in R.items():
        diff=v-R[base]; n=len(SEEDS)
        d[k]=dict(mean=[round(float(x),3) for x in v.mean(0)], d=[round(float(x),3) for x in diff.mean(0)], ci=[round(float(1.96*x/np.sqrt(n)),3) for x in diff.std(0,ddof=1)])
    return d
if __name__=="__main__":
    t0=time.time(); pool=Pool(2)
    CL={"base":{}, "freq":dict(freq_mult=2.0), "ext":dict(freq_mult=2.0,sev_mult=1.5)}
    W=[(a/4,b/4,(4-a-b)/4) for a in range(5) for b in range(5-a)]
    out={"budget_per_hh":B/1e4,"mix":{}}
    for c,ckw in CL.items():
        jobs={"none":dict(ckw)}
        for (a,b,d_),ins in itertools.product(W,[0,1]): jobs[f"{a}|{b}|{d_}|{ins}"]=kw_mix(a,b,d_,ins,ckw)
        out["mix"][c]=summ(runset(jobs,pool),"none"); print(c,time.time()-t0,flush=True)
    # sensitivity of the equal-budget ranking to modelling choices
    MC={"kappa":(1.3,1.8),"hh_size":(4.0,5.0),"theta":(0.0,1.0),"demand_elast":(0.3,0.8),"irrigated_share":(0.3,0.7),"crop_intensity":(1.2,1.6),
        "exit_debt_multiple":(2.0,6.0),"exit_prob":(0.1,0.4),"exit_years":(1,5),"buyers_mean":(1.5,5.0),"info_share":(0.0,1.0),"smooth_borrow":(0.2,0.8),
        "credit_limit":(0.5,2.0),"growth":(0.01,0.05),"wage_loss_share":(0.1,0.5),"land_value":(500.0,2000.0),"floor_ratio":(0.4,0.8),
        "dbt_exclusion":(0.0,0.4),"retail_markup":(0.3,1.0),"yield_growth":(0.0,0.02),"p_region_in_drought":(0.4,0.8),"nonfarm_sigma":(0.4,0.65)}
    SEEDS[:]=list(range(1,11)); out["sens"]={}
    for nm,(lo,hi) in MC.items():
        for tag,v in (("lo",lo),("hi",hi)):
            ov={nm:v}
            if nm=="dbt_exclusion": ov["dbt_inclusion"]=v/2
            jobs={"none":dict(ov),"pk":kw_mix(1,0,0,0,ov),"fert":kw_mix(0,1,0,0,ov),"dbt":kw_mix(0,0,1,0,ov),"pmfby":dict(ov,pmfby_on=True,pmfby_enrol=1.0,pmfby_farmer_rate=0.0),"sq":dict(ov,pk_on=True,fert_on=True,pmfby_on=True)}
            out["sens"][f"{nm}|{tag}|{v}"]=summ(runset(jobs,pool),"none")
        print(nm,time.time()-t0,flush=True)
    json.dump(out,open("out/results_mix.json","w")); print("done",time.time()-t0)
