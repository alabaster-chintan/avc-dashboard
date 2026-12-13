# Audit of the agricultural value chain ABM (v5): Phase 1

Nov 16, 2026 · Chintan Shinde

## Summary

The v5 model cannot answer the three policy questions in its present form. The rise in inequality is written into the income growth rule. Farm incomes are nominal and most other values are real or fixed, so every subsidy shrinks to a rounding error over 50 years. The fertiliser subsidy is coded as a cash transfer, so it is the same instrument as PM-KISAN. The two 'effective thresholds' (Rs 12k and Rs 13k) do not survive a multi-seed test.

Of 100 register entries, 46 are Wrong, 25 Unsupported, 23 Modelling choices, 4 Outdated and 2 Verified.

The audit covers the recovered `model_v5.py`. The two dashboard files were not available. Dashboard findings below come from the recovered Key Findings text and sensitivity script.

## How the audit was done

- **Code tests.** 10 to 12 seeds, 1,500 to 2,000 agents, 50 years. All monetary outputs are in Rs thousand per household per year unless stated.
- **Sources.** Each number was checked this session against a web source. The register marks each entry as verified at the publisher, verified through a secondary report, or not verified. For most Government of India surveys I confirmed the figure and report number but did not open the table. Exact table and page references are still owed for those entries.
- **Not verified.** No peer-reviewed source was checked for the farm-size and yield relationship, demand elasticities, farmer exit rates, or ABM reporting standards. These are flagged in the register and must be checked before Phase 2 uses them.

## Findings ranked by severity

### Critical

**1. The inequality result is an input.** Non-farm income grows each year by GDP growth minus inflation x (1 - market power). Market power is a constant per class with no source. The rule gives processors 5.75% a year and BPL households 1.6% a year. Over 50 years, processor income rises from Rs 710k to Rs 9,830k and BPL income from Rs 56k to Rs 88k. The bottom 50% income share falls from 15.0% to 5.9% for this reason. Trickle-down is assumed to fail. It is not tested. (Register C03, C04)

**2. There is no value chain.** Middleman and processor incomes are exogenous. The margin taken from farmers (about Rs 19 million per 2,000 agents in year 1) is not paid to any agent. Consumer spending (about Rs 205 million) has no recipient. Interest payments have no recipient. No money moves from one class to another except taxes into subsidies. The Money Flow tab therefore cannot show flows between classes. (C11, D09, H15)

**3. Real and nominal values are mixed.** The market price compounds with inflation and reaches about Rs 248k per tonne in year 50. Input costs, the wage supplement, subsistence floors, subsidies and mobility thresholds stay fixed. Non-farm incomes grow at roughly real rates. PM-KISAN is 13.6% of smallholder income in year 1 and 2.7% in year 50. This explains why 'nothing much changes' when policies are switched on. The 'real 2026 INR' label is wrong. (H01, B18, G12)

**4. The fertiliser subsidy is a cash transfer in the code.** It is paid as cash to smallholders and medium farmers. It does not lower input cost. At Rs 6k and Rs 9k it gives exactly the same smallholder results as PM-KISAN. The finding that fertiliser subsidy is 'the strongest single lever' reflects only the larger amounts on its test grid. (G04, G05)

**5. The model has no poverty measure.** It reports Gini and income shares. It cannot rank policies by poverty impact. (H08)

### High

**6. The 'effective thresholds' are artefacts.** The threshold is the first amount on the test grid where year-50 savings exceed baseline, in one seed. Rs 12k and Rs 13k are grid points. Across 12 seeds the same rule gives thresholds from Rs 2k to Rs 9k for PM-KISAN and Rs 3k to Rs 27k for fertiliser.

| Amount (Rs k a year) | Change in year-50 smallholder savings, mean and 95% CI (Rs k) | Seeds with a gain | Change in exits (of 487 smallholders) |
| --- | --- | --- | --- |
| PM-KISAN 6 | +18.4 ± 18.2 | 67% | -3.2 ± 0.9 |
| PM-KISAN 9 | +32.1 ± 13.4 | 92% | -4.8 ± 1.1 |
| PM-KISAN 12 | +24.5 ± 14.4 | 83% | -6.7 ± 1.3 |
| PM-KISAN 24 | +70.2 ± 19.5 | 92% | -13.9 ± 2.4 |
| Fertiliser 9 | +32.1 ± 13.4 | 92% | -4.8 ± 1.1 |
| Fertiliser 13 | +32.0 ± 16.3 | 92% | -7.3 ± 1.1 |
| Fertiliser 27 | +74.9 ± 22.0 | 100% | -15.2 ± 2.6 |

Exits fall roughly in proportion to the amount. There is no threshold. The savings measure is also biased: a policy that prevents exits keeps indebted farmers in the average. (H11, H12, H13)

