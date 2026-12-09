"""Build the shared nav (with the Solutions dropdown) and the Who / What / When pages.

Run from the site folder:  python tools/build_pages.py
Rewrites the <header> of every page and regenerates who.html, what.html, when.html.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---- Keywords: one source for the dropdown and the pages ----------------------
def P(a, name, q, summary, build, validate, refresh, isnot, extra=""):
    return dict(a=a, name=name, q=q, summary=summary, build=build, validate=validate, refresh=refresh, isnot=isnot, extra=extra)



TOPICS = [
    {
        "file": "who.html", "q": "Who", "title": "Targeting",
        "h1": "Who receives assistance",
        "lead": "Five AI products: households, areas and communities first; then where assistance has the most impact; then who will be in need next. Every model is validated before it is used.",
        "items": [
            P("data-driven", "Data-driven targeting", "Which households, and how vulnerable?",
              "Proxy means tests, profiling and scorecards trained with frontier models on the largest ensemble of crisis-setting microdata.",
              ["Train proxy means tests, profiling and scorecards with frontier models", "Keep the questionnaire short and cheap to collect"],
              ["Develop and test models to minimize inclusion and exclusion errors, on held-out data and new settings"],
              ["Retrain as new data arrive, so models do not go stale"],
              "Not a black box: the variables and errors of every model are reported."),
            P("geo", "Geo-targeting", "Where are people in need, how many, and what share should we cover?",
              "Satellite and geospatial maps estimate need in each small area. We calibrate them with household microdata and set the share of each area to cover, the optimal saturation, given the budget.",
              ["Map need from satellite imagery and geospatial data, at small-area level", "Calibrate the maps with our household microdata, where maps are weakest: poor rural areas", "Set the optimal saturation: the share of households to cover in each area"],
              ["Test against unique census-type data that covers every household", "Measure the targeting errors of existing maps and methods, and the gap we close"],
              ["Re-estimate as new imagery and new survey rounds arrive"],
              "Not a replacement for household targeting within an area: it decides where, and how much of each area."),
            P("community", "Simulated community targeting", "Whom would the community choose?",
              "AI agents reproduce how a community committee ranks households, so local knowledge can scale and be tested before it reaches the field.",
              ["Learn from transcripts and rankings of real community targeting sessions", "Simulate committees with AI agents grounded in household data"],
              ["Benchmark the simulated rankings against real committees from our DRC targeting trial"],
              ["Update the agents as new sessions are recorded"],
              "Not a substitute for communities: it helps test and scale their choices."),
            P("impact", "Impact-based targeting", "Who will be hit hardest, who gains most, and who can graduate?",
              "Target where assistance changes the most, not only where need is highest.",
              ["Shocks: the heterogeneous effects of droughts, conflict and price spikes across settings", "Programs: heterogeneous treatment effects from impact evaluations", "Graduation: when more assistance adds little for a household, so it can graduate and the budget can move"],
              ["Test predicted effects against held-out evaluations and settings"],
              ["Add each new impact evaluation to the models"],
              "Not a promise of impact for any single household: it ranks expected gains."),
            P("forward", "Forward-looking targeting", "Who will be in need next, before the shock hits?",
              "High-frequency data track dynamic vulnerability, as households move into and out of need, to target anticipatory action.",
              ["Track households moving into and out of need with high-frequency data", "Predict who will fall into need, to act early"],
              ["Built and tested on publicly available high-frequency data", "Tested again on unique high-frequency household data from our own programs"],
              ["Update as each new round of high-frequency data arrives"],
              "Not a forecast of shocks: it forecasts which households will be in need."),
        ],
        "evidence": [("evidence.html#drc-targeting", "DRC targeting trial"), ("evidence.html#lebanon", "Lebanon scale-down trial")],
    },
    {
        "file": "what.html", "q": "What", "title": "Transfer design",
        "h1": "How much should they receive, and what?",
        "lead": "How much each household gets, in what form, and what people value, tested before a pilot.",
        "items": [
            P("size", "Transfer size", "How much should each household receive?",
              "Built on the vulnerability tiers: transfer values set from better estimates of each household's actual gap in needs.",
              ["Start from vulnerability tiers: how severe the need is", "Estimate each household's actual gap to a minimum basket of needs with our microdata, not one average per tier", "Account for the propensity to consume: how much of each extra dollar goes to food and basic needs, by tier", "Set a value per tier and household size, with economies of scale, that closes the gap"],
              ["Test estimated gaps against observed consumption", "Test values against impact evaluations, including our DRC transfer-value trial"],
              ["Update tiers and values as outcomes change"],
              "Not one value for everyone: it follows the tier and the estimated gap."),
            P("modality", "Modality", "Cash, vouchers or in-kind, and how to deliver it?",
              "Geospatial market analysis shows where cash can be absorbed; simulated respondents show which modality and channel households prefer.",
              ["Map markets: imagery of informal markets, mobility data and road access", "Check capacity: price series and trader data test whether markets can absorb cash", "Simulate preferences: simulated respondents test which modality and channel households prefer, and how they would use it", "Choose by area: cash, vouchers or in-kind, and the delivery channel"],
              ["Test against trials that compared modalities, including our DRC cash versus in-kind trial", "Compare simulated preferences with our choice experiments"],
              ["Monitor prices after transfers start, and update as markets change"],
              "Not a fixed rule: the best modality differs by place, over time and with what people prefer."),
            P("preferences", "Simulated respondents", "What do people value, and how will they respond?",
              "AI agents grounded in household survey data, used to pressure-test policy and intervention designs before a pilot.",
              ["Ground agents in household survey data, such as the World Bank's LSMS, and our choice experiments", "Pressure-test designs: transfer size, modality and channel, recipient and timing", "Build on Stanford's generative agents and recent work fine-tuning language models to predict behavior in social science experiments"],
              ["Check whether agents predict survey responses they have not seen", "Compare against our choice experiments in DRC and Afghanistan"],
              ["Re-ground the agents as new survey rounds arrive"],
              "Not causal evidence: it screens designs before a pilot, it does not replace one."),
        ],
        "evidence": [("evidence.html#drc-transfer-value", "DRC transfer value"), ("evidence.html#dce-drc-afg", "Preferences in DRC and Afghanistan"), ("evidence.html#dce-gender", "Intra-household preferences")],
    },
    {
        "file": "when.html", "q": "When", "title": "Timing",
        "h1": "When should it arrive, and for how long?",
        "lead": "When support starts and changes, how often it comes and how it ends.",
        "items": [
            P("timing", "Timing", "When should assistance start, and when should it change?",
              "We trigger on outcomes, nutrition and food insecurity, not on shocks, using high-frequency outcome data we already hold.",
              ["Monitor nutrition and food insecurity with high-frequency data", "Forecast where, and for whom, outcomes will deteriorate", "Start or scale up when predicted outcomes cross a threshold"],
              ["Test forecasts against outcomes observed later"],
              ["Move households between tiers and update transfer values as outcomes change"],
              "Not a shock trigger: it acts on the outcomes people experience."),
            P("frequency", "Frequency", "How often?",
              "Monthly, lump-sum or seasonal transfers, matched to needs and to how households use them.",
              ["Use evidence on monthly, lump-sum and seasonal transfers", "Match the schedule to the lean season and household needs"],
              ["Test against impact evaluations that compared schedules"],
              ["Adjust as seasons and needs change"],
              "Not one schedule for every setting."),
            P("duration", "Duration and exit", "How long, and how does it end?",
              "Impact-evaluation estimates model how impacts decay and phase out, and set how long support lasts and how it ends.",
              ["Pool impact estimates over time from impact evaluations", "Train models of how impacts decay and phase out", "Set the duration and the exit, with notice"],
              ["Test against evaluations that followed households after support ended, including our Lebanon scale-down trial"],
              ["Add new follow-up rounds as they arrive"],
              "Not an abrupt cut: exits are planned and announced."),
        ],
        "evidence": [("evidence.html#lebanon", "Lebanon scale-down trial"), ("evidence.html#dce-gender", "Lean-season preferences")],
    },
]


def header(current):
    cols = []
    for t in TOPICS:
        links = "\n".join(
            f'            <li><a href="{t["file"]}#{a}">{name}</a></li>' for a, name in ((i["a"], i["name"]) for i in t["items"]))
        cols.append(f'''          <div>
            <p class="dd-q"><a href="{t["file"]}">{t["q"]} · {t["title"]}</a></p>
            <ul>
{links}
            </ul>
          </div>''')
    sol_cur = ' aria-current="page"' if current in {t["file"] for t in TOPICS} else ""
    ev_cur = ' aria-current="page"' if current == "evidence.html" else ""
    cur = lambda f: ' aria-current="page"' if current == f else ""
    return f'''<header class="nav">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="brand/logo-v4.png" alt="" width="48" height="48">OptimAid</a>
    <button type="button" class="menu-btn" aria-expanded="false" aria-controls="main-nav" aria-label="Menu"><span></span></button>
    <nav class="nav-links" id="main-nav" aria-label="Main">
      <div class="dd">
        <button type="button" class="dd-btn" aria-expanded="false" aria-controls="dd-solutions"{sol_cur}>Solutions <span aria-hidden="true">▾</span></button>
        <div class="dd-panel" id="dd-solutions">
          <p class="dd-title">AI for optimizing humanitarian assistance</p>
          <div class="dd-cols">
{chr(10).join(cols)}
          </div>
        </div>
      </div>
      <a href="data.html"{cur("data.html")}>Our data</a>
      <a href="models.html"{cur("models.html")}>Frontier models</a>
      <a href="evidence.html"{ev_cur}>Evidence</a>
      <a href="why.html"{cur("why.html")}>Why us</a>
    </nav>
  </div>
</header>'''


DD_SCRIPT = '''<script>
(function () {
  const btn = document.querySelector('.dd-btn'), dd = btn.parentElement;
  const set = open => { dd.classList.toggle('open', open); btn.setAttribute('aria-expanded', open); };
  btn.addEventListener('click', e => { e.stopPropagation(); set(!dd.classList.contains('open')); });
  document.addEventListener('click', e => { if (!dd.contains(e.target)) set(false); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') { set(false); btn.focus(); } });
  const nav = document.querySelector('.nav'), mb = document.querySelector('.menu-btn');
  if (!mb) return;
  const menu = open => { nav.classList.toggle('menu-open', open); mb.setAttribute('aria-expanded', open); };
  mb.addEventListener('click', e => { e.stopPropagation(); menu(!nav.classList.contains('menu-open')); });
  nav.querySelectorAll('.nav-links a').forEach(a => a.addEventListener('click', () => { menu(false); set(false); }));
  document.addEventListener('click', e => { if (!nav.contains(e.target)) menu(false); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') menu(false); });
})();
</script>'''


def lis(xs):
    return "\n".join(f"            <li>{x}</li>" for x in xs)


def page(t):
    cards = "\n".join(f'''    <article class="product" id="{p["a"]}">
      <div class="ptop">
        <p class="pidx">{i:02d}</p>
        <div>
          <h2>{p["name"]}</h2>
          <p class="pq">{p["q"]}</p>
          <p class="psum">{p["summary"]}</p>
        </div>
      </div>
      <div class="pgrid">
        <div class="pbox"><h3>How it is built</h3>
          <ol>
{lis(p["build"])}
          </ol></div>
        <div class="pbox"><h3>How it is validated</h3>
          <ul>
{lis(p["validate"])}
          </ul></div>
        <div class="pbox"><h3>How it stays current</h3>
          <ul>
{lis(p["refresh"])}
          </ul></div>
      </div>
      <p class="pnot"><b>What it is not.</b> {p["isnot"]}</p>{p["extra"]}
    </article>''' for i, p in enumerate(t["items"], 1))
    ev = " · ".join(f'<a href="{h}">{n}</a>' for h, n in t["evidence"])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>OptimAid · {t["q"]}: {t["title"]}</title>
<meta name="description" content="{t["lead"]}">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>

{header(t["file"])}

<main id="main">
<div class="wrap">
  <div class="page-head">
    <p class="eyebrow">{t["q"]} · {t["title"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <div class="principles"><span>Validation comes first</span><span>Built on crisis-setting microdata</span><span>Tested before it is used</span></div>
  </div>
  <div class="products">
{cards}
  </div>
  <p class="topic-ev">Evidence: {ev}</p>
</div>
</main>

<footer>
  <div class="wrap">
    <span>© <span id="year"></span> OptimAid</span>
  </div>
</footer>

<script>document.getElementById('year').textContent = new Date().getFullYear();</script>
{DD_SCRIPT}
</body>
</html>
'''


FOUNDERS = """
      <div class="founders">
        <div class="founder"><img class="photo" src="brand/tilman.jpg" alt="Tilman Brück" width="72" height="72"><div><p class="fr">Co-founder</p><h3>Tilman Brück</h3><p>Professor of Economic Development and Food Security at Humboldt-University of Berlin and director of the Zero Hunger Lab. Founder and director of ISDC, the International Security and Development Center. He has led many impact evaluations in conflict-affected and humanitarian settings, co-founded the Households in Conflict Network, and advises FAO, IFAD and WFP. DPhil in economics, University of Oxford.</p></div></div>
        <div class="founder"><img class="photo" src="brand/jonathan.jpg" alt="Jonathan García Fuentes" width="72" height="72"><div><p class="fr">Co-founder</p><h3>Jonathan García Fuentes</h3><p>Development economist working on food security, conflict and humanitarian food assistance. Ph.D. researcher at Humboldt-University of Berlin, Research Fellow at the Zero Hunger Lab, and affiliated researcher at ISDC and CIDER, Cornell University. Before his Ph.D., he worked for the World Food Programme in Nicaragua, Mozambique and Sudan, and in its regional offices in Panama and Johannesburg.</p></div></div>
      </div>"""


# ---- Standalone pages: Our data, Frontier models, Why us ----------------------
def block(idx, name, q, summary, boxes, note="", extra=""):
    bx = "\n".join(f'        <div class="pbox"><h3>{h}</h3>\n          <ul>\n{lis(items)}\n          </ul></div>' for h, items in boxes)
    nt = f'\n      <p class="pnot">{note}</p>' if note else ""
    return f"""    <article class="product">
      <div class="ptop">
        <p class="pidx">{idx}</p>
        <div>
          <h2>{name}</h2>
          <p class="pq">{q}</p>
          <p class="psum">{summary}</p>
        </div>
      </div>
      <div class="pgrid">
{bx}
      </div>{extra}{nt}
    </article>"""


PAGES = [
    {"file": "data.html", "eyebrow": "Our data", "title": "Our data",
     "h1": "The largest collection of microdata from crisis settings",
     "lead": "Every model is built on one harmonized repository of household and outcome data from humanitarian and fragile settings, combined with geospatial and public data.",
     "blocks": [
        ("01", "Household microdata", "Who households are, and what they need.",
         "Surveys from our partners and from impact evaluations run with WFP, FAO, IFAD and the World Bank, plus free public surveys such as the World Bank's LSMS.",
         [("What is in it", ["Household surveys and program registries", "Impact-evaluation data, before and after assistance", "Choice experiments on what people value"]),
          ("Where it comes from", ["Our partners' programs", "Our own studies", "Free public sources"]),
          ("Why it matters", ["Models are trained where they will be used: in crisis settings, not only in stable ones"])]),
        ("02", "High-frequency and outcome data", "How needs change, month by month.",
         "Repeated data on the outcomes themselves, nutrition and food insecurity, and on prices, weather and conflict.",
         [("What is in it", ["Nutrition and food-insecurity outcomes", "Prices, weather and conflict events", "Phone surveys and phone metadata"]),
          ("What it enables", ["Forward-looking targeting", "Outcome-based timing", "Updating tiers and transfer values"]),
          ("Tested on", ["Public high-frequency data, and unique high-frequency household data from our own programs"])]),
        ("03", "Geospatial data", "Where people in need are.",
         "Satellite imagery and geospatial layers, calibrated with our household data where maps are weakest.",
         [("What is in it", ["Satellite imagery and night lights", "Roads, markets and access", "Population and settlement maps"]),
          ("What it enables", ["Geo-targeting and optimal saturation", "Market analysis for modality"]),
          ("Validated with", ["Unique census-type data that covers every household"])]),
        ("04", "One harmonized repository", "Built once, used by every model.",
         "Data are cleaned, harmonized and documented in one place, and handled securely.",
         [("How it is built", ["Common definitions across surveys and countries", "Linked household, area and outcome data"]),
          ("How it is protected", ["Secure, access-controlled storage", "Personal data minimized and anonymized"]),
          ("How it stays current", ["New survey rounds and evaluations are added as they arrive"])]),
     ]},
    {"file": "models.html", "eyebrow": "Frontier models", "title": "Frontier models",
     "h1": "Frontier models, for prediction and for evaluation",
     "lead": "We use frontier machine learning and AI to predict, simulate and optimize, and rigorous evaluation to test whether it works. Validation comes first.",
     "blocks": [
        ("01", "Prediction", "Who needs assistance, how much, and when?",
         "Machine-learning models predict vulnerability, gaps in needs and future outcomes.",
         [("Used for", ["Data-driven and geo-targeting", "Gap estimates for transfer size", "Forecasts of nutrition and food insecurity"]),
          ("How it is validated", ["Tested on held-out households, areas and countries", "Inclusion and exclusion errors reported"]),
          ("Built on", ["Frontier machine learning, trained on crisis-setting microdata"])]),
        ("02", "Simulation", "How would people, communities and budgets respond?",
         "AI agents grounded in household survey data simulate respondents and community committees. Welfare and cost simulations, trained on our impact and costing data, project what each allocation would achieve and what it would cost.",
         [("Used for", ["Simulated community targeting", "Simulated respondents to pressure-test designs", "Welfare and cost of alternative allocations, for budget optimization"]),
          ("How it is validated", ["Agents must predict responses they have not seen", "Benchmarked against real committees and choice experiments"]),
          ("Built on", ["Generative agents and language models fine-tuned to predict behavior", "Impact evaluations and programme costing data"])],
         "<b>What it is not.</b> Causal evidence: simulation screens designs before a pilot, it does not replace one."),
        ("03", "Causal learning", "Where does assistance change the most?",
         "Heterogeneous treatment effects from impact evaluations show who gains most, how impacts fade, and when households can graduate.",
         [("Used for", ["Impact-based targeting and graduation", "Duration and exit", "Transfer values"]),
          ("How it is validated", ["Predicted effects tested against held-out evaluations and settings"]),
          ("Built on", ["Impact evaluations run with WFP, FAO, IFAD and the World Bank"])]),
        ("04", "Optimization", "What is the best decision for one budget?",
         "The models are combined to choose who, what and when jointly, within a single budget.",
         [("Used for", ["The country decision system: from early warning to action"]),
          ("How it is validated", ["Recommendations compared with current practice before use"]),
          ("Who decides", ["Decision makers retain control; the system recommends"])]),
     ]},
    {"file": "why.html", "eyebrow": "Why us", "title": "Why us",
     "h1": "Data, expertise and methods, combined in one place",
     "lead": "Three advantages that compound: together they let us design, target and test assistance faster and at lower cost, so savings reach more people.",
     "blocks": [
        ("01", "The largest collection of crisis-setting microdata", "Data no one else has, in one place.",
         "Most models used to target and design assistance are trained on data from stable countries, or on a single survey. Ours learn from household data collected inside crises, before and after assistance, across programs and countries, and harmonized so it can be pooled.",
         [("What makes it unique", ["Collected where assistance happens: in conflict, displacement and climate shocks",
                                    "Impact-evaluation data from before and after assistance, so models learn what works and not only who is poor",
                                    "Choice experiments on what recipients themselves value",
                                    "Partner and own-study data that is not publicly available, combined with free public surveys"]),
          ("Why it matters", ["Models are trained in the settings where they will be used",
                              "Predictions can be checked against measured outcomes, not assumptions",
                              "Hard to replicate: it took years of field studies and partnerships to build"]),
          ("See", ['<a href="data.html">Our data</a>'])]),
        ("02", "World-class expertise", "Years in the field.",
         "Food security, conflict, and the design and targeting of humanitarian assistance, from impact evaluations run with WFP, FAO, IFAD and the World Bank.",
         [("See", ['<a href="evidence.html">Evidence</a>'])], "", FOUNDERS),
        ("03", "Frontier methods, for prediction and evaluation", "Every recommendation is tested.",
         "Models that predict who needs what, and rigorous evaluation that tests whether it worked.",
         [("See", ['<a href="models.html">Frontier models</a>'])]),
     ]},
]


def simple_page(pg):
    body = "\n".join(block(*b) for b in pg["blocks"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>OptimAid · {pg["title"]}</title>
<meta name="description" content="{pg["lead"]}">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>

{header(pg["file"])}

<main id="main">
<div class="wrap">
  <div class="page-head">
    <p class="eyebrow">{pg["eyebrow"]}</p>
    <h1>{pg["h1"]}</h1>
    <p class="lead">{pg["lead"]}</p>
  </div>
  <div class="products">
{body}
  </div>
</div>
</main>

<footer>
  <div class="wrap">
    <span>© <span id="year"></span> OptimAid</span>
  </div>
</footer>

<script>document.getElementById('year').textContent = new Date().getFullYear();</script>
{DD_SCRIPT}
</body>
</html>
"""


