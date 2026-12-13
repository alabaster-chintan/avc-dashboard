import csv, model_v6 as M
P=M.P
# (ID, parameter, key, unit, status, source, range, note)
V1="Verified at publisher"; V2="Verified via secondary report"; MC="Modelling choice"; CAL="Calibrated"
ROWS=[
("A01","Agent count","N","households",MC,"n/a","5,000-10,000",""),
("A02","Farm households, share of all households","share_farm","share",V2,"NSS Report 587 (SAS 2019): 93.09 of 172.44 million rural households","0.50-0.58","Population is rural. No urban households."),
("A02b","Market intermediaries, share of households","share_trader","share",MC,"None found","0.005-0.03",""),
("A02c","Agro-processing and retail enterprises, share","share_proc","share",MC,"None found","0.001-0.01",""),
("A03","Farm size-class shares (<2, 2-10, >=10 ha)","farm_shares","shares",V2,"Agriculture Census 2015-16","fixed","Table reference owed."),
("A05","Mean land by class","land_mean","ha",V2,"Agriculture Census 2015-16, derived from area and holding shares x 1.08 ha","fixed","Derived."),
("E02a","Agro-climatic regions","regions","count",MC,"n/a","10-36",""),
("G08a","Insurance units per region","iu_per_region","count",MC,"PMFBY is area-yield based (Lok Sabha reply AU3866)","5-50",""),
("E04","Share of farms irrigated","irrigated_share","share",MC,"Not verified","0.3-0.7","In sensitivity analysis."),
("H08a","Persons per household","hh_size","persons",MC,"Not verified","4.0-5.0","In sensitivity analysis."),
("B01","Paddy yield","yield0","t/ha per crop",V1+" + "+MC,"RBI Handbook of Statistics on Indian States (DES): rice 2.9 t/ha; milling ratio 0.667 is a modelling choice","3.8-4.8",""),
("B06","Cropping intensity","crop_intensity","crops/yr",MC,"Not verified","1.2-1.6","In sensitivity analysis."),
("B05","Yield growth, real","yield_growth","per year",MC,"RBI Handbook: rice yield rose about 2% a year over the last decade","0-0.02","In sensitivity analysis."),
("B04","Idiosyncratic yield noise","yield_sd","log sd",MC,"None found","0.10-0.25",""),
("B07","Reference wholesale price","P0","Rs k/tonne",V2,"CCEA 13 May 2026: paddy (common) MSP KMS 2026-27 Rs 2,441/quintal","fixed",""),
("B16","Paid-out cost share of output value","cost_share","share",CAL,"Target: SAS 2018-19 crop income Rs 3,798/month, deflated (Rs 64.3k/yr)","0.35-0.50",""),
("C10a","Price elasticity of food demand","demand_elast","abs.",MC,"Not verified","0.3-0.8","In sensitivity analysis."),
("C10b","Income elasticity of food demand","income_elast_food","",MC,"Not verified","0.2-0.6",""),
("B21","Farm household income (composition base)","farm_hh_income","Rs k/yr",V2,"NABARD NAFIS 2021-22: Rs 13,661/month, deflated","fixed",""),
("C01","Non-farm household income (base)","nonfarm_hh_income","Rs k/yr",V2,"NABARD NAFIS 2021-22: Rs 11,438/month, deflated","fixed",""),
("B20a","Wage share of farm household income","wage_share","share",V2,"NSS Report 587: Rs 4,063 of Rs 10,218","fixed",""),
("B20b","Livestock, non-farm business and leasing share","other_share","share",V2,"NSS Report 587: Rs 2,357 of Rs 10,218","fixed",""),
("B20c","Wage income by land class, relative","wage_by_class","ratio",MC,"Size-class table of NSS Report 587 not opened","",""),
("C02a","Dispersion of non-farm income","nonfarm_sigma","log sd",CAL,"Target: HCES rural consumption Gini 0.237 (2023-24), 0.266 (2022-23)","0.40-0.65","In sensitivity analysis."),
("C02b","Dispersion of farm wage income","wage_sigma","log sd",CAL,"As C02a","0.35-0.60",""),
("B21k","Scaling of non-crop survey incomes to HCES consumption","kappa","factor",CAL,"Target: HCES 2023-24 rural MPCE Rs 4,122 x 12 x household size, deflated (Rs 237.7k)","1.3-1.8","Income surveys report less than the consumption survey. In sensitivity analysis."),
("C08","Saving rate above the consumption floor","save_rate","share",V2,"NABARD NAFIS 2021-22: expenditure 11,262 / income 12,698","0.05-0.20",""),
("C09a","Food share of spending","food_share","share",V1,"MoSPI HCES 2023-24: rural 47.04%","0.40-0.50",""),
("C05","Real growth of top non-farm incomes","growth","per year",MC,"None; scenario parameter","0.01-0.05","Slider. In sensitivity analysis."),
("C03","Pass-through of growth to the lowest incomes (trickle-down)","theta","0-1",MC,"None; this is the hypothesis under test","0-1","Slider. In sensitivity analysis."),
("B15","Mean number of buyers per farmer","buyers_mean","count",MC,"None found. NSS Report 587 has sale-agency tables (not opened).","1-8","Slider."),
("B11a","Trader margin with many buyers","margin_min","share of wholesale",MC,"None found","0.05-0.12",""),
("B11b","Trader margin with one buyer","margin_max","share of wholesale",MC,"v5 upper bound. Mitra et al. 2018 report large margins for West Bengal potato.","0.25-0.50",""),
("B13a","Share of farmers who know the wholesale price","info_share","share",MC,"None found","0-1","Slider."),
("B13b","Price pass-through to uninformed farmers","passthrough_uninformed","0-1",MC,"Mitra et al. 2018 (REStat 100(1)): pass-through negligible; information raises it","0.0-0.5",""),
("H09","Retail markup over wholesale","retail_markup","ratio",CAL,"Target: farmer share of consumer rupee near 50%. RBI WPS 08/2024: 33-37% (tomato, onion, potato), about 70% (milk)","0.3-1.5","Slider."),
("H15a","Trader costs, share of gross margin","trader_cost_share","share",MC,"None found","0.3-0.7",""),
("H15b","Processing and retail profit share of margin","proc_profit_share","share",MC,"None found","0.05-0.30",""),
("D01","Farm households indebted at start","debt_incidence_farm","share",V2,"NSS Report 587: 50.2%","fixed",""),
("D03a","Mean outstanding loan, farm households","debt_mean_farm","Rs k",V2,"NSS Report 587: Rs 74,121, deflated","fixed","Taken as the mean over all agricultural households."),
("D02","Non-farm rural households indebted","debt_incidence_nonfarm","share",V2,"NSS Report 588 (AIDIS 2019): 28.2% of non-cultivator households","fixed",""),
("D03b","Mean debt, non-farm rural households","debt_mean_nonfarm","Rs k",V2,"NSS Report 588: Rs 40,432, deflated","fixed",""),
("D04","Institutional share of debt by class","inst_share","shares",CAL,"Target: 69.6% institutional (NSS Report 587)","",""),
("D05a","Real interest rate, institutional","r_inst","per year",V2+" + "+MC,"AIDIS 2019: most institutional debt at 10-15% nominal; less 4% inflation","0.06-0.11",""),
("D05b","Real interest rate, non-institutional","r_inf","per year",V2+" + "+MC,"AIDIS 2019: most non-institutional debt at 20-25% nominal; less 4% inflation","0.16-0.30",""),
("D07a","Share of surplus income used for debt service","repay_rate","share",CAL,"Target: indebtedness near the survey incidence in early years","0.15-0.40",""),
("D07b","Annual probability of a new loan (farm, non-farm)","new_loan_prob","per year",CAL,"As D07a","",""),
("D07c","New loan size relative to mean outstanding debt","new_loan_size","ratio",MC,"None found","0.2-0.8",""),
("D07d","Share of an income shortfall that is borrowed","smooth_borrow","share",MC,"None found","0.2-0.8","In sensitivity analysis."),
("D07e","Credit limit, multiple of usual income","credit_limit","x income",MC,"None found","0.5-2.0","In sensitivity analysis."),
("D08","Debt ceiling before write-off","debt_ceiling","x income",MC,"None found","4-8",""),
("C09b","Consumption floor, share of the $3.00 line","floor_ratio","share",MC,"None found","0.4-0.8","In sensitivity analysis."),
("F01","Exit threshold: debt over income","exit_debt_multiple","x income",MC,"None found. Kept from v5.","2-6","Slider. In sensitivity analysis."),
("F02","Exit threshold: consecutive years","exit_years","years",MC,"None found. Kept from v5.","1-5","In sensitivity analysis."),
("F03","Exit probability once qualifying","exit_prob","per year",MC,"None found. Kept from v5.","0.10-0.40","In sensitivity analysis."),
("F06","Sale value of land","land_value","Rs k/ha",MC,"Not verified","500-2,000","In sensitivity analysis."),
("E01","Probability of an all-India drought year","p_drought","per year",V1,"Mujumdar et al. 2020, in Krishnan et al. (eds), ch. 6: 22 monsoon droughts since 1901","0.15-0.25","Scaled by the climate scenario."),
("E02b","Share of regions hit in a drought year","p_region_in_drought","share",MC,"None found","0.4-0.8","In sensitivity analysis."),
("E02c","Local event probability per region","p_local","per year",MC,"None found. CEEW 2020 reports event counts, not probabilities.","0.03-0.15",""),
("E03a","Severity mix: moderate, severe, extreme","sev_probs","shares",MC,"None found","",""),
("E03b","Yield loss by severity","sev_loss","share",MC,"None found","","Scaled by the climate scenario."),
("E04b","Loss multiplier for irrigated farms in drought","irrigation_buffer","ratio",MC,"None found","0.3-0.7",""),
("E03c","Local weather variation across insurance units","iu_sd","log sd",CAL,"Target: 28.5% of insured applications paid a claim (PIB 29 Aug 2026)","0.08-0.16",""),
("E06","Wage and livestock income loss per unit of crop loss","wage_loss_share","ratio",MC,"None found","0.1-0.5","In sensitivity analysis."),
("G01","PM-KISAN amount","pk_amount","Rs k/yr",V1,"PM-KISAN Operational Guidelines; PIB 20 Jun 2026","0-36","Slider. Held constant in real terms."),
("G02","PM-KISAN coverage by class","pk_coverage","share",V1+" + "+MC,"PIB 20 Jun 2026: 9.44 crore beneficiaries; Agriculture Census: 14.6 crore holdings (0.64). Split by class is a modelling choice.","0.55-0.75",""),
("G03","Fertiliser subsidy per operated hectare","fert_rate","Rs k/ha/yr",V2,"Union Budget 2026-27: Rs 1.71 lakh crore; operated area 157.14 m ha; derived","0-32.7","Slider. Paid in proportion to land, as a lower input cost."),
("G07","PMFBY enrolment","pmfby_enrol","share of farmers",V1,"PIB 11 Aug 2025: 4.19 crore farmers enrolled 2024-25; 14.6 crore holdings","0-1","Slider."),
("G06a","PMFBY farmer premium cap","pmfby_farmer_rate","share of sum insured",V1,"PIB 11 Aug 2025; Lok Sabha reply AU3866: 2% kharif, 1.5% rabi, 5% commercial","fixed",""),
("G06b","PMFBY indemnity level","pmfby_indemnity","share of average yield",V1+" + "+MC,"Scheme guidelines: 70%, 80% or 90%. 90% used.","0.7-0.9",""),
("G06c","Insurer loading","pmfby_loading","share",MC,"None found","0.1-0.3",""),
("G09a","Direct transfer to poor households","dbt_amount","Rs k/yr",MC,"Hypothetical. No matching central scheme found.","0-36","Slider."),
("G09b","Targeting errors: exclusion, inclusion","dbt_exclusion","shares",MC,"None found","0-0.4","In sensitivity analysis."),
]
EXTRA=[("H02","Deflator FY2018-19 to FY2025-26",round(M.DEF_1819,3),"factor",V1,"RBI Handbook of Statistics, CPI-Combined annual variation: 4.8, 6.2, 5.5, 6.7, 5.4, 4.6, 2.1%","fixed",""),
("H02b","Deflator FY2021-22 to FY2025-26",round(M.DEF_2122,3),"factor",V1,"As H02","fixed",""),
("H08b","Poverty line $3.00 (2021 PPP), per household",round(M.LINE3*P['hh_size'],1),"Rs k/yr",V2,"World Bank Poverty and Equity Brief 2025 via press: about Rs 60 a person a day in 2021; deflated; x household size","",""),
("H08c","Poverty line $4.20 (2021 PPP), per household",round(M.LINE42*P['hh_size'],1),"Rs k/yr",V2,"As H08b","",""),
("H10","Random streams","4 (initial state, climate, yields, behaviour)","",MC,"Common random numbers across policy scenarios","",""),
("H11","Seeds per scenario","30 (20 for mixes, 10 for sensitivity)","",MC,"","",""),]
def val(k):
    v=P[k]
    if isinstance(v,tuple): return " / ".join(str(round(x,3)) for x in v)
    return round(v,3) if isinstance(v,float) else v
REG=[dict(id=r[0],name=r[1],key=r[2],value=("0.2 / 0.1" if r[2]=="dbt_exclusion" else val(r[2])),unit=r[3],status=r[4],source=r[5],range=r[6],note=r[7]) for r in ROWS]
REG+=[dict(id=r[0],name=r[1],key="",value=r[2],unit=r[3],status=r[4],source=r[5],range=r[6],note=r[7]) for r in EXTRA]
if __name__=="__main__":
    with open("out/assumption_register_v6.csv","w",newline="",encoding="utf-8-sig") as f:
        w=csv.writer(f); w.writerow(["ID","Parameter","Code name","Value","Unit","Status","Source","Plausible range","Note"])
        for r in REG: w.writerow([r["id"],r["name"],r["key"],r["value"],r["unit"],r["status"],r["source"],r["range"],r["note"]])
    import collections; print(len(REG), collections.Counter(r["status"] for r in REG))
    missing=[k for k in P if k not in [r[2] for r in ROWS] and not k.endswith("_on") and k not in ("freq_mult","sev_mult","climate_on","fert_full","dbt_inclusion","event_year","event_loss")]
    print("unregistered:",missing)
