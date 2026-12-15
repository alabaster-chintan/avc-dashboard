"""Narration scripts and scene specs for the three trickle-down videos.
Each scene: kind, visual params, beats (spoken sentences). Element reveal steps refer to beat indexes."""
import json
R = json.load(open('/home/claude/videos/data/results.json'))

def s(name, key, t): return R[name][key][t]

STORIES = []

# ------------------------------------------------------------------ 1. Which scheme works best
STORIES.append(dict(slug='1_which_scheme_works_best', title='Which scheme does the most for the poor?', scenes=[
    dict(kind='title', title='Which scheme does the most for the poor?',
         sub='A simulation of India\'s rural economy', beats=[
        "India spends lakhs of crores every year to support farmers and the rural poor.",
        "Each scheme has its own logic. But which one does the most to reduce poverty, for every rupee spent?",
        "We built a simulation to find out."]),
    dict(kind='dots', head='10,000 rural households, 50 years', beats=[
        "The model follows ten thousand rural households for fifty years.",
        "Just over half of them farm, and most of those farms are smaller than two hectares, as in the Agriculture Census.",
        "Traders, processors and wage earning households make up the rest.",
        "Droughts and floods arrive at random, and incomes, debts and prices change from year to year."]),
    dict(kind='cards', head='Four schemes, tested one at a time', cards=[
        ('PM-KISAN', '₹6,000 a year', 'Paid to landholding farmers', 1),
        ('Fertiliser subsidy', '₹10,900 per hectare', 'Grows with the land cultivated', 2),
        ('Crop insurance (PMFBY)', 'Area-yield cover', 'Pays when local yields fall', 3),
        ('Cash transfer (comparison)', '₹6,000 a year', 'To poor households, farm or not', 4)],
        beats=[
        "We tested four schemes, one at a time.",
        "PM Kisan pays six thousand rupees a year to landholding farmers.",
        "The fertiliser subsidy lowers the cost of inputs, so it grows with the land a farmer cultivates.",
        "Crop insurance under the Fasal Bima Yojana pays out when yields fall in an area.",
        "For comparison, we added an option that India does not run as a single scheme: six thousand rupees a year to poor households, whether they farm or not. We assumed it misses one poor household in five, and reaches some that are not poor."]),
    dict(kind='statement', head='How we compared them', lines=[
        ('Years of household poverty avoided', 'big', 0), ('for every ₹10 lakh spent', 'mid', 0),
        ('Poverty line: World Bank $4.20 a day (2021 PPP)', 'small', 1),
        ('Average of 30 runs with different weather', 'small', 2)], beats=[
        "To compare them fairly, we counted the years of poverty each scheme prevents, for every ten lakh rupees spent.",
        "A household counts as poor when its consumption falls below the World Bank line of four dollars twenty a day, adjusted for prices.",
        "Each result is the average of thirty runs with different weather."]),
    dict(kind='hbars', head='Poverty-years avoided per ₹10 lakh', fmt='{:.1f}', bars=[
        ('Cash transfer to poor households', R['dbt']['py_per_10lakh'], 1, True),
        ('PM-KISAN', R['pk']['py_per_10lakh'], 2, False),
        ('Crop insurance (PMFBY)', R['pmfby']['py_per_10lakh'], 3, False),
        ('Fertiliser subsidy', R['fert']['py_per_10lakh'], 3, False)], beats=[
        "Here is the result.",
        "The cash transfer to poor households avoided about five and a half years of poverty for every ten lakh rupees.",
        "PM Kisan avoided about two.",
        "Crop insurance avoided a little over one, and the fertiliser subsidy about one.",
        "The order of the transfer, PM Kisan and the fertiliser subsidy held in every sensitivity test we ran."]),
    dict(kind='paired', head='What each scheme costs, and what it achieves',
         left='Cost per household per year', right='Fall in poverty by year 20 (points)', rows=[
        ('Fertiliser subsidy', R['fert']['cost_per_hh_yr']*1000, R['fert']['hc42_y20_drop'], 1),
        ('PM-KISAN', R['pk']['cost_per_hh_yr']*1000, R['pk']['hc42_y20_drop'], 2),
        ('Cash transfer', R['dbt']['cost_per_hh_yr']*1000, R['dbt']['hc42_y20_drop'], 3),
        ('Crop insurance', R['pmfby']['cost_per_hh_yr']*1000, R['pmfby']['hc42_y20_drop'], 4)], beats=[
        "The reason is targeting.",
        "The fertiliser subsidy is the most expensive, at about six thousand four hundred rupees per household each year. Most of it goes to larger farms, which are rarely poor.",
        "PM Kisan reaches every landholding farmer equally, but many poor households own no land at all.",
        "The transfer costs less than either, and lowers poverty the most, because it goes to those below the line.",
        "Crop insurance costs little in an average year, and helps mainly in bad ones."]),
    dict(kind='bullets', head='What the model leaves out', items=[
        ('Farmers do not use more fertiliser when it is cheaper', 1),
        ('Cash is spent, never invested in a cow or a shop', 1),
        ('Stronger links in real life would narrow the gap', 2)], beats=[
        "This is a simple model, and part of the ranking is built into it.",
        "Farmers here do not use more fertiliser when it is cheaper, so the subsidy cannot raise yields. And the cash transfer is spent, never invested in a cow or a small shop.",
        "If those links are strong in real life, the gap between the schemes would narrow."]),
    dict(kind='close', tag='Change the amounts, switch schemes on and off, and tell us what it gets wrong.', beats=[
        "The model is open on our dashboard. You can change the amounts, switch schemes on and off, and see what happens.",
        "Try it out, and tell us what it gets wrong."]),
]))

