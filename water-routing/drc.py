"""Semantic DRC for single-line pipe drawings (any DXF, any block names). Read-only: never writes the DXF.

Checks on the pipe layers you name (each layer = one service, e.g. cws / hws):
  cross_service_touch   a pipe end touching a pipe of another service (C-H link)            -> error
  same_service_crossing two pipes of one service crossing with no fitting at the crossing   -> error
  near_miss             a free pipe end within --near of something it should meet (gap)      -> error
  dangling              a free pipe end with nothing within --near                          -> error
  overlap               collinear duplicate / overlapping pipe segments of one service       -> error
  zero_length           pipe shorter than --tol (drafting junk)                               -> warning
  bare_tee              a pipe end landing on the middle of another pipe with no tee fitting -> warning
  other_crossing        crossings between different services (normal in plan; counted only)
  bv_gap                two collinear free ends --gap-ok apart (B.V / valve gap) -> accepted, listed
Readback: what is actually drawn (length per layer, block counts, texts) vs the spec JSON you asked for.
--baseline <file as received>: every issue is tagged new (mine, must be 0) or old (already in their file).

usage: python -I drc.py <in.dxf> --layers cws,hws [--fit-layers "PL-W-VALVE,*FITT*"] [--scale 1]
       [--tol 0.003] [--near 0.05] [--gap-ok 0.06,0.095] [--spec spec.json] [--baseline orig.dxf]
       [--window x0,y0,x1,y1] [--out drc.json] [--png drc.png] [--closeups 6]
Lengths on the command line are metres; --scale = drawing units per metre (default from $INSUNITS, which often
lies: check a door ~0.9 m). Fittings = every INSERT on a pipe layer + all geometry on --fit-layers.
"""
import argparse, fnmatch, json, math, os, re, sys
from collections import Counter, defaultdict
import numpy as np
from scipy.spatial import cKDTree
import ezdxf
from ezdxf import disassemble
from ezdxf.path import make_path

UNITS = {1: 39.3701, 2: 3.28084, 4: 1000.0, 5: 100.0, 6: 1.0}
SEVERITY = ["cross_service_touch", "same_service_crossing", "near_miss", "dangling", "overlap", "zero_length",
            "bare_tee"]
ERRORS = SEVERITY[:5]                 # zero_length (drafting junk) and bare_tee are warnings
TEXT_TYPES = {"TEXT", "MTEXT", "ATTRIB", "ATTDEF", "MULTILEADER", "DIMENSION"}
PATH_TYPES = {"LINE", "LWPOLYLINE", "POLYLINE", "ARC", "CIRCLE", "ELLIPSE", "SPLINE"}


def match(name, pats):
    return any(fnmatch.fnmatchcase(name.lower(), p.lower()) for p in pats)


def flat(e, dist):
    """entity -> list of 2D point arrays (one per path); None if not a path entity"""
    try:
        p = make_path(e)
    except Exception:
        return None
    out = []
    for sp in (p.sub_paths() if p.has_sub_paths else [p]):
        v = np.array([(q.x, q.y) for q in sp.flattening(dist)], float)
        if len(v) >= 2:
            keep = np.r_[True, np.any(np.abs(np.diff(v, axis=0)) > 1e-12, axis=1)]
            out.append(v[keep])
    return out


def decompose(ins, dist):
    """INSERT -> segments (n,2,2) of its geometry (nested blocks included), text skipped"""
    segs = []
    for prim in disassemble.to_primitives(disassemble.recursive_decompose([ins])):
        if prim.entity is not None and prim.entity.dxftype() in TEXT_TYPES:
            continue
        try:
            v = np.array([(q.x, q.y) for q in prim.vertices()], float)
        except Exception:
            continue
        if len(v) == 1:
            v = np.vstack([v, v])
        if len(v) >= 2:
            segs.append(np.stack([v[:-1], v[1:]], axis=1))
    return np.concatenate(segs) if segs else np.zeros((0, 2, 2))


