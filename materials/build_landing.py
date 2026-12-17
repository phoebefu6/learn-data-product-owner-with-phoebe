#!/usr/bin/env python3
"""Write index.html for learn-data-product-owner-with-phoebe. Internal build script.

The knowledge-map data is serialised with json.dumps (never string interpolation).
Usage: python3 materials/build_landing.py
"""
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
G, Y, O, R = "#34D399", "#FBBF24", "#FB923C", "#F87171"

from pagelib import S
META = {
 "a1": ("🪪", G, "What changes when you answer for a result over time, and the one-page charter that says so.", ["Outcome, not output", "The edge of a module", "Decision rights"], "▶ Start here"),
 "a2": ("💡", G, "Where ideas come from, how to write them so they can be compared, and scoring ten without trusting the score too much.", ["Five idea sources", "Reach to effort", "When to ignore it"], None),
 "a3": ("🔎", Y, "Five interviews and one usage table: what people say, what they do, and one problem statement that uses both.", ["What people do", "Five interviews", "Problem statement"], None),
 "a4": ("📝", Y, "Stories from several roles on one map, a first slice that works end to end, and what done means.", ["Story map", "The first slice", "It is done when"], None),
 "a5": ("🧭", Y, "Follow one person through your module and the ones beside it. Most of the trouble sits at the handovers.", ["One person, one goal", "Handovers", "Moments to fix"], None),
 "a6": ("📐", O, "The edge, what comes in, what goes out, and the promise between them, readable by an engineer and a client.", ["Inputs and outputs", "The contract", "When it fails"], None),
 "a7": ("🎛️", O, "Fixed, setting, add-on or decline. Test your choices on 12 clients and 6 you have not met.", ["Four answers", "Settings multiply", "Overfitting clients"], "the main exercise"),
 "a8": ("🖥️", O, "Three screens, each with its empty, loading, error and no-permission versions, tested with real people.", ["One job per screen", "The other states", "Test with five"], None),
 "a9": ("🔁", O, "Discovery, alpha, beta, release, retire: what each stage must prove, and who can say stop.", ["Five stages", "Gates", "Version numbers"], None),
 "a10": ("📈", R, "A weekly look at use, trust and support, then Gate 1: present your module to a review panel.", ["The scorecard", "Actionable alerts", "Gate 1 review"], "Gate 1"),
 "b1": ("🧩", Y, "What is core, what is optional, what must exist first, and which quiet module stops eight others.", ["The gaps", "Waves", "Core and add-on"], "▶ Start here"),
 "b2": ("🏗️", O, "The parts every module shares: keeping clients apart, sign-in, access, logs and measuring use.", ["Keeping clients apart", "Roles", "Measuring use"], None),
 "b3": ("🌏", Y, "Competitors, buyers and local gaps, ending in a one-page memo: enter, wait or decline.", ["Who else is there", "Buyers and users", "Enter, wait, decline"], None),
 "b4": ("👣", O, "What accounts do across twelve modules, and how much twelve accounts can really tell you.", ["Accounts, not users", "First value", "Small numbers"], None),
 "b5": ("🗃️", Y, "Twelve ideas, some from clients and some your own, compared fairly, including the one from the biggest client.", ["Requests and choices", "Cost of one client", "Reasons in public"], None),
 "b6": ("🗺️", O, "48 weeks of people, 115 weeks of ideas. Four ways to choose, and the plain-looking item that unlocks two others.", ["Real capacity", "Unlocking work", "Now, next, later"], None),
 "b7": ("📣", Y, "Put modules into packages, choose what you charge by, and write the launch page before the launch.", ["Packages", "What you charge by", "Launch kit"], None),
 "b8": ("🎓", Y, "Training for admins, users and champions, and how to tell whether anyone works differently afterwards.", ["Three learners", "Four kinds of help", "Changed behaviour"], None),
 "b9": ("🌗", O, "A decision for every module every year, what old modules cost, and how to retire one kindly.", ["Four decisions", "Cost per client", "Retire kindly"], None),
 "b10": ("🏁", R, "Gate 2: put the pack together, defend the roadmap, and defend one no to a big client.", ["The product pack", "Hard questions", "Gate 2 review"], "Gate 2"),
}
def rows(t):
    return [(S[c][0], META[c][0], S[c][1], META[c][1], META[c][2], META[c][3], META[c][4]) for c in S if c[0] == t]
