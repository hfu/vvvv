#!/usr/bin/env python3
"""Rebuild match + proposals for sheets with the seam-grid model (PR #14).

Read-only toward OpenStreetMap (API 0.6 `map`, one bbox). Run from the
repository root:

  python3 scripts/rebuild_sector.py check B1 B2 B3 B4 A1 A2 A3 A4
      Rebuild each sector from its stored match rows (ways as stored) and
      compare with the stored proposals/queue. Shows how well the rules
      here reproduce the files.
  python3 scripts/rebuild_sector.py write A1 A2 A3 A4
      Recompute lat/lon/ways with the grid model and write
      data/match-<S>.json (A2: data/team0-A2/match-team0-A2.json) and
      data/proposals-<S>.json (A2: data/team0-A2/proposals-team0-A2.json).

Model (data/georef/README.md): E = E0 + 1.8389*x_pct, N = N0 - 2.6*y_pct,
metres from lat 17.966 / lon 102.606. E0 per column, N0 per row.
Rules (re-created from the stored files; the originals were not kept):
see build().
"""
import json, math, re, sys, urllib.request, xml.etree.ElementTree as ET
from collections import defaultdict, OrderedDict

LAT0, LON0 = 17.966, 102.606
KE, KN = 111320 * math.cos(math.radians(LAT0)), 110574.0
MX, MY = 1.8389, 2.6
ORIGIN = {  # sector: (E0, N0)
    "A1": (-286.75, 258.73), "A2": (-127.78, 258.52), "A3": (29.17, 258.73), "A4": (188.14, 258.52),
    "B1": (-286.75, 36.17), "B2": (-127.78, 35.96), "B3": (29.17, 36.17), "B4": (188.14, 35.96)}
BBOX = "102.6025,17.9635,102.6105,17.9690"
NEAR_MAX = 10.0  # metres; stored files show nearest up to 7.1 m, none between 7.1 and 13.8
SECTORS = ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4"]
GEOREF = "seam-grid-k10/9"
CONF = {"high": 2, "medium": 1, "low": 0}


def paths(s):
    return (("data/team0-A2/match-team0-A2.json", "data/team0-A2/proposals-team0-A2.json") if s == "A2"
            else (f"data/match-{s}.json", f"data/proposals-{s}.json"))


def tolocal(lat, lon): return ((lon - LON0) * KE, (lat - LAT0) * KN)
def tolatlon(e, n): return (LAT0 + n / KN, LON0 + e / KE)


def fetch():
    req = urllib.request.Request("https://api.openstreetmap.org/api/0.6/map?bbox=" + BBOX,
                                 headers={"User-Agent": "vvvv-readonly-rebuild"})
    root = ET.fromstring(urllib.request.urlopen(req).read())
    nodes = {n.get("id"): tolocal(float(n.get("lat")), float(n.get("lon"))) for n in root.iter("node")}
    polys, lv = {}, {}
    for w in root.iter("way"):
        t = {x.get("k"): x.get("v") for x in w.iter("tag")}
        if "building" in t:
            pts = [nodes[n.get("ref")] for n in w.iter("nd") if n.get("ref") in nodes]
            if len(pts) >= 4:
                polys[int(w.get("id"))] = pts
                lv[int(w.get("id"))] = t.get("building:levels")
    return polys, lv


def inside(p, poly):
    x, y = p
    c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def seg_dist(p, a, b):
    ax, ay = a; bx, by = b; px, py = p
    dx, dy = bx - ax, by - ay
    t = 0 if dx == dy == 0 else max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


def nearest(p, polys):
    best = (1e9, None)
    for w, poly in polys.items():
        d = min(seg_dist(p, a, b) for a, b in zip(poly, poly[1:]))
        if d < best[0]: best = (d, w)
    return best


def num(reading):
    """Numeric value of a level reading, or None. 'a+b' is the sum."""
    r = str(reading).strip()
    if re.fullmatch(r"\d+", r): return int(r)
    m = re.fullmatch(r"(\d+)\s*\+\s*(\d+)", r)
    return int(m.group(1)) + int(m.group(2)) if m else None