class SegIndex:
    """point -> nearest segments; long segments are split into <= step pieces for the KD-tree"""
    def __init__(self, segs, owner, step):
        self.s = np.asarray(segs, float).reshape(-1, 2, 2); self.owner = list(owner); self.step = step
        mids, ids = [], []
        for k, (a, b) in enumerate(self.s):
            n = max(1, int(math.ceil(math.dist(a, b) / step)))
            t = (np.arange(n) + 0.5) / n
            mids.append(a + (b - a) * t[:, None]); ids += [k] * n
        self.ids = np.array(ids, int)
        self.tree = cKDTree(np.concatenate(mids)) if ids else None

    def near(self, p, r, skip=None):
        """[(dist, seg_id, closest_point)] within r, sorted; skip(owner) -> True to ignore"""
        if self.tree is None:
            return []
        out = {}
        for i in self.tree.query_ball_point(p, r + self.step / 2):
            k = self.ids[i]
            if k in out or (skip and skip(self.owner[k])):
                continue
            d, q = pt_seg(p, *self.s[k])
            if d <= r:
                out[k] = (d, k, q)
        return sorted(out.values(), key=lambda x: x[0])


def pt_seg(p, a, b):
    ab = b - a; L2 = ab @ ab
    t = 0.0 if L2 == 0 else min(1.0, max(0.0, (p - a) @ ab / L2))
    q = a + t * ab
    return math.dist(p, q), q


def seg_x(a, b, c, d):
    """proper intersection parameters (t on ab, u on cd) or None"""
    r, s = b - a, d - c
    den = r[0] * s[1] - r[1] * s[0]
    if abs(den) < 1e-15:
        return None
    w = c - a
    t = (w[0] * s[1] - w[1] * s[0]) / den; u = (w[0] * r[1] - w[1] * r[0]) / den
    return (t, u) if 0 <= t <= 1 and 0 <= u <= 1 else None


def load(path, a, scale):
    doc = ezdxf.readfile(path); msp = doc.modelspace()
    lay = [x.strip() for x in a.layers.split(",") if x.strip()]
    fitl = [x.strip() for x in (a.fit_layers or "").split(",") if x.strip()]
    win = [float(v) for v in a.window.split(",")] if a.window else None
    fd = 0.002 * scale
    inside = (lambda P: win[0] <= P[0] <= win[2] and win[1] <= P[1] <= win[3]) if win else (lambda P: True)
    pipes, fit_segs, fit_own, oth_segs, oth_own = [], [], [], [], []
    blocks, texts, hulls = Counter(), [], []
    for e in msp:
        t, L = e.dxftype(), e.dxf.layer
        if t == "INSERT":
            if inside(e.dxf.insert): blocks[e.dxf.name] += 1
        elif t in ("TEXT", "MTEXT"):
            s = e.plain_text() if t == "MTEXT" else e.dxf.text
            texts.append((L, s))
        is_pipe, is_fit = match(L, lay), match(L, fitl)
        if t == "INSERT":
            if not (is_pipe or is_fit):
                continue                      # architecture / other blocks: not connection targets
            sg = decompose(e, fd)
            fit_segs.append(sg); fit_own += [(L, e.dxf.name, e.dxf.handle)] * len(sg)
            h = hull(sg)
            if h is not None and 2 * h[1] <= a.fit_max * scale:
                hulls.append((h, (L, e.dxf.name, e.dxf.handle)))
            continue
        if t not in PATH_TYPES:
            continue
        ps = flat(e, fd)
        if not ps:
            continue
        if is_pipe and t != "CIRCLE":
            closed = bool(getattr(e, "closed", False)) or (t == "POLYLINE" and e.is_closed)
            for v in ps:
                if inside(v[0]) or inside(v[-1]):
                    pipes.append(dict(h=e.dxf.handle, layer=L, pts=v, closed=closed))
        else:
            sg = np.concatenate([np.stack([v[:-1], v[1:]], axis=1) for v in ps])
            if is_fit or is_pipe:             # circles on a pipe layer = risers / drops
                fit_segs.append(sg); fit_own += [(L, t, e.dxf.handle)] * len(sg)
            else:
                oth_segs.append(sg); oth_own += [(L, t, e.dxf.handle)] * len(sg)
    cat = lambda s: np.concatenate(s) if s else np.zeros((0, 2, 2))
    return dict(doc=doc, pipes=pipes, fit=(cat(fit_segs), fit_own), oth=(cat(oth_segs), oth_own),
                blocks=blocks, texts=texts, layers=lay, hulls=hulls)