LEADER, BUILDER = rows("a"), rows("b")
SHORT = {"a1": "Analyst to owner", "a2": "Idea pool", "a3": "Evidence", "a4": "Stories", "a5": "Journey", "a6": "One page", "a7": "Fit bench", "a8": "Three screens", "a9": "Life cycle", "a10": "Run it",
 "b1": "One product", "b2": "Blueprint", "b3": "New market", "b4": "Behaviour", "b5": "Product ideas", "b6": "Roadmap", "b7": "Launch", "b8": "Training", "b9": "Grow or retire", "b10": "Product board"}


def cards(rows, track):
    out = []
    for i, (f, icon, title, diff, blurb, _c, pill) in enumerate(rows):
        n = i + 1
        cnum = f"{track} session {n}"
        meta = f'\n        <span class="meta"><span class="pill amber">{html.escape(pill)}</span></span>' if pill else ""
        out.append(f'''      <a class="course-card" href="courses/{f}" style="--diff:{diff}">
        <span class="cicon">{icon}</span>
        <span class="cnum">{cnum}</span>
        <h3>{html.escape(title)}</h3>
        <p>{html.escape(blurb)}</p>{meta}
      </a>''')
    return "\n".join(out)


def mindmap():
    sessions = []
    for rows in (LEADER, BUILDER):
        for f, _i, _t, diff, _b, concepts, _p in rows:
            key = f.split("-")[0]
            sessions.append({"label": SHORT[key], "href": "courses/" + f, "color": diff,
                             "concepts": [{"label": c, "href": "courses/" + f} for c in concepts]})
    return {"title": "Data Product\nOwner", "centerColor": "#2C3178", "sessions": sessions}


def path(label, steps, note):
    parts = []
    for i, (code, f) in enumerate(steps):
        if i:
            parts.append('        <span class="parr">→</span>')
        parts.append(f'        <a class="pstep" href="courses/{f}">{code}</a>')
    return (f'      <div class="path"><b>{label}</b>\n' + "\n".join(parts) +
            f'\n        <span style="font-size:.82rem;color:var(--muted)">{note}</span>\n      </div>')


def main():
    donor_style = open(os.path.join(HERE, "landing-style.css")).read()
    L = {r[0].split("-")[0]: r[0] for r in LEADER}
    B = {r[0].split("-")[0]: r[0] for r in BUILDER}
    paths = "\n".join([
        path("📊 I am an analyst or data scientist", [("M1", L["a1"]), ("M2", L["a2"]), ("M3", L["a3"]), ("M4", L["a4"]), ("M5", L["a5"])], "then straight on to M10 and Gate 1"),
        path("🧱 I already own a module", [("M6", L["a6"]), ("M7", L["a7"]), ("M9", L["a9"]), ("M10", L["a10"]), ("P1", B["b1"])], "fill the gaps, pass Gate 1, move up"),
        path("🧩 I run the whole product", [("P1", B["b1"]), ("P3", B["b3"]), ("P5", B["b5"]), ("P6", B["b6"]), ("P10", B["b10"])], "map, market, pool, roadmap, board"),
    ])
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Twenty hands-on sessions that take data analysts and data scientists from owning one module to owning a whole data product: ideas, evidence, stories, journeys, architecture, reusable design, roadmap, launch, training and life cycle. Free, by Phoebe Fu.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Learn Ship It: Data Product Owner with Phoebe">
<meta property="og:description" content="From analyst to module owner to product owner. Pick one of twelve modules and take it from idea to running product.">
<meta property="og:url" content="https://phoebefu6.github.io/learn-data-product-owner-with-phoebe/">
<meta property="og:image" content="https://phoebefu6.github.io/learn-data-product-owner-with-phoebe/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Learn Ship It: Data Product Owner with Phoebe">
<meta name="twitter:description" content="Pick one of twelve modules and take it from idea to running product. Then learn to run all twelve as one.">
<meta name="twitter:image" content="https://phoebefu6.github.io/learn-data-product-owner-with-phoebe/assets/og-cover.png">
<!-- social:end -->
<title>Learn Ship It: Data Product Owner with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
<style>
{donor_style}</style>
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Let's Ship It End to End</div>
    <h1>Ship It: <span class="accent">Data Product Owner</span></h1>
    <p class="sub">For data analysts and data scientists ready to own something. Pick one of twelve modules of a data platform and take it from a first idea to a running product that many different companies can use. Then step up and learn to run all twelve as one product: the market, the roadmap, the launch, the training, and the hard no. No code needed. Every session ends with a document you can use at work.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="20">20</b><span>sessions, two tracks</span></div>
      <div class="stat"><b data-count="12">12</b><span>modules to choose from</span></div>
      <div class="stat"><b data-count="20">20</b><span>documents you keep</span></div>
      <div class="stat"><b data-count="2">2</b><span>review gates</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>