def build(sector, rows, osm_lv, polys, other_sector_props=None):
    """rows: match rows (with 'ways' as list of ints, lat, lon). Returns (proposals, queue)."""
    teams = {str(r["team"]) for r in rows}
    key = (lambda r: f"{r['team']}:{r['id']}") if len(teams) > 1 else (lambda r: str(r["id"]))
    props, qgroup, qnear, qannot = [], [], [], []
    groups = OrderedDict()
    for r in rows:
        if r["type"] == "level" and r["ways"]:
            groups.setdefault(int(r["ways"][0]), []).append(r)
    for w in sorted(groups):
        g = groups[w]
        first = g[0]
        ids = ",".join(key(r) for r in g)
        reading = "; ".join(f"{r['reading']} (team {r['team']})" for r in g)
        base = {"way": w, "id": ids, "reading": reading, "lat": first["lat"], "lon": first["lon"]}
        vals = [num(r["reading"]) for r in g]
        if any(v is None for v in vals):
            exc = any("8-like" in str(r["reading"]) for r in g)
            qgroup.append({**base, "reason": "exception glyph (8-like); held for cross-check with team3" if exc
                           else "unreadable / non-numeric level reading on this building"})
        elif len(set(vals)) > 1:
            qgroup.append({**base, "reason": "conflicting level readings for one OSM building (witness conflict or printed subdivision)"})
        elif vals[0] >= 8:
            qgroup.append({**base, "reason": f"reading of {vals[0]} exceeds the local 7-floor prior; exception, editor to verify"})
        else:
            v = vals[0]
            cur = osm_lv.get(w)
            if cur and cur != str(v):
                qgroup.append({**base, "reason": f"OSM already records building:levels={cur}; field reading is {v}"})
            else:
                conf = min((r["confidence"] for r in g), key=lambda c: CONF.get(c, 0))
                props.append({"way": w, "value": str(v), "conf": conf, "evidence": [key(r) for r in g],
                              "lat": first["lat"], "lon": first["lon"], "current": None, "sector": sector})
    for r in rows:
        if r["type"] == "level" and not r["ways"]:
            d, nw = nearest(tolocal(r["lat"], r["lon"]), polys)
            txt = "no building polygon at this position"
            q = {"id": key(r), "reading": str(r["reading"]), "lat": r["lat"], "lon": r["lon"]}
            if d <= NEAR_MAX:
                txt += f" (nearest building way {nw}, {d:.1f} m away)"
            q["reason"] = txt
            qnear.append(q)
        elif r["type"] in ("name", "note", "outline") and r["ways"]:
            qannot.append({"way": int(r["ways"][0]), "id": key(r), "reading": str(r["reading"]),
                           "lat": r["lat"], "lon": r["lon"],
                           "reason": f"{r['type']} annotation on this building (not a level): {r['comment']}"})
        elif r["type"] == "outline" and not r["ways"]:
            qannot.append({"id": key(r), "reading": str(r["reading"]), "lat": r["lat"], "lon": r["lon"],
                           "reason": "hand-drawn building outline with no OSM building at this position"})
    queue = qgroup + [dict(q, sector=sector) if "sector" not in q else q for q in qnear + qannot]
    return props, queue


def load_rows(s):
    rows = json.load(open(paths(s)[0]))
    for r in rows:
        r["ways"] = [int(w) for w in r.get("ways", [])]
    return rows


def regrid(s, rows, polys):
    e0, n0 = ORIGIN[s]
    for r in rows:
        x, y = float(r["x_pct"]), float(r["y_pct"])
        e, n = e0 + MX * x, n0 - MY * y
        r["lat"], r["lon"] = [round(v, 6) for v in tolatlon(e, n)]
        r["ways"] = [w for w, poly in polys.items() if inside((e, n), poly)]
        r["sx"], r["sy"] = x, y
        r["georef"] = GEOREF
    return rows