def hull(sg):
    """convex hull of a fitting's geometry -> (centre, radius, ccw polygon) or None"""
    from scipy.spatial import ConvexHull
    P = np.unique(sg.reshape(-1, 2).round(9), axis=0)
    if len(P) < 3:
        return None
    try:
        H = P[ConvexHull(P).vertices]
    except Exception:                         # collinear geometry (a straight symbol)
        return None
    c = H.mean(axis=0)
    return c, float(np.max(np.linalg.norm(H - c, axis=1))), H


def in_hull(p, H, tol):
    e = np.roll(H, -1, axis=0) - H
    w = p - H
    cr = e[:, 0] * w[:, 1] - e[:, 1] * w[:, 0]
    return bool(np.all(cr >= -tol * np.linalg.norm(e, axis=1)))


def pipe_segs(pipes):
    seg, own = [], []
    for i, p in enumerate(pipes):
        v = p["pts"]
        seg.append(np.stack([v[:-1], v[1:]], axis=1)); own += [(i, k) for k in range(len(v) - 1)]
    return (np.concatenate(seg) if seg else np.zeros((0, 2, 2))), own


def plen(p):
    return float(np.sum(np.linalg.norm(np.diff(p["pts"], axis=0), axis=1)))


def split_symbols(D, a, scale, step):
    """short strokes on a pipe layer that cut across another pipe (B.V bowtie X, cap / tick marks) are symbol
    geometry, not pipes -> move them to the fittings"""
    mn, tol = a.min_pipe * scale, a.tol * scale
    pipes = D["pipes"]
    seg, own = pipe_segs(pipes)
    PI = SegIndex(seg, own, step)
    sym = set()
    if PI.tree is not None:
        for x, y in PI.tree.query_pairs(step):
            k1, k2 = PI.ids[x], PI.ids[y]
            (i, _), (j, _) = own[k1], own[k2]
            if i == j or (plen(pipes[i]) >= mn and plen(pipes[j]) >= mn):
                continue
            r = seg_x(*seg[k1], *seg[k2])
            if r is None:
                continue
            t, u = r
            L1, L2 = math.dist(*seg[k1]), math.dist(*seg[k2])
            if tol < t * L1 < L1 - tol or tol < u * L2 < L2 - tol:   # cuts through, not end-to-end
                sym |= {q for q in (i, j) if plen(pipes[q]) < mn}
    if sym:
        fs, fo = D["fit"]
        add = [pipe_segs([pipes[i]])[0] for i in sorted(sym)]
        D["fit"] = (np.concatenate([fs] + add), fo + [(pipes[i]["layer"], "symbol", pipes[i]["h"])
                                                     for i in sorted(sym) for _ in range(len(pipes[i]["pts"]) - 1)])
        D["pipes"] = [p for i, p in enumerate(pipes) if i not in sym]
    return len(sym)


