"""Pipe take-off of the delivery file REHAB 5-11-2026.dxf (user 2026-11-05: diameters + lengths in Excel).
Horizontal pipes: the surveyed network (survey/), each pipe's size from netload; every size label of the drawing is
checked against the pipe its arrow touches, and a labelled pipe takes the size written on the drawing.
Writes takeoff.json: per floor / service / size length, unsized pipes, label mismatches, roof pipes, drawn totals.
usage: takeoff.py survey census.pkl takeoff.json   (env SIZING_VUP=2.8 SIZING_CAP=1 SIZING_SHORT=0.3)"""
import os, sys, json, math, re, pickle, collections
HERE = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, KIT)
import netload
netload.REV = os.path.abspath(sys.argv[1]); netload.inwall_of = lambda fl, pipes: set()
C = pickle.load(open(sys.argv[2], "rb"))
BAND = {"f2": (1820, 1965), "f1": (1610, 1755), "gf": (1395, 1560), "b": (1180, 1350)}


def plen(p): return sum(math.dist(a, b) for a, b in zip(p["pts"], p["pts"][1:]))


def seg_d(q, a, b):
    ax, ay = a; bx, by = b; dx, dy = bx - ax, by - ay; l2 = dx * dx + dy * dy
    t = 0 if l2 == 0 else max(0, min(1, ((q[0] - ax) * dx + (q[1] - ay) * dy) / l2))
    return math.hypot(q[0] - ax - t * dx, q[1] - ay - t * dy)


labels = []
for m in C["ml"]:
    if m["layer"] != "TEXT" or not m["arrows"]: continue
    t = re.sub(r"\\[^;]*;|[{}]", "", m["text"]); s = re.search(r"%%C\s*(\d+)\s*mm\s*(C\.W\.P|H\.W\.P)", t)
    if s: labels.append(dict(h=m["h"], od=int(s.group(1)), svc="C" if s.group(2)[0] == "C" else "H", xy=m["arrows"][0]))