def main():
    for t in TOPICS:
        (ROOT / t["file"]).write_text(page(t), encoding="utf-8")
    for pg in PAGES:
        (ROOT / pg["file"]).write_text(simple_page(pg), encoding="utf-8")
    for f in ROOT.glob("*.html"):  # favicon on every page
        t = f.read_text(encoding="utf-8")
        if 'rel="icon"' not in t:
            f.write_text(t.replace('<link rel="stylesheet" href="styles.css">', '<link rel="icon" type="image/png" href="brand/favicon-v4.png">\n<link rel="stylesheet" href="styles.css">', 1), encoding="utf-8")
    for name in ("index.html", "evidence.html"):
        p = ROOT / name
        s = p.read_text(encoding="utf-8")
        s = re.sub(r'<header class="nav">.*?</header>', lambda m: header(name), s, count=1, flags=re.S)
        if "dd-btn" not in s.split("</header>", 1)[1]:  # add dropdown script once
            s = s.replace("</body>", DD_SCRIPT + "\n</body>", 1)
        p.write_text(s, encoding="utf-8")
    # page text lives in content/*.md (see tools/site_text.py); it overrides the text above
    import site_text
    site_text.apply()
    # cache-bust the stylesheet so visitors get new styles right after a push
    import hashlib
    v = hashlib.sha1((ROOT / "styles.css").read_bytes()).hexdigest()[:8]
    for f in ROOT.glob("*.html"):
        t = f.read_text(encoding="utf-8")
        t2 = re.sub(r'href="styles\.css(\?v=[0-9a-f]+)?"', f'href="styles.css?v={v}"', t)
        if t2 != t:
            f.write_text(t2, encoding="utf-8")


if __name__ == "__main__":
    main()