<main class="wrap">

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Module owner track 🧱 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· ten sessions, one module</span></h2>
      <p class="plede">Choose one module in session 1 and keep it. You find the idea, prove the need, write the stories, draw the design, make it fit many clients, and run it. Gate 1 is a review of your module.</p>
    </div>

    <div class="course-grid">
{cards(LEADER, "Module owner")}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Product owner track 🧩 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· ten sessions, the whole product</span></h2>
      <p class="plede">Now the question changes from "what is best for my module" to "what is best for the product". Gate 2 is a product board, where you defend a roadmap and one no to a big client.</p>
    </div>

    <div class="course-grid">
{cards(BUILDER, "Product owner")}
    </div>

    <div class="diff-legend">
      <span><i style="background:#34D399"></i>start here</span>
      <span><i style="background:#FBBF24"></i>foundations</span>
      <span><i style="background:#FB923C"></i>hands-on</span>
      <span><i style="background:#F87171"></i>review gate</span>
    </div>
  </section>

  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">M is the module owner track, P is the product owner track. Two sessions a week takes about ten weeks.</p>
{paths}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Twenty stamps across both tracks, and they live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is real here 🧾</h2>
      <p class="plede">The example company is made up, so the numbers can be shown in full. Here is what you can and cannot quote.</p>
    </div>
    <table class="clean">
      <tr><th>What you will see</th><th>Status</th></tr>
      <tr><td>Lanternworks, its clients, its modules and their costs</td><td>Constructed for teaching, and labelled on every page. Use your own numbers for real decisions</td></tr>
      <tr><td>Results of the module fit bench</td><td>Calculated in your browser from your choices, and matched by a separate check</td></tr>
      <tr><td>Quotes and rules from other people</td><td>Read at the original source in December 2026, with the source named in each session</td></tr>
      <tr><td>Module owner as a job title</td><td>A working name. Companies use different titles for the same job</td></tr>
    </table>
  </section>

  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">Both tracks at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>

  <footer class="pagefoot">
    <span>learn-data-product-owner-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Pairs with <a href="https://phoebefu6.github.io/learn-product-thinking-with-phoebe/">Product Thinking ↗</a> and <a href="https://phoebefu6.github.io/learn-data-product-with-phoebe/">Data Products ↗</a></span>
  </footer>

</main>

<script>
window.MINDMAP_DATA = {json.dumps(mindmap(), indent=2, ensure_ascii=False)};
</script>
<script src="assets/mindmap.js?v=1"></script>
<script src="assets/app.js?v=1"></script>
</body>
</html>
'''
    with open(os.path.join(HERE, "..", "index.html"), "w") as f:
        f.write(page)
    print("wrote index.html")


if __name__ == "__main__":
    main()
