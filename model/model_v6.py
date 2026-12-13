"""
Agricultural value chain ABM, India. Version 6 (rebuild after the Phase 1 audit).

Units: Rs thousand per household per year, real FY2025-26 rupees (deflator: CPI-Combined
annual averages, RBI Handbook Table "CPI annual variation": 2019-20 4.8%, 2020-21 6.2%,
2021-22 5.5%, 2022-23 6.7%, 2023-24 5.4%, 2024-25 4.6%, 2025-26 2.1%).
Every parameter carries its assumption-register ID. Status tags:
  [V1] verified at publisher   [V2] verified via secondary report of the primary source
  [MC] modelling choice, in the sensitivity analysis   [CAL] calibrated to a cited target
"""
import numpy as np

# ---- deflators (H02) -------------------------------------------------------------------
DEF_1819 = 1.048*1.062*1.055*1.067*1.054*1.046*1.021   # FY2018-19 -> FY2025-26  [V1] RBI
DEF_2122 = 1.067*1.054*1.046*1.021                      # FY2021-22 -> FY2025-26  [V1] RBI
DEF_2324 = 1.046*1.021                                  # FY2023-24 -> FY2025-26  [V1] RBI

P = dict(
    # ---- population ---------------------------------------------------------------------
    N=10000,                 # A01 [MC] agent count
    share_farm=0.54,         # A02 [V2] NSS Rep. 587: 93.09m agricultural of 172.44m rural households
    share_trader=0.015,      # A02 [MC] market intermediaries as share of households
    share_proc=0.003,        # A02 [MC] agro-processing / retail enterprises
    farm_shares=(0.8608, 0.1335, 0.0057),  # A03 [V2] Agriculture Census 2015-16: <2 ha, 2-10 ha, >=10 ha
    land_mean=(0.59, 3.56, 17.2),          # A05-A07 [V2, derived] area share / holding share x 1.08 ha
    regions=20,              # E02 [MC] number of agro-climatic regions
    iu_per_region=10,        # G08 [MC] insurance units per region (PMFBY is area-yield based)
    irrigated_share=0.5,     # E04 [MC] share of farms irrigated. Not verified. Sensitivity run.
    hh_size=4.5,             # H08 [MC] persons per household. Not verified. Sensitivity run.
    # ---- crop economics -----------------------------------------------------------------
    yield0=4.35,             # B01/B03 [V1+MC] rice 2.9 t/ha (RBI Handbook, DES) / 0.667 milling ratio (MC) = paddy t/ha
    crop_intensity=1.4,      # B06 [MC] crops per year on operated area. Not verified.
    yield_growth=0.01,       # B05 [MC] real yield trend. DES series shows about 2% a year over 2014-25.
    yield_sd=0.15,           # B04 [MC] idiosyncratic farm yield noise (log sd)
    P0=24.41,                # B07 [V2] paddy (common) MSP KMS 2026-27, Rs 2,441/quintal (CCEA 13 May 2026)
    cost_share=0.40,         # B16 [CAL] paid-out cost as share of reference output value; set so mean crop
                             #          income is near SAS 2018-19 (Rs 3,798/month, deflated)
    demand_elast=0.5,        # C10 [MC] price elasticity of aggregate food demand (absolute value)
    income_elast_food=0.4,   # C10 [MC] income elasticity of food demand
    # ---- incomes outside crops (B20, C01) -------------------------------------------------
    farm_hh_income=13.661*12*DEF_2122,   # B21 [V2] NAFIS 2021-22 agricultural households Rs 13,661/month
    nonfarm_hh_income=11.438*12*DEF_2122,# C01 [V2] NAFIS 2021-22 non-agricultural households Rs 11,438/month
    wage_share=0.398,        # B20 [V2] SAS 2018-19: wages Rs 4,063 of Rs 10,218
    other_share=0.231,       # B20 [V2] SAS 2018-19: animals 1,582 + non-farm business 641 + leasing 134
    wage_by_class=(1.08, 0.60, 0.30),    # B20 [MC] wage income relative to mean, by land class
    nonfarm_sigma=0.50,      # C02 [CAL] log sd of non-farm household income; with wage_sigma targets the HCES rural
                             #          consumption Gini (0.237 in 2023-24, 0.266 in 2022-23) [V1]
    wage_sigma=0.45,         # C02 [CAL] log sd of farm households' wage income
    kappa=1.55,              # B21 [CAL] scales non-crop survey incomes so mean household consumption matches HCES 2023-24
                             #          rural MPCE Rs 4,122 x 12 x household size, deflated [V1]. Income surveys report
                             #          less than the consumption survey. Sensitivity run.
    save_rate=0.11,          # C08 [V2] NAFIS 2021-22: expenditure 11,262 / income 12,698
    food_share=0.47,         # C09 [V1] HCES 2023-24 rural food share 47.04%
    # ---- growth and the trickle-down hypothesis (C03, C05) --------------------------------
    growth=0.03,             # C05 [MC] real growth of non-farm income at the top of the distribution
    theta=0.5,               # C03 [MC] pass-through of that growth to the lowest incomes (0 = none, 1 = equal)
    # ---- value chain (B11-B15, H09, H15) --------------------------------------------------
    buyers_mean=3.0,         # B15 [MC] mean number of buyers a farmer can sell to
    margin_min=0.08,         # B11 [MC] trader margin with many buyers (share of wholesale price)
    margin_max=0.38,         # B11 [MC] trader margin with one buyer (v5 upper bound kept)
    info_share=0.30,         # B13 [MC] share of farmers who know the wholesale price
    passthrough_uninformed=0.3,  # B13 [MC] pass-through of wholesale price changes to uninformed farmers
                                 #          (Mitra et al. 2018: negligible pass-through; information raises it)
    retail_markup=0.60,      # H09 [CAL] retail over wholesale; gives a farmer share of the consumer rupee near 0.5.
                             #          RBI WPS 08/2024: 33-37% for tomato, onion, potato; about 70% for milk.
    trader_cost_share=0.5,   # H15 [MC] share of trader gross margin spent on costs outside the model
    proc_profit_share=0.15,  # H15 [MC] share of processing/retail margin kept as profit
    # ---- credit (D01-D09) ------------------------------------------------------------------
    debt_incidence_farm=0.502,           # D01 [V2] SAS 2019
    debt_mean_farm=74.121*DEF_1819,      # D03 [V2] SAS 2019, Rs 74,121 per agricultural household (taken as mean over all)
    debt_incidence_nonfarm=0.282,        # D02 [V2] AIDIS 2019 rural non-cultivator households
    debt_mean_nonfarm=40.432*DEF_1819,   # D03 [V2] AIDIS 2019 rural non-cultivator AOD
    inst_share=(0.62, 0.80, 0.90, 0.60), # D04 [CAL] institutional share of debt by class (small, medium, large, non-farm);
                                         #          target 69.6% for agricultural households (SAS 2019)
    r_inst=0.085,            # D05 [V2+MC] 10-15% nominal band midpoint less 4% inflation
    r_inf=0.185,             # D05 [V2+MC] 20-25% nominal band midpoint less 4% inflation
    repay_rate=0.25,         # D07 [CAL] share of income above the consumption floor used for debt service
    new_loan_prob=(0.10, 0.05),  # D07 [CAL] annual probability of a new loan for a lumpy expense (farm, non-farm);
                                 #          set with repay_rate so indebtedness stays near the survey incidence
    new_loan_size=0.4,       # D07 [MC] new loan as a share of the mean outstanding debt of indebted households
    smooth_borrow=0.5,       # D07 [MC] share of an income shortfall that is borrowed
    debt_ceiling=5.0,        # D08 [MC] maximum debt as a multiple of usual income; any excess is written off
    credit_limit=1.0,        # D07 [MC] no new lending once debt exceeds this multiple of usual income
    floor_ratio=0.6,         # C09 [MC] consumption floor as a share of the $3.00 poverty line
    # ---- distress exit (F01-F07) ------------------------------------------------------------
    exit_debt_multiple=4.0,  # F01 [MC] kept from v5. No source found.
    exit_years=3,            # F02 [MC] kept from v5. No source found.
    exit_prob=0.22,          # F03 [MC] kept from v5. No source found.
    land_value=1000.0,       # F06 [MC] sale value of land, Rs thousand per ha. Not verified.
    # ---- climate (E01-E08) --------------------------------------------------------------------
    p_drought=0.18,          # E01 [V1] 22 all-India monsoon droughts since 1901 (Mujumdar et al. 2020)
    p_region_in_drought=0.6, # E02 [MC] share of regions hit in a drought year
    p_local=0.07,            # E02 [MC] annual probability of a local event (flood, cyclone, hail) per region
    sev_probs=(0.6, 0.3, 0.1),       # E03 [MC] moderate / severe / extreme
    sev_loss=(0.15, 0.30, 0.50),     # E03 [MC] yield loss by severity class
    irrigation_buffer=0.5,   # E04 [MC] loss multiplier for irrigated farms in a drought
    iu_sd=0.12,              # E03 [CAL] local weather variation across insurance units; set so about 28.5% of
                             #          insured farmers are paid a claim (PIB: 26.33 of 92.46 crore applications)
    wage_loss_share=0.3,     # E06 [MC] fall in rural wage and livestock income per unit of regional crop loss
    freq_mult=1.0, sev_mult=1.0, climate_on=True,   # scenario switches
    # ---- policies (G01-G12) ---------------------------------------------------------------------
    pk_on=False, pk_amount=6.0,          # G01 [V1] PM-KISAN Rs 6,000 a year, held constant in real terms (MC)
    pk_coverage=(0.65, 0.62, 0.30),      # G02 [V1+MC] 9.44 crore beneficiaries / 14.6 crore holdings = 0.64
    fert_on=False, fert_rate=10.9,       # G03 [V2, derived] Rs 1.71 lakh crore (BE 2026-27) / 157.14 m ha operated
    fert_full=10.9,                      # G03 unsubsidised cost per ha is cost + fert_full
    pmfby_on=False, pmfby_enrol=0.27,    # G07 [V1] 4.19 crore farmers enrolled 2024-25 / 14.6 crore holdings
    pmfby_farmer_rate=0.02,              # G06 [V1] farmer pays at most 2% of sum insured (kharif food crops)
    pmfby_indemnity=0.90,                # G06 [V1+MC] indemnity levels are 70/80/90%; 90% used
    pmfby_loading=0.15,                  # G06 [MC] insurer loading on the actuarial premium
    dbt_on=False, dbt_amount=6.0,        # G09 [MC] hypothetical transfer to households below the $4.20 line last year
    dbt_exclusion=0.2, dbt_inclusion=0.1,  # G09 [MC] targeting errors: poor households missed; non-poor included
    event_year=-1, event_loss=0.0,       # E03 scenario: one nationwide event of a given yield loss in a given year
)
# poverty lines, Rs thousand per person per year (H08)
LINE3 = 60*365/1000*DEF_2122     # [V2] World Bank $3.00 (2021 PPP), about Rs 60 a day in 2021 (media report of WB brief)
LINE42 = LINE3*4.20/3.00         # [V2] World Bank $4.20 (2021 PPP)

