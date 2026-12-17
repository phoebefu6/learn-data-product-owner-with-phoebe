#!/usr/bin/env python3
"""Independent Python reference for the module fit bench (assets/dpo-live.js). All data constructed.

Usage: python3 -I fit_reference.py            -> canon-python.json and a printed ladder
       python3 -I fit_reference.py --search   -> brute force over all 4^10 designs
"""
import itertools, json, os, sys
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "fit-data.json")))
NEEDS, KNOWN, NEW, C = D["needs"], D["known"], D["next"], D["costs"]


def seen(k, clients):
    return sorted({c["v"][k] for c in clients} - {"none"})


def evaluate(design, yes=False, same=False):
    known = [dict(c, v={n["id"]: n["default"] for n in NEEDS}) for c in KNOWN] if same else KNOWN
    new = [dict(c, v={n["id"]: n["default"] for n in NEEDS}) for c in NEW] if same else NEW
    build, upkeep, combos = C["base_build"], C["base_upkeep"], 1
    for n in NEEDS:
        k, d = n["id"], design[n["id"]]
        vals = len(seen(k, known))
        # A need some client does not have adds an "off" state to the setting.
        states = vals + (1 if any(c["v"][k] == "none" for c in known) else 0)
        if d == "fixed":
            build += C["fixed_build"]; upkeep += C["fixed_upkeep"]
        elif d == "setting":
            build += C["setting_build"] + C["setting_build_per_value"] * vals
            upkeep += C["setting_upkeep_per_value"] * vals
            combos *= states
        elif d == "addon":
            build += C["addon_build"]; upkeep += C["addon_upkeep"]

    def serve(c):
        gaps, live = [], C["base_live"]
        for n in NEEDS:
            k, d, v = n["id"], design[n["id"]], c["v"][n["id"]]
            if v == "none":
                continue
            if d == "fixed" and v == n["default"]:
                continue
            if d == "setting" and v in seen(k, known):
                continue
            if d == "addon":
                live += C["addon_live"]
                continue
            gaps.append(k)
        return gaps, live

    out = {"known": 0, "next": 0, "worth": 0, "branches": 0, "missing": {}}
    lives = []
    for group, name in ((known, "known"), (new, "next")):
        for c in group:
            gaps, live = serve(c)
            if gaps and yes and name == "known":
                out["branches"] += len(gaps)
                build += C["branch_build"] * len(gaps)
                upkeep += C["branch_upkeep"] * len(gaps)
                live += C["branch_live"] * len(gaps)
                lives.append(live)
            elif not gaps:
                out[name] += 1
                if name == "known":
                    out["worth"] += c["worth"]
                    lives.append(live)
            if gaps:
                out["missing"][c["id"]] = gaps
    out["build"], out["upkeep"], out["combos"] = round(build, 2), round(upkeep, 2), combos
    out["nights"] = -(-combos // C["nightly"])
    out["live"] = median(lives) if lives else None
    out["fits"] = bool(out["build"] <= C["cap_build"] and out["upkeep"] <= C["cap_upkeep"]
                       and out["nights"] <= 1 and (out["live"] or 99) <= C["cap_live"])
    return out


def ladder():
    res = {}
    for r in D["rungs"]:
        res[r["id"]] = evaluate(r["design"], r.get("yes", False))
        res[r["id"] + "+same"] = evaluate(r["design"], r.get("yes", False), True)
    return res


if __name__ == "__main__":
    if "--search" in sys.argv:
        ids = [n["id"] for n in NEEDS]
        rows = []
        for combo in itertools.product(("fixed", "setting", "addon", "decline"), repeat=len(ids)):
            e = evaluate(dict(zip(ids, combo)))
            rows.append((e["fits"], e["known"], e["next"], -e["build"], e, combo))
        fit = [r for r in rows if r[0]]
        fit.sort(key=lambda r: r[1:4], reverse=True)
        print(len(rows), "designs", len(fit), "fit; max known among fitting", max(r[1] for r in fit),
              "max next", max(r[2] for r in fit), "max sum", max(r[1] + r[2] for r in fit))
        from collections import Counter
        print(sorted(Counter(r[1] for r in fit).items()))
        for r in fit[:8]:
            print({k: v for k, v in r[4].items() if k != "missing"}, dict(zip(ids, r[5])))
        json.dump({"designs": len(rows), "fit": len(fit), "best_known": fit[0][1], "best_next": fit[0][2],
                   "at_best": sum(1 for r in fit if r[1:3] == fit[0][1:3])},
                  open(os.path.join(HERE, "canon-search.json"), "w"), indent=1)
    else:
        L = ladder()
        json.dump(L, open(os.path.join(HERE, "canon-python.json"), "w"), indent=1)
        for k, v in L.items():
            print(k, {a: b for a, b in v.items() if a != "missing"})
