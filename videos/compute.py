import sys, json, numpy as np
sys.path.insert(0, '/home/claude/avc-dashboard/model'); import model_v6 as M
S = range(1, 31); Y = 50
def agg(kw, keys, years=Y):
    runs = [M.run(s, years=years, **kw) for s in S]
    return {k: np.mean([r[k] for r in runs], axis=0) for k in keys}, runs
K = ['hc42','hc3','hc42_farm','c_pk','c_fert','c_pmfby','c_dbt','indebted_farm','debt_farm','f_int_inf','f_int_inst',
     'f_trader','f_farm','f_proc','f_cons','farmer_share','exits','gini_cons','shock_regions']
out = {}
# Story 1: each scheme alone vs none
base, _ = agg({}, K); out['none'] = {k: base[k].tolist() for k in K}
for name, kw, ck in [('pk', dict(pk_on=True), 'c_pk'), ('fert', dict(fert_on=True), 'c_fert'),
                     ('pmfby', dict(pmfby_on=True), 'c_pmfby'), ('dbt', dict(dbt_on=True), 'c_dbt')]:
    a, _ = agg(kw, K); out[name] = {k: a[k].tolist() for k in K}
    py = ((base['hc42'] - a['hc42'])/100*10000).sum()     # household poverty-years avoided (10,000 households)
    cost = a[ck].sum()                                     # Rs thousand
    out[name]['py_per_10lakh'] = float(py/(cost/1000))
    out[name]['cost_per_hh_yr'] = float(cost/10000/Y)
    out[name]['hc42_y20_drop'] = float(base['hc42'][19]-a['hc42'][19])
# Story 2: single nationwide event in year 10, status-quo package
SQ = dict(pk_on=True, fert_on=True, pmfby_on=True)
sq, _ = agg(SQ, K, 20); out['sq20'] = {k: sq[k].tolist() for k in K}
nopol, _ = agg({}, K, 20); out['nopol20'] = {k: nopol[k].tolist() for k in K}
for L in (0.15, 0.30, 0.50):
    a, _ = agg(dict(SQ, climate_on=False, event_year=9, event_loss=L), K, 20); out[f'ev{int(L*100)}'] = {k: a[k].tolist() for k in K}
    b, _ = agg(dict(climate_on=False, event_year=9, event_loss=L), K, 20); out[f'ev{int(L*100)}_nopol'] = {k: b[k].tolist() for k in K}
c0, _ = agg(dict(SQ, climate_on=False), K, 20); out['noclim20'] = {k: c0[k].tolist() for k in K}
for nm, kw in [('freq2', dict(freq_mult=2.0)), ('ext', dict(freq_mult=2.0, sev_mult=1.5))]:
    a, _ = agg(dict(SQ, **kw), K); out[nm] = {k: a[k].tolist() for k in K}
sq50, _ = agg(SQ, K); out['sq50'] = {k: sq50[k].tolist() for k in K}
# Story 3: debt and middleman levers (status quo package)
for nm, kw in [('info80', dict(info_share=0.8)), ('buyers6', dict(buyers_mean=6.0)),
               ('cheapcredit', dict(inst_share=(0.9, 0.95, 0.95, 0.9))), ('info_buyers', dict(info_share=0.8, buyers_mean=6.0))]:
    a, _ = agg(dict(SQ, **kw), K); out[nm] = {k: a[k].tolist() for k in K}
json.dump(out, open('/home/claude/videos/data/results.json', 'w'))
def p(nm, k, t): return round(out[nm][k][t], 2)
for n in ['pk','fert','pmfby','dbt']: print(n, round(out[n]['py_per_10lakh'],2), round(out[n]['cost_per_hh_yr'],2), round(out[n]['hc42_y20_drop'],2))
for L in (15,30,50): print('ev',L, [p(f'ev{L}','hc42',t) for t in (8,9,10,11,14)], 'nopol', [p(f'ev{L}_nopol','hc42',t) for t in (8,9,10,11,14)], 'debt',[p(f'ev{L}','debt_farm',t) for t in (8,9,10,14,19)],'exits',sum(out[f'ev{L}']['exits']))
print('noclim', [p('noclim20','hc42',t) for t in (8,9,10,14)], 'debt', p('noclim20','debt_farm',19), 'exits', sum(out['noclim20']['exits']))
for n in ['sq50','freq2','ext']: print(n, [p(n,'hc42',t) for t in (0,9,19,49)], 'exits', sum(out[n]['exits']), 'debt', p(n,'debt_farm',49))
for n in ['sq50','info80','buyers6','cheapcredit','info_buyers']: print(n, 'fshare', [p(n,'farmer_share',t) for t in (0,49)], 'hcfarm',[p(n,'hc42_farm',t) for t in (0,19,49)], 'intinf/hh', round(out[n]['f_int_inf'][0]/5400,2), 'trader', round(out[n]['f_trader'][0]/5400,2),'exits',sum(out[n]['exits']))
print('flows y0 sq', {k: round(out['sq50'][k][0]/1e3) for k in ['f_cons','f_proc','f_trader','f_farm','f_int_inf','f_int_inst']})