**7. Scenario comparisons are confounded.** Baseline and policy runs with the same seed get different shock years in 12 of 12 seeds. The exit rule draws from the same random stream as the shocks. Single-seed differences mix the policy with a different climate history. (H10)

**8. Farmer exit is decided at initialisation.** Every farmer who exits started in debt. 88% of farmers who started in debt exit. No farmer who started debt-free exits. Initial debt of about Rs 83k at 30% interest cannot be serviced from an income of Rs 44k. Shocks and prices play almost no part. (F05)

**9. The information asymmetry lever does nothing.** Information pools of 1, 5, 20 and 100 peers give the same price discount (12.5%). Each farmer takes the best of 20 offers, which always lands near the minimum markup. The 12% to 38% markup range is never used. The selling pool does matter: one buyer gives 17.5%, twenty give 12.5%. (B12, B14, B15)

**10. Land classes do not match the Agriculture Census.** The model has 50% / 40% / 10% of farmers in the <2 ha, 2-10 ha and >10 ha classes. The Census has 86.08% / 13.35% / 0.57%. 'Marginal' means below 1 ha, not below 2 ha. The model's large farmers average 7.0 ha, below the 10 ha floor of their class. The implied average holding is 1.89 ha against 1.08 ha. (A03 to A07, A10)

**11. All farm debt is priced as moneylender debt.** The SAS 2019 puts 69.6% of agricultural households' outstanding loans with institutional sources and 20.5% with professional moneylenders. AIDIS 2019 puts 66% of rural debt with institutions. Secondary reports of AIDIS show most non-institutional debt at 20-25% nominal and most institutional debt at 10-15%. A 30% real rate on all debt is not supported. (D04, D05)

**12. Smallholder income is far below survey levels.** The model starts smallholders at Rs 44k a year. The SAS 2018-19 average for all agricultural households is Rs 10,218 a month (Rs 122.6k a year) at 2018-19 prices, of which wages are Rs 4,063 and crops Rs 3,798. (B20, B21)

**13. PMFBY is not modelled as insurance.** Every farmer is covered at no premium and receives a flat Rs 8k in a national shock year, about 3 years in 50. PIB reports about 4.19 crore farmers enrolled in 2024-25, and 26.33 crore of 92.46 crore insured applications paid since 2016 (28.5%). (G07, G08)

**14. There is no budget.** The government pool resets each year. Subsidies are capped by tax collected so far in that year, and unspent tax is discarded. No scenario has a fiscal cost. Policies cannot be compared per rupee. (G11)

### Medium

- A shock reduces the debt of indebted farmers. Savings are multiplied by a factor below one, including when negative. (E05)
- Each shock lowers non-farm income permanently. (E06)
- Shock frequency is 6.4% of years. All-India monsoon droughts occurred in about 18% of years since 1901. Shocks are national and of one size. (E01 to E03)
- Yield appears to be in milled rice and price in paddy. (B03)
- The price base is not inflated to 2026 while costs are. The 2024 to 2026 deflator is 1.1236 against about 1.068 from CPI. (B08, H02)
- Farm income cannot fall below Rs 1k, so crop losses never create a loss. (B19)
- The wealth Gini is shifted by the most indebted agent and excludes land. (H07, C13)
- 30% of an exiting farmer's land disappears. (F06)
- Exited farmers are held at the debt ceiling for the rest of the run: mean debt Rs 695k on income of Rs 87k. (D08)
- PM-KISAN reaches every farmer in the model. In 2026 it reached 9.32 to 9.44 crore beneficiaries per instalment. (G02)
- The DBT of Rs 6k to BPL households matches no central scheme. (G09)

### Low

- The year-0 Gini of 0.652 is an initialisation artefact. Year 1 is 0.536. (H05)
- The shock process is one Bernoulli draw a year, not Poisson. (E02)
- The code cites 'NSSO Agriculture Census' and 'AIDIS: 50.2%'. The Census is run by the agriculture ministry and the 50.2% figure is from the SAS. (A05, D01)
- The 90% price floor never binds. (E09)

## Answers to the economics questions

