# Methods note: agricultural value chain ABM, version 6

Nov 16, 2026 · Chintan Shinde

## Purpose

The model asks three questions. Which policy, or mix, reduces rural poverty most per rupee? How does the effect change with the amount? What happens under climate shocks of different size and frequency? It replaces version 5, which the Phase 1 audit found unusable for these questions.

The model shows what follows from its assumptions. It is not a forecast and it does not replace evaluation evidence.

## Model structure

**Agents.** 10,000 rural households: 54% farm households in three land classes (86.08% below 2 ha, 13.35% from 2 to 10 ha, 0.57% above 10 ha), 1.5% market intermediaries, 0.3% agro-processing and retail enterprises, and the rest non-farm households. Non-farm households are sorted each year into subsistence, middle-income and high-income tiers by consumption. Households sit in 20 regions and 200 insurance units.

**Time and units.** Annual steps for 50 years. All values are in real FY2025-26 rupees, deflated with CPI-Combined annual averages. There is no general inflation in the model.

**Process each year.**

1. Climate. A drought year occurs with probability 0.18. In a drought year 60% of regions are hit. In other years each region faces a 7% chance of a local event. Losses are 15%, 30% or 50% of yield. Irrigated farms lose half as much in a drought. Insurance units also draw local weather variation.
2. Production and price. Output is land x yield x cropping intensity x the shock and noise factors. The wholesale price moves with national supply and demand around the paddy MSP.
3. Value chain. Each farmer sells to a trader at a margin that falls with the number of buyers available. Farmers who do not know the wholesale price receive only 30% of any price change. Retail adds a markup. Trader margins and processor profits are paid to those agents. Consumer food spending equals farm revenue plus trader margin plus processing margin in every year.
4. Other income. Farm households earn wages and livestock income. Non-farm households earn wage and business income. These grow at a rate that rises with income rank. The parameter theta sets how much of top-income growth reaches the lowest incomes. This is the trickle-down hypothesis, stated as a parameter and tested.
5. Policies. PM-KISAN pays Rs 6k to 64% of farm households. The fertiliser subsidy lowers input cost by Rs 10.9k per operated hectare. PMFBY covers 27% of farmers, charges up to 2% of the sum insured and pays on the area yield of the insurance unit. A hypothetical transfer pays households that were below the $4.20 line last year, with targeting errors.
6. Credit. Households service debt from income above a consumption floor. Unpaid interest is capitalised. Households borrow part of an income shortfall and take new loans for lumpy expenses. Institutional debt costs 8.5% real and non-institutional debt 18.5% real. Paid non-institutional interest becomes trader income. Debt above five times usual income is written off.
7. Exit. A farm household whose debt exceeds four times its income for three years exits with probability 0.22 a year. Its land goes to another farmer in the region and the sale clears debt.
8. Measurement. Consumption is compared with the World Bank $3.00 and $4.20 lines (2021 PPP), scaled to a household of 4.5.

**Randomness.** Four separate random streams drive the initial state, climate, yields and behaviour. Every policy scenario with the same seed faces the same climate and yield history.

## Calibration

The assumption register has 79 entries. 28 are verified against a source, 9 are calibrated to a cited target and 42 are modelling choices. Each parameter in `model_v6.py` carries its register ID and status in an inline comment.

Four calibrations matter most.

- **Income level (kappa = 1.55).** Income surveys report less than the consumption survey. Non-crop incomes are scaled so that mean household consumption matches HCES 2023-24 rural MPCE (Rs 4,122 a month), deflated. Without this the model would show far more poverty than any published estimate.
- **Cost share (0.40).** Set so that mean crop income matches the SAS 2018-19 figure.
- **Credit turnover.** The repayment share and new-loan probabilities are set to keep farm indebtedness near the survey level in the early years.
- **Insurance-unit variation.** Set so that about 28.5% of insured farmers are paid a claim, as in PIB data.

## Validation

Values are for year 1 under the current policy package and historical climate, mean of 30 seeds.

