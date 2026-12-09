# who.html

<!-- Edit the text under each marker; keep the markers. **bold**, *italic* and [text](link) work. Then run: python tools/build_pages.py -->

<!-- @title -->
OptimAid · Who: Targeting

<!-- @description -->
Five AI products: households, areas and communities first; then where assistance has the most impact; then who will be in need next. Every model is validated before it is used.

<!-- @1 p -->
Who · Targeting


<!-- @2 h1 -->
Who receives assistance

<!-- @3 p -->
Five AI products: households, areas and communities first; then where assistance has the most impact; then who will be in need next. Every model is validated before it is used.

<!-- @4 div -->
<span>Validation comes first</span><span>Built on crisis-setting microdata</span><span>Tested before it is used</span>

<!-- @5 p -->
01


<!-- @6 h2 -->
Data-driven targeting

<!-- @7 p -->
Which households, and how vulnerable?

<!-- @8 p -->
Proxy means tests, profiling and scorecards trained with frontier models on the largest ensemble of crisis-setting microdata.

<!-- @9 h3 -->
How it is built

<!-- @10 li -->
Train proxy means tests, profiling and scorecards with frontier models

<!-- @11 li -->
Keep the questionnaire short and cheap to collect

<!-- @12 h3 -->
How it is validated

<!-- @13 li -->
Develop and test models to minimize inclusion and exclusion errors, on held-out data and new settings

<!-- @14 h3 -->
How it stays current

<!-- @15 li -->
Retrain as new data arrive, so models do not go stale

<!-- @16 p -->
<b>What it is not.</b> Not a black box: the variables and errors of every model are reported.

<!-- @17 p -->
02


<!-- @18 h2 -->
Geo-targeting

<!-- @19 p -->
Where are people in need, how many, and what share should we cover?

<!-- @20 p -->
Satellite and geospatial maps estimate need in each small area. We calibrate them with household microdata and set the share of each area to cover, the optimal saturation, given the budget.

<!-- @21 h3 -->
How it is built

<!-- @22 li -->
Map need from satellite imagery and geospatial data, at small-area level

<!-- @23 li -->
Calibrate the maps with our household microdata, where maps are weakest: poor rural areas

<!-- @24 li -->
Set the optimal saturation: the share of households to cover in each area

<!-- @25 h3 -->
How it is validated

<!-- @26 li -->
Test against unique census-type data that covers every household

<!-- @27 li -->
Measure the targeting errors of existing maps and methods, and the gap we close

<!-- @28 h3 -->
How it stays current

<!-- @29 li -->
Re-estimate as new imagery and new survey rounds arrive

<!-- @30 p -->
<b>What it is not.</b> Not a replacement for household targeting within an area: it decides where, and how much of each area.

<!-- @31 p -->
03


<!-- @32 h2 -->
Simulated community targeting

<!-- @33 p -->
Whom would the community choose?

<!-- @34 p -->
AI agents reproduce how a community committee ranks households, so local knowledge can scale and be tested before it reaches the field.

<!-- @35 h3 -->
How it is built

<!-- @36 li -->
Learn from transcripts and rankings of real community targeting sessions

<!-- @37 li -->
Simulate committees with AI agents grounded in household data

<!-- @38 h3 -->
How it is validated

<!-- @39 li -->
Benchmark the simulated rankings against real committees from our DRC targeting trial

<!-- @40 h3 -->
How it stays current

<!-- @41 li -->
Update the agents as new sessions are recorded

<!-- @42 p -->
<b>What it is not.</b> Not a substitute for communities: it helps test and scale their choices.

<!-- @43 p -->
04


<!-- @44 h2 -->
Impact-based targeting

<!-- @45 p -->
Who will be hit hardest, who gains most, and who can graduate?

<!-- @46 p -->
Target where assistance changes the most, not only where need is highest.

<!-- @47 h3 -->
How it is built

<!-- @48 li -->
Shocks: the heterogeneous effects of droughts, conflict and price spikes across settings

<!-- @49 li -->
Programs: heterogeneous treatment effects from impact evaluations

<!-- @50 li -->
Graduation: when more assistance adds little for a household, so it can graduate and the budget can move

<!-- @51 h3 -->
How it is validated

<!-- @52 li -->
Test predicted effects against held-out evaluations and settings

<!-- @53 h3 -->
How it stays current

<!-- @54 li -->
Add each new impact evaluation to the models

<!-- @55 p -->
<b>What it is not.</b> Not a promise of impact for any single household: it ranks expected gains.

<!-- @56 p -->
05


<!-- @57 h2 -->
Forward-looking targeting

<!-- @58 p -->
Who will be in need next, before the shock hits?

<!-- @59 p -->
High-frequency data track dynamic vulnerability, as households move into and out of need, to target anticipatory action.

<!-- @60 h3 -->
How it is built

<!-- @61 li -->
Track households moving into and out of need with high-frequency data

<!-- @62 li -->
Predict who will fall into need, to act early

<!-- @63 h3 -->
How it is validated

<!-- @64 li -->
Built and tested on publicly available high-frequency data

<!-- @65 li -->
Tested again on unique high-frequency household data from our own programs

<!-- @66 h3 -->
How it stays current

<!-- @67 li -->
Update as each new round of high-frequency data arrives

<!-- @68 p -->
<b>What it is not.</b> Not a forecast of shocks: it forecasts which households will be in need.

<!-- @69 p -->
Evidence: [DRC targeting trial](evidence.html#drc-targeting) · [Lebanon scale-down trial](evidence.html#lebanon)

<!-- @70 div -->
<span>© <span id="year"></span> OptimAid</span>