| Question | Finding |
| --- | --- |
| Is income Gini the right comparison for WID? | No. The World Inequality Lab reports income shares: top 10% 57.7%, bottom 50% 15.0%, top 1% 22.6% in 2022-23, for pre-tax national income per adult. The 0.51 to 0.61 Gini is quoted by a secondary source as a WID-based figure for 2004 to 2023. The model uses it as a 50-year forecast for a population that is 65% farmers. The simulated path is 0.536 to 0.658. |
| Are consumption and wealth Gini handled separately and correctly? | No. Consumption Gini is not computed (HCES 2023-24: 0.237 rural, 0.284 urban). The wealth Gini uses financial savings only and an invalid formula. |
| Do land classes match the Census and SAS? | No. See finding 10. |
| Are yields and prices grounded in DES, CACP and Agmarknet? | Partly. The Rs 23k price matches paddy MSP for 2024-25 and is now Rs 24.41k. Yields and input costs have no traceable source. No Agmarknet data is used. |
| Is the farmgate-to-retail spread supported? | No. The model has no retail price. RBI estimates farmers receive 33-37% of the consumer rupee for tomato, onion and potato, and about 70% for milk. The model's effective 12.5% discount is against an MSP-level price, not a retail price. |
| Do informal credit share and rates match RBI and NSS? | No. See finding 11. |
| Is there evidence for the 4x threshold and 22% exit probability? | None found. Both are calibration choices. The code cites SAS 2019, which reports indebtedness, not an exit rule. |
| Do policy amounts match official data? | PM-KISAN amount: yes. PMFBY average claim: yes (Rs 8,073 per paid application, nominal). Fertiliser: no. The 2026-27 budget of Rs 1.71 lakh crore is about Rs 11.7k per holding and scales with area. Coverage is overstated for PM-KISAN and PMFBY. |
| Is the shock calibration defensible? | No. Frequency is about a third of the all-India drought frequency. The CEEW report does not provide the parameter attributed to it. Severity has no source. |
| Is trickle-down a testable hypothesis in the model? | No. See findings 1 and 2. |

## The four earlier bug fixes

| Fix | Result | Evidence |
| --- | --- | --- |
| 1. Price ratchet | Holds | With shocks every 5 years, year-50 price is 1.016 x baseline. Smallholder income is Rs 9.9k lower and savings Rs 44k lower. |
| 2. Subsidies in income Gini | Holds mechanically | All policies lower Gini by 0.038 in year 5 and by 0.005 ± 0.003 in year 50. The effect fades because of finding 3. |
| 3. Distress migration | Runs, but mis-specified | 36% of smallholders exit in baseline. See finding 8. |
| 4. Consumer mobility | Does not operate | No consumer changes class in 50 baseline years. The BPL class grows only through farmer exits. |

## Review of the policy findings

| Claim in policy\_analysis.html | Verdict |
| --- | --- |
| DBT to BPL has zero effect on farmer savings | True by construction. No link exists between consumers and farmers. Not a finding. |
| PMFBY does not reduce exits | True by construction. It pays in about 3 of 50 years, to everyone, regardless of loss. Not a finding about crop insurance. |
| Fertiliser subsidy is the strongest single lever | Not supported. It is cash, and equal to PM-KISAN at equal amounts. |
| PM-KISAN threshold of Rs 12k; fertiliser threshold of Rs 13k | Not supported. See finding 6. |
| Rs 6k of PM-KISAN is below the effective level | Not supported. At Rs 6k the savings gain is +18.4 ± 18.2 and exits fall by 3.2 ± 0.9 of 487. The effect is small and roughly linear in the amount. |

No policy conclusion from v5 should be used.

## What Phase 2 has to change

1. One numeraire: real 2026 rupees, CPI-Combined, FY2025-26 base.
2. A closed value chain: farm sale, trader margin, processor margin, retail price, consumer spending. Margins become trader and processor income.
3. Land, income, debt and credit sources set from the Agriculture Census, SAS and AIDIS tables, with table references.
4. Fertiliser subsidy as an input price. PMFBY as insurance with enrolment, premium and loss-based payout. PM-KISAN with actual coverage.
5. Regional shocks with a severity distribution.
6. Poverty headcount and gap against two stated lines. A fixed budget so policies are compared per rupee.
7. Separate random streams, 30 or more seeds, confidence intervals, fixed-cohort outcomes.
8. Exit rule kept as a labelled modelling choice with sensitivity analysis.

## Sources

Verified at the publisher this session:

- S3. MoSPI, All India Debt and Investment Survey, NSS 77th Round, Press Note, 10 September 2021 (NSS Report No. 588). [mospi.gov.in](https://www.mospi.gov.in/sites/default/files/press_release/press_note-AIDIS-240821.pdf)
- S4. PIB, 22nd Instalment of PM-KISAN, 19 March 2026. [pib.gov.in](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/mar/doc2026319829701.pdf). PIB, 23rd Instalment of PM-KISAN, 20 June 2026. [pib.gov.in](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/jun/doc2026620898101.pdf). PM-KISAN Operational Guidelines. [pmkisan.gov.in](<https://pmkisan.gov.in/Documents/RevisedPM-KISANOperationalGuidelines(English).pdf>)
- S5. PIB, Pradhan Mantri Fasal Bima Yojana, 11 August 2025. [pib.gov.in](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/aug/doc2025811604501.pdf). PIB, 29 August 2026. [pib.gov.in](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/aug/doc_9735_20260829_18493301.pdf)
- S8. MoSPI, Household Consumption Expenditure Survey 2023-24, Press Note, 27 December 2024. [mospi.gov.in](https://www.mospi.gov.in/sites/default/files/press_release/HCES_Press_Note_2023-24_27122024_rev.pdf)
- S9. Roy, R. et al. (2024). Vegetables Inflation in India: A Study of Tomato, Onion and Potato. RBI Working Paper Series (DEPR) 08/2024. [rbi.org.in](https://rbi.org.in/scripts/PublicationsView.aspx?Id=22723)
- S10. Mitra, S., Mookherjee, D., Torero, M. and Visaria, S. (2018). Asymmetric Information and Middleman Margins: An Experiment with Indian Potato Farmers. Review of Economics and Statistics 100(1): 1-13. [doi.org/10.1162/REST\_a\_00699](https://doi.org/10.1162/REST_a_00699)
- S11. RBI, Annual Report, selected indicators table (CPI inflation 2023-24 to 2025-26). [rbi.org.in](https://www.rbi.org.in/scriptS/AnnualReportPublications.aspx?Id=1477)
- S13. RBI, Handbook of Statistics on Indian States, state-wise yield of rice (source: DES). [rbi.org.in](https://website.rbi.org.in/documents/d/rbi/HSIS202425_T80)
- S14. Mujumdar, M. et al. (2020). Droughts and Floods. In Krishnan, R. et al. (eds), Assessment of Climate Change over the Indian Region, ch. 6. Springer. [link.springer.com](https://link.springer.com/chapter/10.1007/978-981-15-4327-2_6)
- S1 (part). Lok Sabha Unstarred Question 1123, 8 February 2022: average holding 1.08 ha, Agriculture Census 2015-16. [eparlib.sansad.in](https://eparlib.sansad.in/bitstream/123456789/983752/1/AU1123.pdf)

Verified through secondary reports only. Primary tables still to be opened:

- S1. Agriculture Census 2015-16, size-class shares of holdings and area. Provisional shares via [Business Standard](https://www.business-standard.com/article/news-ians/operated-farm-area-declines-shows-agri-census-2015-16-118100101221_1.html).
- S2. NSS Report No. 587, Situation Assessment of Agricultural Households, 2019. Figures via [PTI in Business Today](https://www.businesstoday.in/industry/agriculture/story/over-50-agricultural-households-in-debt-with-average-loan-of-rs-74000-in-2019-nso-survey-306431-2021-09-11).
- S6. Union Budget 2026-27, fertiliser subsidy. Figures via [Business Today](https://www.businesstoday.in/latest/economy/story/centre-tables-second-supplementary-demand-for-grant-for-fy26-with-net-cash-outgo-of-rs-201-lakh-crore-519935-2026-03-10) and [Deccan Herald](https://www.deccanherald.com/amp/story/business%2Funion-budget%2Funion-budget-2026-food-fertiliser-and-fuel-subsidy-pegged-lower-by-447-3882208).
- S7. Bharti, N. K., Chancel, L., Piketty, T. and Somanchi, A. (2024). Income and Wealth Inequality in India, 1922-2023. World Inequality Lab working paper. Not peer reviewed. Figures via [The Hindu](https://www.pressreader.com/india/the-hindu-erode-9WW6/20240424/281874418464858).
- S12. CCEA, MSP for Kharif crops, Marketing Season 2026-27, 13 May 2026. Via [The Statesman](https://www.thestatesman.com/business/ccea-approves-higher-msp-for-kharif-crops-major-hike-for-oilseeds-and-cotton-1503593554.html).
- S16. World Bank, Poverty and Equity Brief: India, 2025. Via [Business Today](https://www.businesstoday.in/amp/latest/economy/story/world-bank-indias-extreme-poverty-drops-to-23-employment-growth-outpaces-working-age-population-473528-2025-04-24).
- S17. NABARD, All India Rural Financial Inclusion Survey 2021-22. Via [Business Standard](https://business-standard.com/economy/news/rural-households-indebtedness-rose-between-2016-17-and-2021-22-nabard-124100901184_1.html).

Flagged, not from the permitted hierarchy:

- S15. Mohanty, A. (2020). Preparing India for Extreme Climate Events. CEEW. Think-tank report. Used only to check the model's own citation. [ceew.in](https://www.ceew.in/publications/preparing-india-extreme-climate-events)
- The AIDIS interest-rate bands (D05) and the SAS income for households under 2 ha (B21) come from secondary summaries and media analysis.

One conflict between sources: PIB factsheets of March and June 2026 give the 2026-27 PM-KISAN allocation as Rs 60,000 crore. A later secondary report gives Rs 63,500 crore. Not resolved.
