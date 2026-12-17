#!/usr/bin/env python3
"""Constructed Lanternworks canon for every page that is not the fit bench. Run: python3 -I canon_case.py"""
import itertools, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
out = {}
# Session a2: ten Smart alerts ideas. reach = people per quarter, impact on the RICE scale, confidence, effort in person-months
ideas = [("Group repeat alerts into one", 400, 2, .8, 2), ("Say what to do next in the alert", 400, 2, .8, 1), ("Mute until a date", 250, 1, .8, .5),
 ("Choose the channel per alert", 300, 1, 1.0, 1), ("Alert on seasonal patterns", 180, 2, .5, 3), ("Plain-language alert setup", 120, 3, .5, 4),
 ("Phone app for alerts", 350, 1, .5, 6), ("Sign-off before an alert goes live", 60, 2, .8, 1), ("Weekly alert digest", 300, .5, .8, 1),
 ("Custom sound per client", 40, .25, .5, 1)]
out["a2_ideas"] = sorted([dict(idea=i, reach=r, impact=m, confidence=c, effort=e, rice=round(r*m*c/e, 1)) for i, r, m, c, e in ideas], key=lambda d: -d["rice"])
# Sessions a3 and a10: thirty-day alert funnels
for k, sent, opened, acted in (("a3_before", 4200, 1302, 378), ("a10_after", 1850, 1073, 407)):
    out[k] = dict(sent=sent, opened=opened, acted=acted, opened_pct=round(100*opened/sent, 1), acted_pct=round(100*acted/sent, 1))
# Session b1: edges prerequisite -> module
E = [("Data infra","Pipelines"),("Data infra","Access control"),("Data infra","Logs"),("Pipelines","Analytics"),("Access control","Analytics"),
 ("Analytics","BI"),("BI","Reporting"),("Analytics","Smart alerts"),("Logs","Smart alerts"),("Analytics","ML studio"),("Access control","LLM models"),
 ("Logs","LLM models"),("LLM models","AI app dev"),("Analytics","Data app dev"),("Access control","Data app dev")]
mods = ["Data infra","Pipelines","Access control","Logs","Analytics","LLM models","BI","Smart alerts","ML studio","Data app dev","Reporting","AI app dev"]
def depth(m):
    p = [a for a, b in E if b == m]
    return 0 if not p else 1 + max(depth(a) for a in p)
def down(m):
    s = set(); q = [m]
    while q:
        x = q.pop()
        for a, b in E:
            if a == x and b not in s: s.add(b); q.append(b)
    return s
out["b1_edges"] = E; out["b1_waves"] = {w: [m for m in mods if depth(m) == w] for w in range(5)}
out["b1_downstream"] = {m: len(down(m)) for m in mods}
# Session b4: clients x modules after the Smart alerts redesign
clients = [("Grocer",60),("Bank",240),("Clinic group",70),("Haulier",45),("Hotel chain",65),("Fashion retailer",55),("Energy firm",90),("Insurer",110),("Telecom",95),("School network",30),("Airline",100),("Manufacturer",80)]
core = ["Data infra","Pipelines","Access control","Logs"]
use = {"Grocer":["Analytics","BI","Reporting","Smart alerts"],"Bank":["Analytics","BI","Reporting","ML studio","LLM models"],"Clinic group":["Analytics","BI","Smart alerts"],
 "Haulier":["Analytics","Smart alerts"],"Hotel chain":["Analytics","BI","Reporting","Smart alerts"],"Fashion retailer":["Analytics","BI"],"Energy firm":["Analytics","BI","Reporting","Smart alerts","ML studio","Data app dev"],
 "Insurer":["Analytics","BI","Reporting","ML studio","LLM models","AI app dev"],"Telecom":["Analytics","BI","Reporting","Data app dev"],"School network":["Analytics","Smart alerts"],
 "Airline":["Analytics","BI","Reporting","Smart alerts","ML studio","Data app dev"],"Manufacturer":["Analytics","BI","Reporting","Smart alerts"]}
