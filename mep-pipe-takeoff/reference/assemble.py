"""REHAB FINAL.dxf take-off: floors from takeoff.json, roof by labels + the runs they sit on, pool pipes by the nearest size text.
usage: assemble.py -> final/result.json"""
import json, pickle, math, re, collections
T = json.load(open("final/takeoff.json")); C = pickle.load(open("final/census.pkl", "rb")); TX = pickle.load(open("final/pooltexts.pkl", "rb"))
ROOF_RUN = {"642E13": 160, "642E15": 160, "642E17": 110, "642E1D": 200, "642E1E": 200, "642E1F": 200, "64665A": 200, "64665B": 200, "64665C": 200,
            "646667": 200, "646CC7": 200, "646CEC": 200, "646CF5": 160}
roof = collections.Counter(); guess = 0.0
for r in T["roof"]:
    if r["h"] == "642E3A": continue               # drawn twice on 642E20
    od = r["labels"][0] if r["labels"] else ROOF_RUN.get(r["h"])
    assert od, r
    if not r["labels"]: guess += r["L"]
    roof[od] += r["L"]
def seg_d(q, a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]; l2 = dx*dx+dy*dy
    t = 0 if l2 == 0 else max(0, min(1, ((q[0]-a[0])*dx+(q[1]-a[1])*dy)/l2))
    return math.hypot(q[0]-a[0]-t*dx, q[1]-a[1]-t*dy)
S = [(int(m.group(1)), t[2], t[3]) for t in TX for m in [re.search(r"(\d{2,3})\s*mm", t[1].replace("%%C", ""))] if m and t[0] in ("FUR", "M-P-TEXT")
     and "PVDF" not in t[1] and "C.W.P" not in t[1] and 995 < t[2] < 1045 and 1498 < t[3] < 1530]
pool = collections.Counter(); bylay = collections.Counter(); far = 0.0; skipped = 0.0; rows = []
for e in C["ents"]:
    if e["layer"] not in ("PL-W-CW", "PL-OVER PIPE", "M-POOL-DRAIN-NEW"): continue
    if e["L"] < 0.3: skipped += e["L"]; continue
    d, od = min((min(seg_d((x, y), a, b) for a, b in zip(e["pts"], e["pts"][1:])), o) for o, x, y in S)
    pool[od] += e["L"]; bylay[(e["layer"], od)] += e["L"]; rows.append((round(e["L"], 2), e["layer"], od, round(d, 2)))
    if d > 1.0: far += e["L"]
json.dump(dict(roof=roof, pool=pool, roof_guess=round(guess, 1), pool_far=round(far, 1), pool_skipped=round(skipped, 1)), open("final/result.json", "w"), indent=1)
print("roof", {k: round(v, 1) for k, v in sorted(roof.items())}, "from the run", round(guess, 1))
print("pool", {k: round(v, 1) for k, v in sorted(pool.items())}, "total", round(sum(pool.values()), 1), "text > 1 m away", round(far, 1), "short pieces out", round(skipped, 1))
print({k: round(v, 1) for k, v in sorted(bylay.items())}); print(sorted(r for r in rows if r[3] > 1.0)[-8:])
fl = T["floors"]; print("floors total", round(sum(v for f in fl.values() for v in f.values()), 1), "estimated", {k: v["L"] for k, v in T["estimated"].items()})
print([(m["fl"], m["svc"], m["label"], m["net"], m["L"]) for m in sorted(T["mismatch"], key=lambda m: -m["L"])[:6]], len(T["mismatch"]))
print([ (r[0],r[1],r[2],r[3]) for r in T["estimated"]["gf"]["top"][:12]])
