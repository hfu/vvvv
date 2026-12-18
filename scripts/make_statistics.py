#!/usr/bin/env python3
"""Count proposals and queue items for data/statistics.md.

Run from the repository root:  python3 scripts/make_statistics.py
Prints the numbers as Markdown tables. Paste them into
data/statistics.md and DESIGN.md. Nothing is written by this script.

Sources: data/proposals-<sector>.json (A1 A3 A4 B1-B4) and
data/team0-A2/proposals-team0-A2.json (A2).
Queue reasons are free text; they are grouped by the rules in REASONS
(first match wins). The old 2026-12-02 table had no recorded rules,
so groups here are a re-creation, not an exact copy.
"""
import json, collections

SECTORS = ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4"]
REASONS = [  # (label, test on the lower-case reason text)
    ("Floor-count reading outside every building", lambda r: r.startswith("no building polygon")),
    ("Two readings for one building that do not agree", lambda r: r.startswith("conflicting level")),
    ("Reading we could not read, or not a number", lambda r: r.startswith("unreadable")),
    ("Name written on a building (not a floor count)", lambda r: r.startswith("name annotation")),
    ("Note or use written on a building (not a floor count)", lambda r: r.startswith("note annotation")),
    ("Building outline drawn on a building", lambda r: r.startswith("outline annotation")),
    ('"8-like" glyph, not settled', lambda r: r.startswith("exception glyph")),
    ("Reading above the local 7-floor limit", lambda r: "7-floor prior" in r),
    ("Building drawn by hand; none in OpenStreetMap there", lambda r: r.startswith("hand-drawn building")),
    ("Two sectors disagree", lambda r: r.startswith("cross-sector")),
    ("OpenStreetMap already has a different value", lambda r: r.startswith("osm already")),
]


def load(sec):
    path = "data/team0-A2/proposals-team0-A2.json" if sec == "A2" else f"data/proposals-{sec}.json"
    d = json.load(open(path))
    return d["proposals"], d["queue"]


def main():
    P, Q, rows = [], [], []
    for s in SECTORS:
        p, q = load(s)
        P += p; Q += q; rows.append((s, len(p), len(q)))
    ways = {p["way"] for p in P}
    print(f"proposals {len(P)} (different buildings {len(ways)}), queue {len(Q)}")
    print("with building:levels in OSM today:", sum(1 for p in P if p.get("current")))
    print("\n| Sector | Proposals | Queue |\n|---|---|---|")
    for s, a, b in rows:
        print(f"| {s} | {a} | {b} |")
    print(f"| **Total** | **{len(P)}** | **{len(Q)}** |")
    c = collections.Counter(p["conf"] for p in P)
    print("\nConfidence:", ", ".join(f"{c[k]} {k}" for k in ("high", "medium", "low") if c[k]))
    v = collections.Counter(int(p["value"]) for p in P)
    cols = list(range(1, 7)) + ["7+"]
    print("\n| Floors | " + " | ".join(map(str, cols)) + " |\n|" + "---|" * 8)
    print("| Buildings | " + " | ".join(str(v[k] if k != "7+" else sum(n for f, n in v.items() if f >= 7)) for k in cols) + " |")
    print(f"\nMean {sum(int(p['value']) for p in P)/len(P):.2f}, highest {max(v)}")
    by = collections.Counter(); other = []
    for q in Q:
        r = q["reason"].lower()
        for label, test in REASONS:
            if test(r):
                by[label] += 1; break
        else:
            other.append(q["reason"])
    print("\n| Reason | Items |\n|---|---|")
    for label, _ in REASONS:
        if by[label]:
            print(f"| {label} | {by[label]} |")
    if other:
        print(f"| UNGROUPED | {len(other)} |"); print(other)
    print("\nqueue items on a building that has a proposal:", sum(1 for q in Q if q.get("way") in ways))
    print("queue items on a building with no proposal (way known):",
          sum(1 for q in Q if q.get("way") and q["way"] not in ways))


if __name__ == "__main__":
    main()