# ------------------------------------------------------------------ 2. Climate shocks
yrs20 = list(range(1, 21))
STORIES.append(dict(slug='2_when_the_monsoon_fails', title='When the monsoon fails', scenes=[
    dict(kind='title', title='When the monsoon fails', sub='What one bad year does to a rural economy', beats=[
        "India has had twenty two monsoon droughts since nineteen hundred and one.",
        "For a farming household, one bad year can undo several good ones. We used our simulation to see how."]),
    dict(kind='timeline', head='One nationwide shock in year 10', chips=['15%', '30%', '50%'], beats=[
        "In the model, ten thousand rural households live through twenty years.",
        "We switched off ordinary weather, and placed a single nationwide shock in year ten.",
        "We tried three sizes, where harvests fall by fifteen, thirty or fifty percent.",
        "The current schemes, PM Kisan, the fertiliser subsidy and crop insurance, stay in place throughout."]),
    dict(kind='lines', head='Households below the poverty line (%)', x=yrs20, ymax=60, yfmt='{:.0f}%', mark=10,
         series=[('No shock', R['noclim20']['hc42'], 0, 'grey'),
                 ('15% loss', R['ev15']['hc42'], 1, 'c3'),
                 ('30% loss', R['ev30']['hc42'], 2, 'c2'),
                 ('50% loss', R['ev50']['hc42'], 3, 'c1')], beats=[
        "Without a shock, the share of households below the poverty line falls slowly, to about seventeen percent by year ten.",
        "A fifteen percent loss pushes it up by nine points.",
        "A thirty percent loss adds eighteen.",
        "When half the harvest is lost, poverty jumps by thirty nine points. More than half of all households fall below the line that year.",
        "The harm grows faster than the loss. A fifty percent loss does four times the damage of a fifteen percent one, not three.",
        "Poverty falls back as the next harvests come in, but it takes about five years to return to where it would have been."]),
    dict(kind='lines', head='Farm households in debt (%)', x=yrs20, ymax=100, yfmt='{:.0f}%', mark=10,
         series=[('No shock', R['noclim20']['indebted_farm'], 0, 'grey'),
                 ('30% loss', R['ev30']['indebted_farm'], 2, 'c2'),
                 ('50% loss', R['ev50']['indebted_farm'], 2, 'c1')],
         note=(3, 'Average farm debt: ₹73,000 → ₹1,47,000'), beats=[
        "The shock passes quickly in the poverty numbers. It stays much longer in debt.",
        "Before the shock, a little over a third of farm households are in debt.",
        "After a fifty percent loss, almost all of them are. A year later, nearly nine in ten still are.",
        "Average farm debt doubles, from about seventy three thousand rupees to one lakh forty seven thousand.",
        "That debt is paid back from later harvests, which leaves less to spend for years afterwards."]),
    dict(kind='groupbars', head='Poverty in the shock year (%)', fmt='{:.0f}%',
         groups=[('15% loss', R['ev15_nopol']['hc42'][9], R['ev15']['hc42'][9]),
                 ('30% loss', R['ev30_nopol']['hc42'][9], R['ev30']['hc42'][9]),
                 ('50% loss', R['ev50_nopol']['hc42'][9], R['ev50']['hc42'][9])],
         legend=('No schemes', 'Current schemes'), beats=[
        "So how much do the current schemes help?",
        "Against a fifteen percent loss, they cut the jump in poverty by about two points. Against a fifty percent loss, by four.",
        "None of them, as designed, absorbs a large shock. PM Kisan pays the same in a good year and a bad one. Crop insurance covers only part of the loss, and only where yields fall below a threshold."]),
    dict(kind='lines', head='Households below the poverty line (%), 50 years', x=list(range(1, 51)), ymax=40, yfmt='{:.0f}%',
         series=[('Today\'s climate', R['sq50']['hc42'], 1, 'grey'),
                 ('Droughts twice as often, 50% more severe', R['ext']['hc42'], 1, 'c1')],
         note=(3, 'Farms given up over 50 years: 390 → 470'), beats=[
        "Climate change may bring droughts more often, and harder.",
        "We ran the full fifty years again, with droughts twice as frequent and fifty percent more severe.",
        "Poverty still falls over time, but more slowly. By year twenty it stands at fifteen percent instead of twelve.",
        "And about eighty more farm households give up their land over the fifty years."]),
    dict(kind='bullets', head='Two cautions', items=[
        ('No public distribution system, buffer stocks or procurement', 1),
        ('So price spikes are larger than in reality: treat these as upper bounds', 1),
        ('Every shock here hits the whole country at once', 2)], beats=[
        "Two cautions.",
        "The model has no public distribution system, no buffer stocks and no government procurement, so food prices spike more than they would in reality. Treat these jumps as an upper bound.",
        "And every shock here hits the whole country at once. Real droughts are uneven, and some regions escape."]),
    dict(kind='close', tag='Change the size of the shock and the schemes, and tell us what you find.', beats=[
        "What would make a household resilient to a year like this? Savings, insurance that pays quickly, or credit that does not trap them?",
        "You can test these ideas on our dashboard. Tell us what you find."]),
]))