CLASSES = ["Marginal & Small Farmers (<2 ha)", "Semi-medium & Medium Farmers (2-10 ha)", "Large Farmers (>10 ha)",
           "Market Intermediaries", "Agro-Processing Industry", "Subsistence HH", "Middle-Income HH", "High-Income HH"]


def gini(x):
    x = np.sort(np.clip(x, 0, None)); n = len(x); s = x.sum()
    return 0.0 if s <= 0 else float((2*np.arange(1, n+1)-n-1).dot(x)/(n*s))


def premium_rate(p, T):
    """Actuarial PMFBY payout rate (share of sum insured), by Monte Carlo on the climate process."""
    rng = np.random.default_rng(12345); n = 40000
    drought = rng.random(n) < min(1, p['p_drought']*p['freq_mult'])
    hit = np.where(drought, rng.random(n) < p['p_region_in_drought'], rng.random(n) < min(1, p['p_local']*p['freq_mult']))
    sev = np.array(p['sev_loss'])[rng.choice(3, n, p=p['sev_probs'])]*p['sev_mult']
    loss = np.where(hit, np.clip(sev, 0, .95), 0.0) if p['climate_on'] else np.zeros(n)
    buf = np.where(drought, 1-(1-p['irrigation_buffer'])*p['irrigated_share'], 1.0)
    idx = (1-loss*buf)*np.exp(rng.normal(0, p['iu_sd'], n)-0.5*p['iu_sd']**2)
    return float(np.mean(np.clip((T-idx)/T, 0, None)))