def check(D, a, scale):
    tol, near = a.tol * scale, a.near * scale
    step = 0.25 * scale
    n_sym = split_symbols(D, a, scale, step)
    pipes = D["pipes"]
    seg, own = pipe_segs(pipes)
    PI = SegIndex(seg, own, step)
    FI = SegIndex(*D["fit"], step)
    OI = SegIndex(*D["oth"], step)
    HT = cKDTree(np.array([h[0][0] for h in D["hulls"]])) if D["hulls"] else None
    hr = max((h[0][1] for h in D["hulls"]), default=0.0)
    ends, eid = [], []
    for i, p in enumerate(pipes):
        if not p["closed"]:
            ends += [p["pts"][0], p["pts"][-1]]; eid += [(i, 0), (i, 1)]
    ET = cKDTree(np.array(ends)) if ends else None
    issues, info = [], defaultdict(list)

    def add(kind, xy, **kw):
        issues.append(dict(type=kind, xy=[round(float(xy[0]), 4), round(float(xy[1]), 4)], **kw))

    # ---- zero length
    for i, p in enumerate(pipes):
        if np.sum(np.linalg.norm(np.diff(p["pts"], axis=0), axis=1)) < tol:
            add("zero_length", p["pts"][0], layer=p["layer"], handle=p["h"])

    # ---- pipe ends
    free, status, pend = [], {}, []
    for n, (P, (i, end)) in enumerate(zip(ends, eid)):
        lay = pipes[i]["layer"]
        hits = []                                             # (dist, kind, other_layer, handle)
        for m in ET.query_ball_point(P, near):
            j = eid[m][0]
            if j != i:
                hits.append((math.dist(P, ends[m]), "end", pipes[j]["layer"], pipes[j]["h"]))
        for d, k, q in PI.near(P, near, skip=lambda o: o[0] == i):
            j = PI.owner[k][0]
            hits.append((d, "run", pipes[j]["layer"], pipes[j]["h"]))
        for d, k, q in FI.near(P, near):
            hits.append((d, "fit", FI.owner[k][0], FI.owner[k][2]))
        if HT is not None:                                    # end inside a small fitting's outline
            for m in HT.query_ball_point(P, hr + tol):
                (c, r, H), o = D["hulls"][m]
                if math.dist(P, c) <= r + tol and in_hull(P, H, tol):
                    hits.append((0.0, "fit", o[0], o[2])); break
        hits.sort(key=lambda h: h[0])
        touch = [h for h in hits if h[0] <= tol]
        status[(i, end)] = {h[1] for h in touch}
        if touch:
            pipe_touch = [h for h in touch if h[1] in ("end", "run")]
            other = [h for h in pipe_touch if h[2] != lay]
            if other:
                add("cross_service_touch", P, layer=lay, handle=pipes[i]["h"], other_layer=other[0][2],
                    other_handle=other[0][3])
            elif any(h[1] == "run" for h in touch) and not any(h[1] in ("end", "fit") for h in touch):
                add("bare_tee", P, layer=lay, handle=pipes[i]["h"], on_handle=touch[0][3])
            continue
        free.append(n); pend.append((n, hits))

    # free ends: a short stub leaving a fitting (valve / drop / elbow) toward the fixture is the end of the line;
    # a gap to another PIPE is always a near-miss
    smax = a.stub_max * scale
    for n, hits in pend:
        P, (i, end) = ends[n], eid[n]
        lay = pipes[i]["layer"]
        pipe_gap = [h for h in hits if h[1] in ("end", "run")]
        if not pipe_gap and "fit" in status.get((i, 1 - end), set()) and plen(pipes[i]) <= smax:
            info["fixture_stub"].append([round(float(P[0]), 4), round(float(P[1]), 4)])
            continue
        if hits:
            h = (pipe_gap or hits)[0]
            add("near_miss", P, layer=lay, handle=pipes[i]["h"], gap_m=round(h[0] / scale, 4), to=h[1],
                to_layer=h[2], to_handle=h[3])
        else:
            hint = OI.near(P, near * 4)
            add("dangling", P, layer=lay, handle=pipes[i]["h"],
                nearest_other=(OI.owner[hint[0][1]][0] if hint else None))

    # ---- accepted gaps (B.V / valve symbols drawn as a gap between two collinear pipe ends)
    if a.gap_ok and free:
        g0, g1 = (float(v) * scale for v in a.gap_ok.split(","))
        FT = cKDTree(np.array([ends[n] for n in free]))
        ok = set()
        for x, y in FT.query_pairs(g1):
            na, nb = free[x], free[y]
            (i, ea), (j, eb) = eid[na], eid[nb]
            if i == j or pipes[i]["layer"] != pipes[j]["layer"]:
                continue
            g = math.dist(ends[na], ends[nb])
            if g < g0:
                continue
            da, db = out_dir(pipes[i]["pts"], ea), out_dir(pipes[j]["pts"], eb)
            u = (ends[nb] - ends[na]) / g
            if da @ u > 0.97 and db @ -u > 0.97:
                ok |= {tuple(np.round(ends[na], 6)), tuple(np.round(ends[nb], 6))}
                info["bv_gap"].append([round(float(v), 4) for v in (ends[na] + ends[nb]) / 2])
        issues[:] = [s for s in issues if not (s["type"] in ("near_miss", "dangling")
                                               and tuple(np.round(s["xy"], 4)) in {tuple(np.round(o, 4)) for o in ok})]

    # ---- crossings / overlaps between pipe segments
    if PI.tree is not None:
        pairs = set()
        for x, y in PI.tree.query_pairs(step):
            k1, k2 = PI.ids[x], PI.ids[y]
            if k1 != k2:
                pairs.add((min(k1, k2), max(k1, k2)))
        seen_x = set()
        for k1, k2 in pairs:
            (i, s1), (j, s2) = own[k1], own[k2]
            if i == j and abs(s1 - s2) <= 1:
                continue                                      # neighbours on one polyline
            A, B = seg[k1]; C, E = seg[k2]
            li, lj = pipes[i]["layer"], pipes[j]["layer"]
            if li == lj and colinear_overlap(A, B, C, E, tol) > tol:
                add("overlap", (A + B) / 2, layer=li, handle=pipes[i]["h"], other_handle=pipes[j]["h"],
                    length_m=round(colinear_overlap(A, B, C, E, tol) / scale, 4))
                continue
            r = seg_x(A, B, C, E)
            if r is None:
                continue
            t, u = r
            L1, L2 = math.dist(A, B), math.dist(C, E)
            # interior of both pipes (a crossing, not a junction at an end)
            at_end1 = (s1 == 0 and t * L1 <= tol) or (s1 == len(pipes[i]["pts"]) - 2 and (1 - t) * L1 <= tol)
            at_end2 = (s2 == 0 and u * L2 <= tol) or (s2 == len(pipes[j]["pts"]) - 2 and (1 - u) * L2 <= tol)
            if at_end1 or at_end2:
                continue
            X = A + t * (B - A)
            key = (round(X[0] / tol), round(X[1] / tol))
            if key in seen_x:
                continue
            seen_x.add(key)
            if li != lj:
                info["other_crossing"].append([round(float(X[0]), 4), round(float(X[1]), 4)])
            elif FI.near(X, near):
                info["crossing_at_fitting"].append([round(float(X[0]), 4), round(float(X[1]), 4)])
            else:
                add("same_service_crossing", X, layer=li, handle=pipes[i]["h"], other_handle=pipes[j]["h"])
        # an overlap pair is found from both halves; keep one per location
        uniq, keep = set(), []
        for s in issues:
            k = (s["type"], round(s["xy"][0] / tol), round(s["xy"][1] / tol))
            if k not in uniq:
                uniq.add(k); keep.append(s)
        issues[:] = keep
    info["symbol_strokes"] = [n_sym]
    return issues, info


