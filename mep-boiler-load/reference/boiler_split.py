"""Hot fixtures per heater line (user 2026-11-03 "make the sheet": heater load split per line 1 / line 2), FINAL0.16.
Every hot valve of the drawing -> the root of its tree -> the line: f2 / f1 by riser (HWR-03 x 963, HWR-02 x 1028 = line 1;
HWR-01 x 1076 = line 2), GF by the basement riser feeding it (959 = line 1, 1076 = line 2), B by the boiler tree holding
the riser to the GF (RISER-GF 959 = line 1, RISER-GF+F1+F2 1076 = line 2). Kinds as the audit (BS-56 / BS-57 = lavatory,
CLAUDE-HANDOFF.md "Per-floor WSFU, AUDITED"). Check: WSFU hot per line = sizing_review "boiler line 1 / 2".
usage: boiler_split.py <survey dir> <out.json>   (env SIZING_VUP=2.8 SIZING_CAP=1 SIZING_SHORT=0.3)"""
import os, sys, json
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, KIT)
import netload
netload.REV = os.path.abspath(sys.argv[1]); netload.inwall_of = lambda fl, pipes: set()
R = json.load(open(os.path.join(sys.argv[1], "sizing_review.json")))["risers"]
FIX_KIND = {"BS-56": "LAV", "BS-57": "LAV"}                       # audit: basins counted as kitchen sinks


def end_xy(N, n): return N.G.end_pts[N.G.end_ids.index(n)]


def root_of(N, n):
    while N.parent.get(n) is not None: n = N.parent[n]
    return n


def line_of(fl, N, rt):
    if fl == "b": return B_LINE.get(rt)
    x = float(end_xy(N, rt)[0])
    if fl == "gf": return 1 if abs(x - 959.3) < 8 else 2 if abs(x - 1076.2) < 8 else None
    return 1 if (abs(x - 963.5) < 8 or abs(x - 1028.4) < 8) else 2 if abs(x - 1076.3) < 8 else None


out, wsfu, bad = {}, defaultdict(float), []
for fl in ("f2", "f1", "gf", "b"):
    N = netload.Net(fl, netload.occupancy_rehab)
    if fl == "b":
        B_LINE = {}
        for n, (w, t) in N.extra.items():
            x = float(end_xy(N, n)[0])
            if t == "RISER-GF" and abs(x - 959.2) < 3: B_LINE[root_of(N, n)] = 1
            if t == "RISER-GF+F1+F2" and abs(x - 1076.1) < 3: B_LINE[root_of(N, n)] = 2
    cnt = {1: Counter(), 2: Counter()}
    for j, (svc, w, kind, room) in N.vload.items():
        if svc != "H": continue
        n = ("f", j)
        if n not in N.parent: bad.append((fl, room, "not reached")); continue
        ln = line_of(fl, N, root_of(N, n))
        if ln is None: bad.append((fl, room, "root not on a line", [round(float(v), 1) for v in end_xy(N, root_of(N, n))])); continue
        kind = FIX_KIND.get(room, kind) if fl == "b" else kind
        cnt[ln][kind] += 1; wsfu[ln] += w
    out[fl] = {str(k): dict(v) for k, v in cnt.items()}
    print(fl, {k: dict(v) for k, v in cnt.items()})
out["wsfu_hot"] = {str(k): round(v, 2) for k, v in wsfu.items()}
out["sizing_review"] = {"1": R["boiler line 1"]["A"], "2": R["boiler line 2"]["A"]}
out["bad"] = bad
print("WSFU hot per line", out["wsfu_hot"], "| sizing_review", out["sizing_review"], "| bad", len(bad), bad[:10])
json.dump(out, open(sys.argv[2], "w"), indent=1)