# ------------------------------------------------------------------ 3. Debt and the middleman
sq = R['sq50']; fc = sq['f_cons'][0]
STORIES.append(dict(slug='3_debt_and_the_middleman', title='Debt and the middleman', scenes=[
    dict(kind='title', title='Debt and the middleman', sub='Where the farmer\'s rupee goes', beats=[
        "When you pay a hundred rupees for food, how much of it reaches the farmer who grew it?",
        "And how much of what the farmer earns is left, once the moneylender has been paid?"]),
    dict(kind='stacked', head='Of every ₹100 a consumer spends on food', segs=[
        ('Farmer', sq['f_farm'][0]/fc*100, 0, 'c1'),
        ('Trader', sq['f_trader'][0]/fc*100, 1, 'amber'),
        ('Processing, transport, retail', 100-round(sq['f_farm'][0]/fc*100)-round(sq['f_trader'][0]/fc*100), 1, 'grey')],
        note=(2, 'RBI: farmers get 33–37% for tomato, onion, potato; about 70% for milk'), beats=[
        "In our simulation of India's rural economy, the farmer receives about forty eight rupees of every hundred.",
        "Traders keep about fifteen. Processing, transport and retail take the remaining thirty seven.",
        "Real figures vary widely by crop. The Reserve Bank found that farmers get about a third of what consumers pay for tomatoes, onions and potatoes, and about seventy percent for milk."]),
    dict(kind='facts', head='What sets the trader\'s share', facts=[
        ('3', 'buyers a farmer can sell to, on average', 1), ('7 in 10', 'farmers do not know the wholesale price', 2)], beats=[
        "Two things decide the trader's share.",
        "The first is competition. A farmer in the model can sell to three buyers on average. With only one buyer, the trader's margin can reach thirty eight percent.",
        "The second is information. Seven in ten farmers do not know the price in the wholesale market, so they cannot tell a fair offer from a poor one. A field study with potato farmers in West Bengal found the same pattern."]),
    dict(kind='hbars', head='Farmer\'s share of the consumer rupee (₹ of 100)', fmt='{:.0f}', xmax=60, bars=[
        ('As today', R['sq50']['farmer_share'][0], 0, False),
        ('8 in 10 farmers know the price', R['info80']['farmer_share'][0], 1, False),
        ('Twice as many buyers (6)', R['buyers6']['farmer_share'][0], 2, True),
        ('Both', R['info_buyers']['farmer_share'][0], 3, True)], beats=[
        "We tested both.",
        "When eight in ten farmers know the wholesale price, their share rises by only one rupee.",
        "Doubling the number of buyers to six raises it by four rupees, and lowers poverty among farm households by almost two points.",
        "Information helps most when a farmer has somewhere else to sell."]),
    dict(kind='hbars', head='Moneylenders\' share of farm borrowing', fmt='{:.0f}%', xmax=100, bars=[
        ('Share of debt', 100-sq['inst_share'][0] if 'inst_share' in sq else 32, 1, False),
        ('Share of interest paid', sq['f_int_inf'][0]/(sq['f_int_inf'][0]+sq['f_int_inst'][0])*100, 2, True)],
        note=(2, 'Real interest: moneylenders 18.5%, banks 8.5%'), beats=[
        "Then there is debt.",
        "Six in ten farm households in the model start with a loan, a little more than the half reported by the national survey of 2019. Moneylenders hold about a third of that debt.",
        "But because they charge more than twice the interest of banks, they collect more than half of all interest paid."]),
    dict(kind='lines', head='Farm households that gave up their land (cumulative)', x=list(range(1, 51)), ymax=400, yfmt='{:.0f}',
         series=[('As today', R['sq50']['exits'], 1, 'grey'), ('More borrowing from banks', R['cheapcredit']['exits'], 2, 'c1')], beats=[
        "So we moved most borrowing to banks and cooperatives, at their lower rates.",
        "Interest paid to moneylenders fell by about three quarters. Poverty barely moved.",
        "But the number of farm households that sold their land over fifty years fell from about three hundred and ninety to two hundred and twenty, almost by half.",
        "The rule for when a household gives up its land is our own assumption, so treat the size of this effect with care."]),
    dict(kind='statement', head='What the model shows', lines=[
        ('The middleman costs farmers income.', 'mid', 0), ('The moneylender costs them land.', 'mid', 0),
        ('Not yet modelled: searching for buyers, switching crops, learning from past seasons', 'small', 1)], beats=[
        "In this model, the middleman's margin costs farmers income, and the moneylender costs them land.",
        "It is still simple. Farmers here cannot search for better buyers, switch crops or learn from past seasons. Each of these can be added and tested."]),
    dict(kind='close', tag='Change the numbers, and tell us how the model can be improved.', beats=[
        "Explore the model on our dashboard, change the numbers, and let us know how it can be improved."]),
]))
