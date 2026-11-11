"""Real drops of REHAB FINAL.dxf from the network: one where a ceiling pipe goes down to the in-wall level (DROP fitting or an in-wall
run), one for a valve hanging directly on a ceiling pipe; the shattaf shares the WC's. Sized by the pipe going down. Also lists every riser node.
usage: drops.py -> final/drops.json   (env SIZING_VUP=2.8 SIZING_CAP=1 SIZING_SHORT=0.3)"""
import os, sys, json, collections
KIT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.path.insert(0, KIT)
import netload
netload.REV = os.path.abspath("final/survey")
real = netload.inwall_of
def safe(fl, pipes):
    try: return real(fl, pipes)
    except Exception as e: print("inwall failed", fl, e); return set()
netload.inwall_of = safe
C = collections.Counter(); kinds = collections.Counter(); RS = []
def od_up(N, n):
    while n is not None:
        if n[0] == "p":
            i = N.pipe_info(n[1])
            if i: return 160 if i["od"] == 125 else i["od"]
        n = N.parent.get(n)
    return 25
def od_down(N, n):
    if n[0] == "p":
        i = N.pipe_info(n[1])
        if i: return 160 if i["od"] == 125 else i["od"]
    return od_up(N, N.parent.get(n))
for fl in ("f2", "f1", "gf", "b"):
    N = netload.Net(fl, netload.occupancy_rehab); n_in = len(N.inwall); seen = set()
    for n in N.order:
        p = N.parent.get(n)
        if p is None or not N.low.get(n) or N.low.get(p): continue
        if n[0] != "p" or n[1] in seen or (p[0] == "p" and p[1] == n[1]): continue
        seen.add(n[1]); svc = "C" if N.pipes[n[1]]["layer"] == "cws" else "H"
        C[f"{svc}|{od_down(N, n)}"] += 1; kinds[(fl, "to L/L")] += 1
    for j, (svc, w, kind, room) in N.vload.items():
        n = ("f", j)
        if kind == "SHATTAF" or n not in N.parent: continue
        if not N.low.get(n):
            C[f"{svc}|{od_up(N, N.parent[n])}"] += 1; kinds[(fl, "valve on H/L", kind)] += 1
    for n in sorted(N.G.riser_nodes):
        if n[0] == "p":
            xy = N.G.end_pts[N.G.end_ids.index(n)]; i = N.pipe_info(n[1])
            RS.append((fl, N.pipes[n[1]]["layer"], round(float(xy[0]), 1), round(float(xy[1]), 1), i["od"] if i else None, round(N.load[n], 1)))
    print(fl, "inwall pipes", n_in)
json.dump(dict(drops=dict(C), risers=RS), open("final/drops.json", "w"), indent=1)
print(dict(C), "total", sum(C.values())); print(sorted(kinds.items(), key=str)[:24])
for r in RS: print(r)
