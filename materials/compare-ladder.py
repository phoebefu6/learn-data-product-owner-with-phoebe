"""Python vs node canon, by value; also proves it can fail on a planted fault."""
import json, os, copy
H = os.path.dirname(os.path.abspath(__file__))
a, b = (json.load(open(os.path.join(H, f))) for f in ("canon-python.json", "canon-node.json"))
def diff(x, y):
    n, bad = 0, []
    for r in x:
        for k in x[r]:
            n += 1
            if x[r][k] != y[r].get(k): bad.append((r, k, x[r][k], y[r].get(k)))
    return n, bad
n, bad = diff(a, b)
c = copy.deepcopy(b); c["r2"]["build"] *= 1.001
assert len(diff(a, c)[1]) == len(bad) + 1, "comparer cannot see a planted fault"
print(n, "values,", len(bad), "differ", bad[:5]); raise SystemExit(bool(bad))