renew = {"Haulier":False,"School network":False,"Telecom":False}
rows = [dict(client=c, worth=w, modules=4+len(use[c]), renewed=renew.get(c, True), uses=use[c]) for c, w in clients]
out["b4_clients"] = rows
out["b4_module_clients"] = {m: (12 if m in core else sum(m in use[c] for c, _ in clients)) for m in mods}
deep = [r for r in rows if r["modules"] >= 7]; shallow = [r for r in rows if r["modules"] < 7]
out["b4_depth"] = dict(deep=len(deep), deep_renewed=sum(r["renewed"] for r in deep), shallow=len(shallow), shallow_renewed=sum(r["renewed"] for r in shallow), worth=sum(w for _, w in clients))
# Session b3: bottom-up size of three candidate markets
mk = [("Hospital groups, current countries", 140, 70, .05), ("Retailers in Japan", 900, 60, .01), ("Public agencies, Singapore", 60, 120, .05)]
out["b3_markets"] = [dict(market=m, buyers=b, price_k=p, share=s, clients=round(b*s, 1), revenue_k=round(b*s*p)) for m, b, p, s in mk]
# Sessions b5 and b6: one idea pool, one quarter of capacity
pool = [("Custom roles", 8, 12, 2, 350, None), ("Client theme for the Bank", 2, 8, 1, 240, None), ("Usage metering", 7, 10, 12, 1040, None), ("Japanese screens", 3, 9, 0, 0, None),
 ("Alert digest", 4, 4, 8, 540, None), ("Report scheduler", 6, 8, 8, 840, None), ("Model registry", 5, 10, 4, 540, None), ("LLM spend limits", 6, 6, 2, 350, "Usage metering"),
 ("Admin audit export", 7, 6, 12, 1040, None), ("Self-serve setup", 9, 14, 12, 1040, None), ("Pay-by-use plan", 8, 8, 12, 1040, "Usage metering"), ("Phone app", 4, 20, 8, 540, None)]
out["b5_pool"] = [dict(idea=i, value=v, weeks=w, clients=n, worth_k=k, needs=d) for i, v, w, n, k, d in pool]
CAP = 48
best = None; n_ok = 0
for r in range(len(pool)+1):
    for s in itertools.combinations(pool, r):
        names = {x[0] for x in s}
        if sum(x[2] for x in s) > CAP or any(x[5] and x[5] not in names for x in s): continue
        n_ok += 1
        v = sum(x[1] for x in s)
        if best is None or (v, -sum(x[2] for x in s)) > best[:2]: best = (v, -sum(x[2] for x in s), [x[0] for x in s])
def greedy(order):
    got, left = [], CAP
    for x in order:
        if x[2] <= left and (not x[5] or x[5] in got): got.append(x[0]); left -= x[2]
    return dict(items=got, value=sum(x[1] for x in pool if x[0] in got), weeks=CAP-left)
loud = ["Client theme for the Bank","Phone app","Custom roles","Japanese screens"]
out["b6"] = dict(capacity=CAP, total_weeks=sum(x[2] for x in pool), feasible=n_ok, best=dict(items=best[2], value=best[0], weeks=-best[1]),
  loudest=greedy([x for n in loud for x in pool if x[0]==n]+[x for x in pool if x[0] not in loud]), by_value=greedy(sorted(pool, key=lambda x: -x[1])), by_ratio=greedy(sorted(pool, key=lambda x: -x[1]/x[2])))
# Session b9: upkeep weeks a year, and weeks per client
up = {"Data infra":20,"Pipelines":18,"Access control":10,"Logs":8,"Analytics":12,"LLM models":14,"BI":10,"Smart alerts":8.75,"ML studio":16,"Data app dev":12,"Reporting":14,"AI app dev":15}
stage = {"Data infra":"Hold","Pipelines":"Hold","Access control":"Grow","Logs":"Hold","Analytics":"Grow","LLM models":"Launch","BI":"Hold","Smart alerts":"Grow","ML studio":"Grow","Data app dev":"Launch","Reporting":"Retire as a separate module, move into BI","AI app dev":"Launch"}
mc = out["b4_module_clients"]
out["b9"] = [dict(module=m, clients=mc[m], upkeep=up[m], per_client=round(up[m]/mc[m], 2), decision=stage[m]) for m in mods]
out["b9_total_upkeep"] = sum(up.values())
# Self-checks: no client uses a module without its prerequisites; the Smart alerts clients are the bench's rung 4 clients
for r in rows:
    have = set(core) | set(r["uses"])
    for a, b in E:
        assert b not in have or a in have, (r["client"], a, b)
fit = json.load(open(os.path.join(HERE, "canon-python.json")))["r4"]["missing"]
assert {r["client"] for r in rows if "Smart alerts" in r["uses"]} == {c for c, _ in clients} - set(fit)
byc = dict(clients)
for idea, mod in (("Report scheduler","Reporting"),("Model registry","ML studio"),("LLM spend limits","LLM models"),("Alert digest","Smart alerts")):
    p = next(x for x in pool if x[0] == idea); us = [r for r in rows if mod in r["uses"]]
    assert (p[3], p[4]) == (len(us), sum(r["worth"] for r in us)), idea
ties = [s for r in range(13) for s in itertools.combinations(pool, r) if sum(x[2] for x in s) <= CAP and all(not x[5] or x[5] in {y[0] for y in s} for x in s) and sum(x[1] for x in s) == best[0]]
assert len(ties) == 1, ties
json.dump(out, open(os.path.join(HERE, "canon-case.json"), "w"), indent=1)
for k, v in out.items(): print(k, json.dumps(v))