def cross_sector(allp, allq):
    """Same way proposed in two sectors with different values -> queue, no proposal."""
    byway = defaultdict(list)
    for s, ps in allp.items():
        for p in ps: byway[p["way"]].append((s, p))
    for w, lst in byway.items():
        if len(lst) > 1 and len({p["value"] for _, p in lst}) == 1:
            # same value from two sheets: one row; the other sheet's notes join the evidence as "<sector>:<id>"
            s0, p0 = lst[0]
            for s, p in lst[1:]:
                p0["evidence"] += [f"{s}:{e}" for e in p["evidence"]]
                allp[s].remove(p)
            continue
        if len({p["value"] for _, p in lst}) > 1:
            first = lst[0][1]
            desc = "; ".join(f"{p['value']} (sector {s})" for s, p in lst)
            s0 = lst[0][0]
            allq[s0].append({"way": w, "id": ",".join(",".join(p["evidence"]) for _, p in lst), "reading": desc,
                             "lat": first["lat"], "lon": first["lon"],
                             "reason": "cross-sector disagreement: two sector sheets propose different values for this building; editor to decide",
                             "sector": s0})
            for s, p in lst: allp[s].remove(p)


def canon_p(p): return (p["way"], p["value"], p["conf"], tuple(p["evidence"]))
def canon_q(q): return (q.get("way"), q["id"], q["reason"].split(" (nearest")[0][:60])


def main():
    mode, secs = sys.argv[1], sys.argv[2:]
    polys, lv = fetch()
    print(f"OSM buildings: {len(polys)}")
    allp, allq, allrows = {}, {}, {}
    for s in secs:
        rows = load_rows(s)
        if mode == "write":
            rows = regrid(s, rows, polys)
        props, queue = build(s, rows, lv, polys)
        allp[s], allq[s], allrows[s] = props, queue, rows
    if mode == "check":
        for s in secs:
            sp = json.load(open(paths(s)[1]))
            a, b = {canon_p(p) for p in allp[s]}, {canon_p(p) for p in sp["proposals"]}
            qa, qb = {canon_q(q) for q in allq[s]}, {canon_q(q) for q in sp["queue"]}
            print(f"{s}: proposals built {len(a)} stored {len(b)} same {len(a & b)}; queue built {len(qa)} stored {len(qb)} same {len(qa & qb)}")
            for x in sorted(a - b, key=str): print("   only built P", x)
            for x in sorted(b - a, key=str): print("   only stored P", x)
            for x in sorted(qa - qb, key=str): print("   only built Q", x)
            for x in sorted(qb - qa, key=str): print("   only stored Q", x)
    else:
        # cross-sector check against every other sector's stored proposals
        loaded = {}
        for s in SECTORS:
            if s not in allp:
                d = json.load(open(paths(s)[1])); allp[s] = d["proposals"]; allq[s] = d["queue"]; loaded[s] = len(d["proposals"])
        order = {s: i for i, s in enumerate(SECTORS)}
        allp = dict(sorted(allp.items(), key=lambda kv: order[kv[0]])); allq = dict(sorted(allq.items(), key=lambda kv: order[kv[0]]))
        cross_sector(allp, allq)
        for s in loaded:
            if len(allp[s]) != loaded[s] or any(":" in e and e.split(":")[0] in SECTORS for p in allp[s] for e in p["evidence"]):
                mp, pp = paths(s)
                json.dump({"proposals": allp[s], "queue": allq[s]}, open(pp, "w"), ensure_ascii=False, indent=1); open(pp, "a").write("\n")
                print(s, "changed by cross-sector check: proposals", loaded[s], "->", len(allp[s]))
        for s in secs:
            mp, pp = paths(s)
            json.dump(allrows[s], open(mp, "w"), ensure_ascii=False, indent=1); open(mp, "a").write("\n")
            json.dump({"proposals": sorted(allp[s], key=lambda p: p["way"]), "queue": allq[s]},
                      open(pp, "w"), ensure_ascii=False, indent=1); open(pp, "a").write("\n")
            print(s, "proposals", len(allp[s]), "queue", len(allq[s]))


if __name__ == "__main__":
    main()