def run(seed=1, years=50, sample=0, **over):
    p = dict(P); p.update(over)
    r_init = np.random.default_rng([seed, 1]); r_clim = np.random.default_rng([seed, 2])
    r_yld = np.random.default_rng([seed, 3]);  r_beh = np.random.default_rng([seed, 4])   # H10 separate streams
    N = p['N']; nF = int(N*p['share_farm']); nT = int(N*p['share_trader']); nP = int(N*p['share_proc'])
    cls = np.full(N, 5); fs = p['farm_shares']
    n0 = int(round(nF*fs[0])); n2 = max(1, int(round(nF*fs[2]))); n1 = nF-n0-n2
    cls[:n0] = 0; cls[n0:n0+n1] = 1; cls[n0+n1:nF] = 2; cls[nF:nF+nT] = 3; cls[nF+nT:nF+nT+nP] = 4
    land = np.zeros(N)
    land[cls == 0] = 2*r_init.beta(1.2, 1.2*(1/0.295-1), n0)                 # A09 mean 0.59 ha on (0, 2)
    land[cls == 1] = 2+8*r_init.beta(1.0, 1.0*(1/0.195-1), n1)               # mean 3.56 ha on [2, 10)
    land[cls == 2] = 10+r_init.exponential(p['land_mean'][2]-10, n2)         # mean 17.2 ha, >= 10
    land = np.maximum(land, 0.02*(cls < 3))
    R = p['regions']; region = r_init.integers(0, R, N); iu = region*p['iu_per_region']+r_init.integers(0, p['iu_per_region'], N)
    nIU = R*p['iu_per_region']
    irr = r_init.random(N) < p['irrigated_share']
    nbuy = 1+r_init.poisson(max(p['buyers_mean']-1, 0), N)
    margin = p['margin_min']+(p['margin_max']-p['margin_min'])/nbuy
    informed = r_init.random(N) < p['info_share']
    psi = np.where(informed, 1.0, p['passthrough_uninformed'])
    u_cov = r_init.random(N); u_enrol = r_init.random(N); u_dbt = r_init.random(N)
    # exogenous incomes at t=0 (before kappa and growth)
    wmult = np.array(list(p['wage_by_class'])+[0, 0, 0])[cls]
    ws = p['wage_sigma']; wage = p['farm_hh_income']*p['wage_share']*wmult*r_init.lognormal(-0.5*ws*ws, ws, N)
    other = p['farm_hh_income']*p['other_share']*(cls < 3)*r_init.lognormal(-0.08, 0.4, N)
    s = p['nonfarm_sigma']; nf = p['nonfarm_hh_income']*(cls == 5)*r_init.lognormal(-0.5*s*s, s, N)
    w_tr = r_init.lognormal(0, 0.6, N)*(cls == 3); w_pr = r_init.lognormal(0, 0.8, N)*(cls == 4)
    exo0 = (wage+other+nf)*p['kappa']
    rank = np.argsort(np.argsort(exo0+1e6*(cls >= 3)*(cls <= 4)))/(N-1)       # C03: growth rises with income rank
    g_i = p['growth']*(p['theta']+(1-p['theta'])*rank)
    # debt
    is_farm0 = cls < 3
    indebted = r_init.random(N) < np.where(is_farm0, p['debt_incidence_farm'], np.where(cls == 5, p['debt_incidence_nonfarm'], 0))
    dmean = np.where(is_farm0, p['debt_mean_farm']/p['debt_incidence_farm'], p['debt_mean_nonfarm']/p['debt_incidence_nonfarm'])
    debt = indebted*dmean*r_init.lognormal(-0.405, 0.9, N)
    a_inst = np.array(list(p['inst_share'][:3])+[1, 1, p['inst_share'][3]])[cls]
    d_inst = debt*a_inst; d_inf = debt*(1-a_inst)
    hhz3 = LINE3*p['hh_size']; hhz42 = LINE42*p['hh_size']; floor = p['floor_ratio']*hhz3
    Pr0 = p['P0']*(1+p['retail_markup'])
    c0 = p['cost_share']*p['yield0']*p['crop_intensity']*p['P0']             # paid-out cost per ha with current fertiliser subsidy
    ybar = exo0+land*(p['yield0']*p['crop_intensity']*p['P0']*0.8-c0)
    ybar[cls == 3] = 400; ybar[cls == 4] = 1500
    sav = 0.15*ybar*r_init.lognormal(0, 0.8, N)                               # C12 [MC]
    fsh = np.clip(p['food_share']-0.10*np.log(np.maximum(ybar, 1)/np.mean(ybar)), 0.15, 0.65)
    q0 = fsh*ybar*(1-p['save_rate'])/Pr0                                      # tonnes of food equivalent demanded
    T = p['pmfby_indemnity']; prem = premium_rate(p, T)*(1+p['pmfby_loading'])
    elig = u_cov < np.array(list(p['pk_coverage'])+[0, 0, 0])[cls]
    enrolled = (u_enrol < p['pmfby_enrol']) & is_farm0
    poor_last = (ybar*(1-p['save_rate']) < hhz42); distress = np.zeros(N, int); exited = np.zeros(N, bool); inf_paid_last = np.zeros(N)
    writeoff_tot = 0.0
    sidx = r_init.choice(N, sample, replace=False) if sample else None
    out = {k: [] for k in ["hc3", "hc42", "gap42", "gini_inc", "gini_cons", "top10", "bot50", "w_top10", "w_bot50",
                            "farmer_share", "price", "exits", "indebted_farm", "inst_share", "debt_farm", "shock_regions",
                            "f_farm", "f_trader", "f_proc", "f_cons", "f_int_inf", "f_int_inst", "c_pk", "c_fert",
                            "c_pmfby", "c_dbt", "pmfby_paid_share", "pmfby_mean_claim", "hc42_farm", "hc42_nonfarm",
                            "hc3_farm", "crop_inc_mean", "farm_inc_mean"]}
    for k in ["inc", "cons", "sav", "debt", "count", "hc42c"]: out[k] = [[] for _ in range(8)]
    grid = []
    for t in range(years):
        farm = (cls < 3)
        # ---- climate (same draws for every policy scenario) -----------------------------------
        u_nat = r_clim.random(); u_reg = r_clim.random(R); sev_c = r_clim.choice(3, R, p=p['sev_probs']); iu_z = r_clim.normal(0, 1, nIU)
        drought = u_nat < min(1, p['p_drought']*p['freq_mult'])
        hit = (u_reg < p['p_region_in_drought']) if drought else (u_reg < min(1, p['p_local']*p['freq_mult']))
        Lr = np.where(hit, np.clip(np.array(p['sev_loss'])[sev_c]*p['sev_mult'], 0, 0.95), 0.0)
        if not p['climate_on']: Lr = np.zeros(R); drought = False
        if t == p['event_year']: Lr = np.full(R, p['event_loss']); drought = True
        loss = Lr[region]*np.where(drought & irr, p['irrigation_buffer'], 1.0)
        iu_f = np.exp(p['iu_sd']*iu_z-0.5*p['iu_sd']**2) if p['climate_on'] else np.ones(nIU)
        idio = np.exp(r_yld.normal(0, p['yield_sd'], N)-0.5*p['yield_sd']**2)
        yfac = (1-loss)*iu_f[iu]*idio
        tr = (1+p['yield_growth'])**t
        Q = land*p['yield0']*p['crop_intensity']*tr*yfac*farm
        Qtrend = (land*farm).sum()*p['yield0']*p['crop_intensity']*tr
        G = (1+g_i)**t
        q = q0*G**p['income_elast_food']
        D_idx = q.sum()/q0.sum()/tr; S_idx = Q.sum()/max(Qtrend, 1e-9)
        Pw = p['P0']*np.clip((D_idx/max(S_idx, 1e-6))**(1/p['demand_elast']), 0.6, 2.5); Pr = Pw*(1+p['retail_markup'])
        # ---- value chain: every rupee has a payer and a recipient -------------------------------
        pf = (1-margin)*(p['P0']+psi*(Pw-p['P0']))
        rev = pf*Q
        fert = p['fert_rate'] if p['fert_on'] else 0.0
        cost = land*farm*(c0+p['fert_full']-fert)
        crop = rev-cost                                                   # B19: losses allowed
        tr_gross = (Pw-pf)*Q
        tr_pool = np.bincount(region, tr_gross, R)*(1-p['trader_cost_share'])
        pr_pool = p['proc_profit_share']*(Pr-Pw)*Q.sum()
        shockw = 1-p['wage_loss_share']*Lr[region]
        inc = (wage+other*farm+nf)*p['kappa']*G*shockw + crop*farm
        # interest due
        int_inst = p['r_inst']*d_inst; int_inf = p['r_inf']*d_inf
        # traders: margins in own region + informal interest (interlinked credit, D09); processors: profit pool
        wreg = np.bincount(region, w_tr, R); inf_pool = np.bincount(region, inf_paid_last, R)   # interest actually paid last year
        tshare = np.where(wreg[region] > 0, w_tr/np.maximum(wreg[region], 1e-9), 0)
        orphan = (tr_pool+inf_pool)[wreg == 0].sum()
        inc = inc + tshare*(tr_pool+inf_pool)[region] + (w_tr/max(w_tr.sum(), 1e-9))*orphan
        inc = inc + (w_pr/max(w_pr.sum(), 1e-9))*pr_pool
        # ---- policies ---------------------------------------------------------------------------
        t_pk = p['pk_amount']*(elig & farm) if p['pk_on'] else np.zeros(N)
        t_ins = np.zeros(N); c_pmfby = 0.0; paid_share = 0.0; mean_claim = 0.0
        if p['pmfby_on']:
            en = enrolled & farm; SI = c0*land*en
            iu_idx = np.bincount(iu, yfac*farm, nIU)/np.maximum(np.bincount(iu, farm*1.0, nIU), 1)   # area-yield index
            pay = SI*np.clip((T-iu_idx[iu])/T, 0, None)
            fprem = np.minimum(p['pmfby_farmer_rate'], prem)*SI
            t_ins = pay-fprem; c_pmfby = float((prem*SI-fprem).sum())
            if en.sum(): paid_share = float((pay[en] > 0).mean()); mean_claim = float(pay[pay > 0].mean()) if (pay > 0).any() else 0.0
        dbt_el = (poor_last & (u_dbt > p['dbt_exclusion'])) | (~poor_last & (u_dbt < p['dbt_inclusion']))
        t_dbt = p['dbt_amount']*dbt_el if p['dbt_on'] else np.zeros(N)
        foodloss = q*(Pr-Pr0)
        d = inc+t_pk+t_ins+t_dbt-foodloss
        # ---- credit ------------------------------------------------------------------------------
        due = int_inst+int_inf
        avail = np.maximum(d-floor, 0)*p['repay_rate']
        paid_int = np.minimum(avail, due)
        frac = np.where(due > 0, paid_int/np.maximum(due, 1e-9), 1.0)
        inf_paid_last = int_inf*frac
        d_inst += int_inst*(1-frac); d_inf += int_inf*(1-frac)             # unpaid interest is capitalised
        princ = np.minimum(avail-paid_int, d_inst+d_inf)
        p_inf = np.minimum(princ, d_inf); d_inf -= p_inf; d_inst -= (princ-p_inf)
        short = np.maximum(0.9*ybar-d, 0)*p['smooth_borrow']
        room = np.maximum(p['credit_limit']*np.maximum(ybar, 1)-(d_inst+d_inf), 0)
        borrow = np.minimum(short, room)
        d_inst += borrow*a_inst; d_inf += borrow*(1-a_inst)
        # new loans for lumpy expenses (health, ceremonies, assets). The expense is outside the consumption measure.
        u_new = r_beh.random(N); z_new = r_beh.lognormal(-0.32, 0.8, N)
        pn = np.where(farm, p['new_loan_prob'][0], np.where(cls == 5, p['new_loan_prob'][1], 0))
        newl = (u_new < pn)*p['new_loan_size']*dmean*z_new
        newl = np.minimum(newl, np.maximum(p['credit_limit']*np.maximum(ybar, 1)-(d_inst+d_inf), 0))   # D07 rationing
        d_inst += newl*a_inst; d_inf += newl*(1-a_inst)
        over = np.maximum(d_inst+d_inf-p['debt_ceiling']*np.maximum(ybar, 1), 0)         # D08 default: excess written off
        kk = np.where(over > 0, 1-over/np.maximum(d_inst+d_inf, 1e-9), 1.0); d_inst *= kk; d_inf *= kk; writeoff_tot += over.sum()
        res = d-paid_int-princ+borrow
        saving = p['save_rate']*np.maximum(res-floor, 0)
        draw = np.minimum(sav, np.maximum(floor-res, 0))
        cons = res-saving+draw; sav += saving-draw
        debt_t = d_inst+d_inf
        ybar = 0.7*ybar+0.3*d
        # ---- distress exit (F01-F03 are modelling choices) ----------------------------------------
        u_ex = r_beh.random(N); u_pick = r_beh.random(N)
        distress = np.where(farm & (debt_t > p['exit_debt_multiple']*np.maximum(d, 1)), distress+1, 0)
        ex = farm & (distress >= p['exit_years']) & (u_ex < p['exit_prob'])
        for i in np.where(ex)[0]:
            cand = np.where((cls < 3) & (region == region[i]) & ~ex)[0]
            if len(cand):
                j = cand[min(int(u_pick[i]*len(cand)), len(cand)-1)]; land[j] += land[i]      # F06 land is conserved
                cls[j] = 0 if land[j] < 2 else (1 if land[j] < 10 else 2)
            val = land[i]*p['land_value']; clear = min(val, debt_t[i])
            k = clear/max(debt_t[i], 1e-9); d_inst[i] *= (1-k); d_inf[i] *= (1-k); sav[i] += val-clear
            nf[i] = wage[i]+0.5*other[i]; wage[i] = 0; other[i] = 0; land[i] = 0; cls[i] = 5; exited[i] = True; distress[i] = 0
        # ---- measurement ---------------------------------------------------------------------------
        poor3 = cons < hhz3; poor42 = cons < hhz42; poor_last = poor42.copy()
        tier = np.where(cls < 5, cls, np.where(cons < hhz42, 5, np.where(cons < 4*hhz42, 6, 7)))
        o = np.sort(d); tot = max(o.sum(), 1e-9)
        wealth = land*p['land_value']+sav-(d_inst+d_inf); wo = np.sort(wealth); wt = max(wo.sum(), 1e-9)
        fm = cls < 3
        if t == 0: mc0 = float(cons.mean())
        out["hc3"].append(poor3.mean()*100); out["hc42"].append(poor42.mean()*100)
        out["gap42"].append(float(np.mean(np.clip((hhz42-cons)/hhz42, 0, None)))*100)
        out["gini_inc"].append(gini(d)); out["gini_cons"].append(gini(cons))
        out["top10"].append(o[int(.9*N):].sum()/tot*100); out["bot50"].append(o[:N//2].sum()/tot*100)
        out["w_top10"].append(wo[int(.9*N):].sum()/wt*100); out["w_bot50"].append(wo[:N//2].sum()/wt*100)
        out["farmer_share"].append(rev.sum()/max(Pr*Q.sum(), 1e-9)*100); out["price"].append(float(Pw))
        out["exits"].append(int(exited.sum())); out["shock_regions"].append(int((Lr > 0).sum()))
        out["indebted_farm"].append(float((debt_t[fm] > 1).mean()*100) if fm.any() else 0)
        out["inst_share"].append(float(d_inst[fm].sum()/max((d_inst+d_inf)[fm].sum(), 1e-9)*100))
        out["debt_farm"].append(float((d_inst+d_inf)[fm].mean()) if fm.any() else 0)
        out["f_farm"].append(float(rev.sum())); out["f_trader"].append(float(tr_gross.sum())); out["f_proc"].append(float((Pr-Pw)*Q.sum()))
        out["f_cons"].append(float(Pr*Q.sum())); out["f_int_inf"].append(float(int_inf.sum())); out["f_int_inst"].append(float(int_inst.sum()))
        out["c_pk"].append(float(t_pk.sum())); out["c_fert"].append(float(fert*(land*farm).sum()))
        out["c_pmfby"].append(c_pmfby); out["c_dbt"].append(float(t_dbt.sum()))
        out["pmfby_paid_share"].append(paid_share*100); out["pmfby_mean_claim"].append(mean_claim)
        out["hc42_farm"].append(float(poor42[fm].mean()*100) if fm.any() else 0); out["hc42_nonfarm"].append(float(poor42[cls == 5].mean()*100))
        out["hc3_farm"].append(float(poor3[fm].mean()*100) if fm.any() else 0)
        out["crop_inc_mean"].append(float(crop[fm].mean()) if fm.any() else 0); out["farm_inc_mean"].append(float(d[fm].mean()) if fm.any() else 0)
        for c in range(8):
            mk = tier == c; n = mk.sum()
            out["inc"][c].append(float(d[mk].mean()) if n else 0); out["cons"][c].append(float(cons[mk].mean()) if n else 0)
            out["sav"][c].append(float(sav[mk].mean()) if n else 0); out["debt"][c].append(float((d_inst+d_inf)[mk].mean()) if n else 0)
            out["count"][c].append(int(n)); out["hc42c"][c].append(float(poor42[mk].mean()*100) if n else 0)
        if sample:
            grid.append([tier[sidx].tolist(), np.round(np.clip(cons[sidx]/hhz42, 0, 9), 2).tolist(), ((d_inst+d_inf)[sidx] > ybar[sidx]).astype(int).tolist(), (loss[sidx] > 0).astype(int).tolist()])
    out["writeoff"] = writeoff_tot; out["mean_cons0"] = mc0; out["N"] = N; out["nfarm0"] = nF; out["land0_mean"] = p['land_mean']
    if sample: out["grid"] = grid
    return out


if __name__ == "__main__":
    import time; t0 = time.time()
    o = run(1, pk_on=True, fert_on=True, pmfby_on=True)
    print("sec", round(time.time()-t0, 2), {k: round(o[k][0], 2) for k in ["hc3", "hc42", "gini_inc", "gini_cons", "farmer_share", "indebted_farm", "inst_share", "debt_farm", "crop_inc_mean", "farm_inc_mean", "pmfby_paid_share", "pmfby_mean_claim"]})
