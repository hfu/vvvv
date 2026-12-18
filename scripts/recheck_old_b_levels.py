#!/usr/bin/env python3
"""List B-sector ways that carry building:levels in OSM but were proposed
only under the OLD georeferencing (before PR #14), with where the same
handwritten note falls under the new model.

Read-only: reads OSM API 0.6 `ways`; writes nothing to OSM.
Run from the repository root:  python3 scripts/recheck_old_b_levels.py > data/georef/recheck-old-b-levels.md
Old files are read from git (commit 224fa7d^, the last pre-replacement state).
"""
import json, subprocess, urllib.request, xml.etree.ElementTree as ET

OLD = "224fa7d^"
SECT = ["B1", "B2", "B3", "B4"]


def git_json(path):
    return json.loads(subprocess.check_output(["git", "show", f"{OLD}:{path}"]))


def key(r, sec):
    return r["id"] if sec in ("B1", "B3") else f"{r['team']}:{r['id']}"


def osm_ways(ids):
    out = {}
    ids = sorted(ids)
    for i in range(0, len(ids), 100):
        u = "https://api.openstreetmap.org/api/0.6/ways?ways=" + ",".join(map(str, ids[i:i + 100]))
        req = urllib.request.Request(u, headers={"User-Agent": "vvvv-readonly-recheck"})
        for w in ET.fromstring(urllib.request.urlopen(req).read()).iter("way"):
            t = {x.get("k"): x.get("v") for x in w.iter("tag")}
            out[int(w.get("id"))] = (t.get("building:levels"), w.get("timestamp", "")[:10], w.get("version"))
    return out


def main():
    old_p, new_p, new_q, new_m, old_m = {}, {}, {}, {}, {}
    for s in SECT:
        for p in git_json(f"data/proposals-{s}.json")["proposals"]:
            old_p[p["way"]] = (s, p)
        d = json.load(open(f"data/proposals-{s}.json"))
        for p in d["proposals"]:
            new_p[p["way"]] = p
        for q in d["queue"]:
            if q.get("way"):
                new_q.setdefault(q["way"], []).append(q)
        for r in json.load(open(f"data/match-{s}.json")):
            new_m[(s, key(r, s))] = r
    all_ids = set(old_p) | set(new_p)
    osm = osm_ways(all_ids)
    target = [w for w in old_p if osm.get(w, (None,))[0] and w not in new_p]
    # also pull the ways the notes fall on now
    extra = set()
    rows = []
    counts = {}
    counts = {}
    for w in sorted(target):
        s, p = old_p[w]
        news = []
        for ev in p["evidence"]:
            r = new_m.get((s, ev))
            news.append((ev, r))
            if r:
                extra |= set(r["ways"])
        rows.append((w, s, p, news))
    osm.update(osm_ways(extra - set(osm)))

    def link(w):
        return f"[{w}](https://www.openstreetmap.org/edit?way={w})"

    print("# Re-check: B ways with building:levels in OSM, proposed only under the old fit\n")
    print("Made by `scripts/recheck_old_b_levels.py` (read-only OSM API). Nothing here edits OSM.")
    print("Each row: a building that has a value in OSM, and that was proposed from a note that")
    print("the new model (seam-grid, PR #14) places elsewhere. Check each in iD by eye.\n")
    print(f"{len(rows)} ways.\n")
    print("| Way (iD) | OSM now | Edited | Sector | Old note → value | Same note now falls on | Verdict |")
    print("|---|---|---|---|---|---|---|")
    for w, s, p, news in rows:
        lv, ts, ver = osm[w]
        notes = ", ".join(p["evidence"]) + f" → {p['value']}"
        where = []
        for ev, r in news:
            if not r:
                where.append(f"{ev}: no match row"); continue
            ws = r["ways"]
            if not ws:
                where.append(f"{ev}: no building"); continue
            parts = []
            for x in ws:
                st = []
                st.append(f"OSM {osm.get(x, (None,))[0] or '–'}")
                if x in new_p: st.append(f"proposal {new_p[x]['value']}")
                elif x in new_q: st.append("queue")
                parts.append(f"{link(x)} ({', '.join(st)})")
            where.append(f"{ev} ({r['reading']}): " + "; ".join(parts))
        # verdict: does any note still land on this way with a reading equal to OSM?
        support = any(r and w in r["ways"] and r["reading"] == lv for _, r in news)
        if support:
            verdict = "OK: a note with the same reading still lands on this building"
        else:
            verdict = "CHECK in iD: no note with this value lands here now"
            if p["value"] != lv:
                verdict += f" (OSM {lv} differs from old proposal {p['value']})"
        counts[support] = counts.get(support, 0) + 1
        print(f"| {link(w)} | {lv} | {ts} v{ver} | {s} | {notes} | {'<br>'.join(where)} | {verdict} |")
    print(f"\nOK: {counts.get(True, 0)}. CHECK: {counts.get(False, 0)}.")


if __name__ == "__main__":
    main()