def out_dir(v, end):
    d = (v[-1] - v[-2]) if end else (v[0] - v[1])
    n = np.linalg.norm(d)
    return d / n if n else d


def colinear_overlap(A, B, C, E, tol):
    u = B - A; L = np.linalg.norm(u)
    if L == 0 or np.linalg.norm(E - C) == 0:
        return 0.0
    u = u / L
    w = (E - C) / np.linalg.norm(E - C)
    if abs(u[0] * w[1] - u[1] * w[0]) > 0.009:               # > ~0.5 deg apart
        return 0.0
    n = np.array([-u[1], u[0]])
    if abs((C - A) @ n) > tol or abs((E - A) @ n) > tol:
        return 0.0
    c, e = sorted(((C - A) @ u, (E - A) @ u))
    return max(0.0, min(L, e) - max(0.0, c))


def readback(D, issues, spec, scale):
    """what is drawn (always) + requested vs actual for every spec item"""
    length = defaultdict(float); count = Counter()
    for p in D["pipes"]:
        length[p["layer"]] += float(np.sum(np.linalg.norm(np.diff(p["pts"], axis=0), axis=1))) / scale
        count[p["layer"]] += 1
    drawn = dict(pipe_length_m={k: round(v, 2) for k, v in sorted(length.items())}, pipe_entities=dict(count),
                 blocks=dict(D["blocks"].most_common()), texts=len(D["texts"]))
    rows = []

    def cmp(what, req, act):
        if isinstance(req, dict):
            ok = (req.get("min", -math.inf) <= act <= req.get("max", math.inf))
        else:
            ok = act == req
        rows.append(dict(what=what, requested=req, actual=act, ok=bool(ok)))

    by = Counter(s["type"] for s in issues)
    for k in spec.get("expect_zero", ERRORS):
        cmp(f"issues:{k}", 0, by.get(k, 0))
    for name, req in spec.get("blocks", {}).items():
        cmp(f"block:{name}", req, D["blocks"].get(name, 0))
    for layer, req in spec.get("layer_length_m", {}).items():
        cmp(f"length:{layer}", req, round(length.get(layer, 0.0), 2))
    for t in spec.get("texts", []):
        rx = re.compile(t["regex"]); lay = t.get("layer", "*")
        n = sum(1 for L, s in D["texts"] if fnmatch.fnmatchcase(L, lay) and rx.search(s or ""))
        cmp(f"text:/{t['regex']}/@{lay}", {k: t[k] for k in ("min", "max") if k in t} or t.get("count", 1), n)
    return drawn, rows