| Stylised fact | Model | Evidence | Fit |
| --- | --- | --- | --- |
| Land-class shares of holdings | 86.1 / 13.4 / 0.6% | Agriculture Census 2015-16: 86.08 / 13.35 / 0.57% | By construction |
| Mean household consumption | Rs 234k | HCES 2023-24 rural, deflated: Rs 238k | Calibrated |
| Consumption Gini | 0.27 | HCES rural: 0.237 (2023-24), 0.266 (2022-23) | Close, slightly high |
| Mean crop income, farm households | Rs 63.1k | SAS 2018-19, deflated: Rs 64.3k | Calibrated |
| Farm households indebted | 60% in year 1; 54% over years 1-5; 41% in year 10 | SAS 2019: 50.2% | Too high at first, then declines. Not stationary. |
| Mean debt, farm households | Rs 102k | SAS 2019, deflated: Rs 104.5k | Close |
| Institutional share of farm debt | 68% | SAS 2019: 69.6% | Close |
| Farmer's share of consumer rupee | 48% | RBI: 33-37% (tomato, onion, potato), about 70% (milk) | Inside the range. One composite crop. |
| Poverty headcount, $3.00 / $4.20 | 9.1% / 32.8% | World Bank 2022-23, national: 5.3% / 23.9% | Plausible for a rural sample. No rural figure was verified. |
| PMFBY: share of insured paid | 30% | PIB: 28.5% of applications | Calibrated |
| PMFBY: mean claim | Rs 6.7k | PIB: Rs 7.8k per paid application, nominal | Low |
| PMFBY: premium subsidy per farm household | Rs 0.28k | Central allocation 2026-27 of Rs 12,200 crore is about Rs 0.84k per holding before the state share | Too low by a factor of three or more |
| Farm household income | Rs 252k | NAFIS 2021-22, deflated: Rs 197k | High by design (kappa) |
| Top 10% income share | 24% | WIL 2022-23, national: 57.7% | Not comparable. No urban or top incomes. |

Three gaps should be kept in view: indebtedness drifts down over time, PMFBY is fiscally too small, and the model has no top of the income distribution.

## Experiments

| Experiment | Scenarios | Seeds | Horizon |
| --- | --- | --- | --- |
| Policy by climate | 7 policies x 5 climate regimes | 30 | 50 years |
| Amount sweeps | 4 instruments, 5 to 8 amounts each | 30 | 50 years |
| Equal-budget mixes | 30 mixes x 3 climate regimes | 20 | 20 years |
| Single nationwide event in year 10 | 7 policies x 3 loss sizes | 30 | 25 years |
| Structural levers | 6 parameters, 4 to 5 values each | 30 | 50 years |
| Sensitivity to modelling choices | 22 parameters, low and high | 10 | 20 years |
| Growth and pass-through | 3 x 4 | 20 | 20 years |

Policy effects are paired differences against the same seeds with no policy. Intervals are 95% confidence intervals across seeds. They measure simulation noise only, not uncertainty about parameters or structure.

## Results

Effects are averages over years 1 to 20 under historical climate unless stated.

| Policy at current design | Cost, Rs k per household | Change in $3.00 headcount | Change in $4.20 headcount | $4.20 points per Rs 1k |
| --- | --- | --- | --- | --- |
| PM-KISAN | 2.04 | -0.27 ± 0.01 | -0.77 ± 0.01 | 0.38 |
| Fertiliser subsidy | 6.37 | -0.33 ± 0.01 | -1.26 ± 0.02 | 0.20 |
| PMFBY | 0.15 | -0.02 ± 0.00 | -0.04 ± 0.01 | 0.26 |
| Targeted transfer, Rs 6k | 1.53 | -0.88 ± 0.02 | -0.99 ± 0.01 | 0.64 |
| Current package | 8.57 | -0.57 ± 0.02 | -2.00 ± 0.04 | 0.23 |

- **Amounts.** Responses are close to linear. There is no threshold. PM-KISAN at Rs 12k lowers the $4.20 headcount by 1.50 points and at Rs 24k by 2.85 points.
- **Equal budget.** With the budget of the current package (Rs 8.6k per household a year), the best mix tested puts everything into the targeted transfer: -3.4 points at $3.00 and -4.1 points at $4.20. PM-KISAN alone gives -0.8 and -2.9. Fertiliser alone gives -0.4 and -1.6. The order holds in all three climate regimes.
- **Farm exits.** At equal budget, PM-KISAN and the targeted transfer each prevent about 40 of 260 exits over 20 years. Fertiliser prevents about 20.
- **Climate.** Average $4.20 poverty with no policy is 19.8% with no shocks, 22.7% under historical climate and 29.2% with shocks twice as frequent and 1.5 times as severe. A single nationwide event with a 15%, 30% or 50% yield loss raises $4.20 poverty in that year by 7, 19 and 40 points. The current package reduces these by about one point.
- **Trickle-down.** With no pass-through, raising top-income growth from 0 to 5% a year lowers $4.20 poverty from 27.1% to 23.6% and raises $3.00 poverty from 7.7% to 8.5%. With full pass-through, $3.00 poverty falls to 3.3%. The outcome depends on the pass-through, which the model does not estimate.
- **Market structure.** Moving from one buyer per farmer to five raises the farmer's share of the consumer rupee from 38% to 52% and lowers $4.20 poverty from 23.8% to 19.9%. Price information for all farmers lowers it by 0.5 points.

## Which conclusions depend on modelling choices