out = dict(floors={}, unsized={}, mismatch=[], labels=len(labels), matched=0, nolabelpipe=0)
for fl, (y0, y1) in BAND.items():
    N = netload.Net(fl, netload.occupancy_rehab)
    size, svc = {}, {}
    un = []
    for i, p in enumerate(N.pipes):
        info = N.pipe_info(i)
        svc[i] = "C" if p["layer"] == "cws" else "H"
        if info is None: un.append((p.get("handle"), round(plen(p), 2), svc[i], [round(v, 1) for v in p["pts"][0]])); continue
        size[i] = info["od"]
    lab = {}
    for l in labels:
        if not (y0 <= l["xy"][1] < y1) or l["xy"][0] >= 1160: continue
        best = None
        for i, p in enumerate(N.pipes):
            if svc[i] != l["svc"]: continue
            xs = [q[0] for q in p["pts"]]; ys = [q[1] for q in p["pts"]]
            if not (min(xs) - .1 <= l["xy"][0] <= max(xs) + .1 and min(ys) - .1 <= l["xy"][1] <= max(ys) + .1): continue
            d = min(seg_d(l["xy"], a, b) for a, b in zip(p["pts"], p["pts"][1:]))
            if best is None or d < best[0]: best = (d, i)
        if best is None or best[0] > 0.05: out["nolabelpipe"] += 1; continue
        out["matched"] += 1; i = best[1]; lab[i] = l["od"]
        if size.get(i) != l["od"]:
            out["mismatch"].append(dict(fl=fl, h=l["h"], label=l["od"], net=size.get(i), svc=l["svc"], xy=[round(v, 2) for v in l["xy"]], L=round(plen(N.pipes[i]), 2)))
    cur = dict(size); cur.update(lab)
    # a piece the network did not reach takes the size of the same-service sized pipe its end touches (Ø125: no market -> Ø160)
    inh = 0.0
    for _ in range(6):
        todo = [i for i in range(len(N.pipes)) if i not in cur]
        if not todo: break
        hit = 0
        for i in todo:
            ends = (N.pipes[i]["pts"][0], N.pipes[i]["pts"][-1])
            for j, p in enumerate(N.pipes):
                if j == i or j not in cur or svc[j] != svc[i]: continue
                xs = [q[0] for q in p["pts"]]; ys = [q[1] for q in p["pts"]]
                if not any(min(xs) - .03 <= e[0] <= max(xs) + .03 and min(ys) - .03 <= e[1] <= max(ys) + .03 for e in ends): continue
                if min(seg_d(e, a, b) for e in ends for a, b in zip(p["pts"], p["pts"][1:])) <= 0.03:
                    cur[i] = cur[j]; inh += plen(N.pipes[i]); hit += 1; break
        if not hit: break
    est = 0.0; estl = []
    sized = [j for j in cur if cur[j]]
    for i in [i for i in range(len(N.pipes)) if i not in cur]:
        e = N.pipes[i]["pts"][0]; best = None
        for j in sized:
            if svc[j] != svc[i]: continue
            for a, b in zip(N.pipes[j]["pts"], N.pipes[j]["pts"][1:]):
                dd = seg_d(e, a, b)
                if best is None or dd < best[0]: best = (dd, j)
        if best:
            cur[i] = cur[best[1]]; est += plen(N.pipes[i])
            if plen(N.pipes[i]) > 0.5: estl.append((round(plen(N.pipes[i]), 2), svc[i], cur[i], round(best[0], 2), [round(v, 1) for v in e]))
    T = collections.Counter(); bad = 0.0; left = []
    for i, p in enumerate(N.pipes):
        od = cur.get(i)
        if od == 125: od = 160
        if od is None:
            bad += plen(p); left.append((p.get("handle"), round(plen(p), 2), svc[i], [round(v, 1) for v in p["pts"][0]])); continue
        T[(svc[i], od)] += plen(p)
    out["floors"][fl] = {f"{k[0]}|{k[1]}": round(v, 2) for k, v in sorted(T.items())}
    out.setdefault("estimated", {})[fl] = dict(L=round(est, 1), top=sorted(estl, reverse=True)[:25])
    out["unsized"][fl] = dict(n=len(left), L=round(bad, 1), inherited=round(inh, 1), L_C=round(sum(u[1] for u in left if u[2] == "C"), 2), L_H=round(sum(u[1] for u in left if u[2] == "H"), 2), top=sorted(left, key=lambda u: -u[1])[:12])
    print(fl, "pipes", len(N.pipes), "sized L", round(sum(T.values()), 1), "unsized", len(un), round(bad, 1), {f"{k[0]}{k[1]}": round(v) for k, v in sorted(T.items())})
roof = [e for e in C["ents"] if e["layer"] in ("cws", "hws") and e["pts"][0][1] >= 1965]
out["roof"] = []
for e in roof:
    hits = [(l["od"]) for l in labels if l["xy"][1] >= 1965 and min(seg_d(l["xy"], a, b) for a, b in zip(e["pts"], e["pts"][1:])) <= 0.05]
    out["roof"].append(dict(h=e["h"], L=round(e["L"], 2), p0=[round(v, 2) for v in e["pts"][0]], p1=[round(v, 2) for v in e["pts"][-1]], labels=sorted(set(hits))))
out["rooftags"] = []
for m in C["ml"]:
    if m["layer"] == "TEXT" and m["arrows"] and m["arrows"][0][1] >= 1965:
        out["rooftags"].append((re.sub(r"\[^;]*;|[{}]", "", m["text"])[:28], [round(v, 2) for v in m["arrows"][0]]))
drawn = collections.Counter()
for e in C["ents"]:
    if e["layer"] in ("cws", "hws"):
        for fl, (a, b) in BAND.items():
            if a <= e["pts"][0][1] < b: drawn[f"{e['layer']}|{fl}"] += e["L"]
out["drawn"] = {k: round(v, 1) for k, v in drawn.items()}
json.dump(out, open(sys.argv[3], "w"), indent=1)
print("labels", len(labels), "matched", out["matched"], "no pipe", out["nolabelpipe"], "mismatch", len(out["mismatch"]))
print(collections.Counter((m["net"], m["label"]) for m in out["mismatch"]).most_common(15))
print("drawn", out["drawn"])
for r in out["roof"]: print(r)
print(out["rooftags"])
print({k: (v["L"], v["top"][:8]) for k, v in out["estimated"].items()})