def tag_new(issues, base, scale, r=0.05):
    """issue is 'old' when the baseline has the same type within r metres"""
    idx = defaultdict(list)
    for s in base:
        idx[s["type"]].append(s["xy"])
    trees = {k: cKDTree(np.array(v)) for k, v in idx.items()}
    for s in issues:
        T = trees.get(s["type"])
        s["new"] = not (T is not None and T.query(s["xy"])[0] <= r * scale)


def plot(D, issues, info, png, closeups, scale, show=()):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    col = {"cross_service_touch": "#d00000", "same_service_crossing": "#c000c0", "near_miss": "#ff8c00",
           "dangling": "#e00000", "overlap": "#0060ff", "zero_length": "#00a0a0", "bare_tee": "#a0a000"}
    pal = ["#1f77b4", "#d62728", "#2ca02c", "#9467bd", "#8c564b"]
    lc = {L: pal[n % len(pal)] for n, L in enumerate(sorted({p["layer"] for p in D["pipes"]}))}
    from matplotlib.collections import LineCollection
    fs, fo = D["fit"][0], D["oth"][0]
    ps = {L: np.concatenate([pipe_segs([p])[0] for p in D["pipes"] if p["layer"] == L]) for L in lc}

    def draw(ax, lw, box=None):
        def clip(s):
            if box is None or not len(s):
                return s
            x0, y0, x1, y1 = box
            m = ((s[:, :, 0].max(1) >= x0) & (s[:, :, 0].min(1) <= x1) &
                 (s[:, :, 1].max(1) >= y0) & (s[:, :, 1].min(1) <= y1))
            return s[m]
        ax.add_collection(LineCollection(clip(fo), colors="#dddddd", linewidths=lw * 0.5))
        for L, s in ps.items():
            ax.add_collection(LineCollection(clip(s), colors=lc[L], linewidths=lw, label=L))
        ax.add_collection(LineCollection(clip(fs), colors="#555555", linewidths=lw * 0.6))
        ax.autoscale_view(); ax.set_aspect("equal"); ax.axis("off")

    def marks(ax, ms):
        for k in SEVERITY:
            pts = [s["xy"] for s in issues if s["type"] == k]
            if pts:
                pts = np.array(pts)
                ax.scatter(pts[:, 0], pts[:, 1], s=ms, facecolors="none", edgecolors=col[k], lw=1.5,
                           label=f"{k} ({len(pts)})", zorder=5)

    fig, ax = plt.subplots(figsize=(16, 11))
    draw(ax, 0.3); marks(ax, 120)
    if issues:
        ax.legend(loc="upper right", fontsize=9)
    ax.set_title(f"DRC  {len(issues)} issues  (layers: {', '.join(D['layers'])})")
    fig.savefig(png, dpi=150, bbox_inches="tight"); plt.close(fig)
    out = [png]
    base = os.path.splitext(png)[0]
    order = sorted((s for s in issues if not show or s["type"] in show), key=lambda s: SEVERITY.index(s["type"]))
    for n, s in enumerate(order[:closeups]):
        x, y = s["xy"]; r = 1.0 * scale
        fig, ax = plt.subplots(figsize=(6, 6))
        draw(ax, 1.2, (x - r, y - r, x + r, y + r)); marks(ax, 400)
        ax.set_xlim(x - r, x + r); ax.set_ylim(y - r, y + r)
        extra = f"  gap {s['gap_m']} m" if "gap_m" in s else ""
        ax.set_title(f"#{n + 1} {s['type']}  {s.get('layer', '')}  h={s.get('handle', '')}{extra}", fontsize=9)
        f = f"{base}_{n + 1:02d}.png"; fig.savefig(f, dpi=130, bbox_inches="tight"); plt.close(fig); out.append(f)
    return out