- **Poverty ranking.** Targeted transfer, then PM-KISAN, then fertiliser. This order held in 44 of 44 sensitivity runs. The size of the gap moves a great deal: it is largest when incomes are lower (kappa 1.3) and smallest with larger targeting errors.
- **Exit ranking.** The targeted transfer prevented the most exits in 29 of 44 runs and PM-KISAN in most of the rest. This conclusion depends on the exit rule. Exits fall to almost zero when the exit threshold is set at or above the debt ceiling.
- **Levels of poverty.** These depend on kappa and household size. Use the differences between scenarios, not the levels.
- **Size of climate effects.** These depend on the demand elasticity (0.5) and on the absence of public stocks and trade.

## Limitations

1. The ranking favours the targeted transfer partly by assumption. Farmers do not change fertiliser use or yields when the subsidy changes. Transfers are not invested. Targeting errors are assumed, not estimated.
2. There is no public distribution system, buffer stock, MSP procurement or trade. Price spikes after shocks are overstated.
3. One composite crop stands for all agriculture. Livestock is an income line, not a modelled activity.
4. The population is rural. There are no urban households, no migration and no remittances.
5. Population, household size and land are fixed apart from distress exits. There is no land fragmentation.
6. Poverty lines are per person. A fixed household size of 4.5 was not verified.
7. Write-offs of unpayable debt average about 2% of household income a year, which is high.
8. Table and page references are still owed for figures verified through secondary reports. Peer-reviewed sources were not verified for elasticities, the farm-size and yield relationship, or exit rates. The model description does not yet follow the ODD protocol.

## Deflator

CPI-Combined annual average inflation, RBI Handbook of Statistics on the Indian Economy: 4.8% (2019-20), 6.2%, 5.5%, 6.7%, 5.4%, 4.6%, 2.1% (2025-26). FY2018-19 to FY2025-26: 1.410. FY2021-22 to FY2025-26: 1.201. FY2023-24 to FY2025-26: 1.068.

## References

- Agriculture Census 2015-16, Department of Agriculture and Farmers Welfare. Shares via Lok Sabha replies and press reports.
- MoSPI. NSS Report No. 587, Situation Assessment of Agricultural Households and Land and Livestock Holdings of Households in Rural India, 2019.
- MoSPI. NSS Report No. 588, All India Debt and Investment Survey, 2019. Press note, 10 September 2021. [mospi.gov.in](https://www.mospi.gov.in/sites/default/files/press_release/press_note-AIDIS-240821.pdf)
- MoSPI. Household Consumption Expenditure Survey 2023-24. Press note, 27 December 2024. [mospi.gov.in](https://www.mospi.gov.in/sites/default/files/press_release/HCES_Press_Note_2023-24_27122024_rev.pdf)
- NABARD. All India Rural Financial Inclusion Survey 2021-22. Via press reports.
- PIB. PM-KISAN factsheets, 19 March 2026 and 20 June 2026. [pib.gov.in](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/jun/doc2026620898101.pdf)
- PIB. Pradhan Mantri Fasal Bima Yojana factsheets, 11 August 2025 and 29 August 2026. [pib.gov.in](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/aug/doc_9735_20260829_18493301.pdf)
- Lok Sabha Unstarred Question 3866 (PMFBY premium rates and area approach). [eparlib.nic.in](https://eparlib.nic.in/bitstream/123456789/977813/1/AU3866.pdf)
- Union Budget 2026-27, fertiliser subsidy. Via press reports.
- CCEA. Minimum Support Prices for Kharif crops, Marketing Season 2026-27, 13 May 2026. Via press reports.
- RBI. Handbook of Statistics on the Indian Economy, Consumer Price Index annual variation. [rbi.org.in](https://www.rbi.org.in/scriptS/PublicationsView.aspx?id=24061)
- RBI. Handbook of Statistics on Indian States, state-wise yield of rice. [rbi.org.in](https://website.rbi.org.in/documents/d/rbi/HSIS202425_T80)
- RBI Working Paper Series (DEPR) 08/2024. Vegetables Inflation in India: A Study of Tomato, Onion and Potato. [rbi.org.in](https://rbi.org.in/scripts/PublicationsView.aspx?Id=22723)
- Mitra, S., Mookherjee, D., Torero, M. and Visaria, S. (2018). Asymmetric Information and Middleman Margins: An Experiment with Indian Potato Farmers. Review of Economics and Statistics 100(1): 1-13. [doi.org/10.1162/REST\_a\_00699](https://doi.org/10.1162/REST_a_00699)
- Mujumdar, M. et al. (2020). Droughts and Floods. In Krishnan, R. et al. (eds), Assessment of Climate Change over the Indian Region, ch. 6. Springer. [link.springer.com](https://link.springer.com/chapter/10.1007/978-981-15-4327-2_6)
- World Bank. Poverty and Equity Brief: India, 2025. Via press reports.
- Bharti, N. K., Chancel, L., Piketty, T. and Somanchi, A. (2024). Income and Wealth Inequality in India, 1922-2023. World Inequality Lab working paper. Not peer reviewed. Used for comparison only.
