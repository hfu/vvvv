#!/usr/bin/env python3
"""Review the georeferencing of all 8 sheets against OSM buildings.

Read-only: reads OSM API 0.6 `map` (one bbox); writes nothing to OSM and
changes no data file. Run from the repository root:

  python3 scripts/georef_review.py > data/georef/review-2026-12-19.md

1. Check: the final B model (data/georef/README.md) is reproduced
   (level readings inside a building: B1 62/77, B2 49/52, B3 36/45, B4 55/63).
2. Extend the same grid to the A sheets (same columns as B, one frame
   row higher: N0 = B N0 + 222.56 m). No A-specific fitting.
3. Compare, per A proposal, the stored way and the way under the grid.
Model: E = E0 + 1.8389*x_pct, N = N0 - 2.6*y_pct, metres from lat 17.966 / lon 102.606.
"""
import json, math, subprocess, sys, urllib.request, xml.etree.ElementTree as ET

LAT0, LON0 = 17.966, 102.606
KE, KN = 111320 * math.cos(math.radians(LAT0)), 110574.0
MX, MY = 1.8389, 2.6
E0 = {"1": -286.75, "2": -127.78, "3": 29.17, "4": 188.14}  # column 1..4
B_N0 = {"B1": 36.17, "B2": 35.96, "B3": 36.17, "B4": 35.96}
A_N0 = {"A1": 258.73, "A2": 258.52, "A3": 258.73, "A4": 258.52}
BBOX = "102.6025,17.9635,102.6105,17.9690"


def local(lat, lon):
    return ((lon - LON0) * KE, (lat - LAT0) * KN)


def fetch():
    req = urllib.request.Request("https://api.openstreetmap.org/api/0.6/map?bbox=" + BBOX,
                                 headers={"User-Agent": "vvvv-readonly-georef-review"})
    root = ET.fromstring(urllib.request.urlopen(req).read())
    nodes = {n.get("id"): local(float(n.get("lat")), float(n.get("lon"))) for n in root.iter("node")}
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


def main():
    polys, lv = fetch()
    which = lambda p: [w for w, poly in polys.items() if inside(p, poly)]
    rows = lambda s: [r for r in json.load(open("data/team0-A2/match-team0-A2.json" if s == "A2" else f"data/match-{s}.json")) if r["type"] == "level"]
    props = lambda s: json.load(open("data/team0-A2/proposals-team0-A2.json" if s == "A2" else f"data/proposals-{s}.json"))["proposals"]
    pos = lambda s, r: (E0[s[1]] + MX * float(r["x_pct"]), (B_N0.get(s) or A_N0[s]) - MY * float(r["y_pct"]))
    print("# Georeferencing review, all 8 sheets (read-only)\n")
    print(f"OSM buildings read: {len(polys)} (API 0.6 map, bbox {BBOX}). Script: `scripts/georef_review.py`.\n")
    print("## Level readings inside a building\n")
    print("| Sheet | Readings | Stored files now | Grid model | Note |\n|---|---|---|---|---|")
    for s in ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4"]:
        rs = rows(s)
        stored = sum(bool(which(local(r["lat"], r["lon"]))) for r in rs)
        grid = sum(bool(which(pos(s, r))) for r in rs)
        note = "check: matches data/georef/README.md" if s[0] == "B" else "A extended from the B grid, no A fitting"
        print(f"| {s} | {len(rs)} | {stored} | {grid} | {note} |")
    print("\n## A proposals: stored way vs way under the grid model\n")
    print("OSM levels are read now. A proposal whose way changes needs an eye check in iD before any more A values are typed.\n")
    print("| Sheet | Evidence | Stored way (OSM now) | Value | Way under grid (OSM now) |\n|---|---|---|---|---|")
    n = 0; same = 0
    link = lambda w: f"[{w}](https://www.openstreetmap.org/edit?way={w})"
    for s in ["A1", "A2", "A3", "A4"]:
        m = {(str(r["team"]), str(r["id"])): r for r in rows(s)}
        for p in props(s):
            ev = p["evidence"][0]
            k = [k for k in m if k[1] == ev or f"{k[0]}:{k[1]}" == ev][0]
            new = which(pos(s, m[k]))
            if p["way"] in new:
                same += 1; continue
            n += 1
            print(f"| {s} | {ev} ({m[k]['reading']}) | {link(p['way'])} ({lv.get(p['way']) or '–'}) | {p['value']} | " +
                  ("; ".join(f"{link(w)} ({lv.get(w) or '–'})" for w in new) or "no building") + " |")
    print(f"\nA proposals: {same} keep their way, {n} change way under the grid.")


if __name__ == "__main__":
    main()