def run(path, a):
    doc_units = ezdxf.readfile(path).header.get("$INSUNITS", 0) if a.scale is None else None
    scale = a.scale if a.scale is not None else UNITS.get(doc_units, 1.0)
    D = load(path, a, scale)
    issues, info = check(D, a, scale)
    return D, issues, info, scale


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dxf")
    ap.add_argument("--layers", required=True, help="pipe layers, one per service (wildcards ok)")
    ap.add_argument("--fit-layers", default="", help="extra layers whose geometry counts as fittings/valves")
    ap.add_argument("--scale", type=float, default=None, help="drawing units per metre")
    ap.add_argument("--tol", type=float, default=0.003, help="m: ends closer than this are connected")
    ap.add_argument("--near", type=float, default=0.05, help="m: free end this close to something = near-miss")
    ap.add_argument("--fit-max", type=float, default=1.0,
                    help="m: fittings up to this size also connect any pipe end inside their outline")
    ap.add_argument("--stub-max", type=float, default=0.20,
                    help="m: a pipe this short, on a fitting at one end and free at the other = fixture stub")
    ap.add_argument("--min-pipe", type=float, default=0.10,
                    help="m: a pipe-layer stroke shorter than this that cuts across a pipe is a symbol")
    ap.add_argument("--gap-ok", default="", help="m,m: accepted gap between two collinear ends (B.V symbol)")
    ap.add_argument("--window", default="", help="x0,y0,x1,y1 in drawing units: check only this area")
    ap.add_argument("--spec", default="", help="readback spec JSON")
    ap.add_argument("--baseline", default="", help="the user's file as received: tag issues new / old")
    ap.add_argument("--out", default="", help="report JSON")
    ap.add_argument("--png", default="", help="overview image (+ close-ups <name>_NN.png)")
    ap.add_argument("--closeups", type=int, default=6)
    ap.add_argument("--show", default="", help="close-ups only for these issue types (comma list)")
    a = ap.parse_args()

    D, issues, info, scale = run(a.dxf, a)
    if a.baseline:
        _, base, _, _ = run(a.baseline, a)
        tag_new(issues, base, scale)
    spec = json.load(open(a.spec, encoding="utf-8")) if a.spec else {}
    drawn, rows = readback(D, issues, spec, scale)

    by = Counter(s["type"] for s in issues)
    print(f"DRC {os.path.basename(a.dxf)}  scale={scale:g} units/m  pipes={len(D['pipes'])}  "
          f"fitting segs={len(D['fit'][0])}")
    for k in SEVERITY:
        n = by.get(k, 0)
        new = sum(1 for s in issues if s["type"] == k and s.get("new")) if a.baseline else None
        print(f"  {k:24s} {n:5d}" + (f"   new {new}" if new is not None else ""))
    for k, v in info.items():
        print(f"  ({k:22s} {v[0] if k == 'symbol_strokes' else len(v):5d})")
    print("  drawn length m:", drawn["pipe_length_m"])
    bad = [r for r in rows if not r["ok"]]
    print(f"  readback: {len(rows) - len(bad)}/{len(rows)} ok" + "".join(
        f"\n    FAIL {r['what']}: requested {r['requested']}, drawn {r['actual']}" for r in bad))
    rep = dict(file=a.dxf, scale=scale, args=vars(a), counts=dict(by), info={k: v for k, v in info.items()},
               readback=rows, drawn=drawn, issues=sorted(issues, key=lambda s: SEVERITY.index(s["type"])))
    if a.out:
        json.dump(rep, open(a.out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print("  report:", a.out)
    if a.png:
        show = [x for x in a.show.split(",") if x]
        print("  images:", *plot(D, issues, info, a.png, a.closeups, scale, show), sep="\n    ")


if __name__ == "__main__":
    main()
