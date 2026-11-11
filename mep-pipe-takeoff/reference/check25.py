"""Sanity of the Ø25 quantity on REHAB FINAL.dxf: each Ø25 branch (connected Ø25 pipes of one service hanging on a bigger pipe):
its length, its fixtures. usage: check25.py   (env SIZING_VUP=2.8 SIZING_CAP=1 SIZING_SHORT=0.3)"""
import os, sys, math, statistics as st, collections
KIT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.path.insert(0, KIT)
import netload
netload.REV = os.path.abspath("final/survey"); netload.inwall_of = lambda fl, pipes: set()
def plen(p): return sum(math.dist(a, b) for a, b in zip(p["pts"], p["pts"][1:]))
ALL = []
for fl in ("f2", "f1", "gf", "b"):
    N = netload.Net(fl, netload.occupancy_rehab)
    od = {}
    for i in range(len(N.pipes)):
        info = N.pipe_info(i)
        if info: od[i] = info["od"]
    root = {}
    for n in N.order:
        p = N.parent.get(n)
        if n[0] == "p" and od.get(n[1]) == 25:
            up = root.get(p) if p is not None else None
            root[n] = up if up is not None else n
        elif p is not None and p in root: root[n] = root[p]
    L = collections.Counter(); F = collections.Counter(); seen = set(); info = {}
    for n, r in root.items():
        if n[0] == "p" and n[1] not in seen:
            seen.add(n[1]); L[r] += plen(N.pipes[n[1]]); info[r] = (N.pipes[n[1]]["layer"], N.pipes[n[1]]["pts"][0])
        if n[0] == "f" and n[1] in N.vload and N.vload[n[1]][2] != "SHATTAF": F[r] += 1
    rows = [(L[r], F[r], info[r][0], info[r][1]) for r in L]
    tot = sum(x[0] for x in rows); nf = sum(x[1] for x in rows)
    per = [x[0] / x[1] for x in rows if x[1]]
    empty = sum(x[0] for x in rows if not x[1])
    big = sorted(rows, key=lambda x: -x[0])[:5]
    print(fl, "Ø25 m", round(tot), "branches", len(rows), "fixtures", nf, "m/fixture", round(tot / max(nf, 1), 2), "median branch m/fix", round(st.median(per), 2), "p90", round(sorted(per)[int(.9 * len(per))], 2), "branch with no fixture m", round(empty))
    print("   longest", [(round(x[0], 1), x[1], x[2], [round(v) for v in x[3]]) for x in big])
    ALL += rows
tot = sum(x[0] for x in ALL)
for a, b in ((0, 5), (5, 10), (10, 20), (20, 40), (40, 1e9)):
    s = [x for x in ALL if a <= x[0] < b]; print(f"branches {a}-{b} m:", len(s), "total", round(sum(x[0] for x in s)), "fixtures", sum(x[1] for x in s))
