# Statistics — what this material adds to the map

*Compiled 2026-12-02 from the transcription CSVs and the per-sector
proposal files in this repository. Method: [METHODOLOGY.md](../METHODOLOGY.md).*

## Headline

**118 buildings** receive a `building:levels` value from this material.

- 118 proposals, 118 distinct OSM buildings — no duplicates, and every
  one of them currently has **no** `building:levels` in OSM, so all 118
  are new values, not edits.
- Confidence: **97 high, 21 medium**.
- Nothing of 7 floors or more is proposed. Readings of 8+, unreadable
  glyphs and conflicting witnesses were all held back into the review
  queue (see below), in line with the local height limit of about
  7 floors noted in the field.

## The funnel

| Stage | Count |
|---|---|
| Annotated sheets transcribed | 12 |
| Annotations transcribed (all types) | 504 |
| …of which floor-count readings | 399 |
| Floor-count proposals (this work's output) | **118 buildings** |
| Review-queue items (held back, with reasons) | 210 |

The drop from 399 readings to 118 proposals is mostly witnesses
agreeing with each other (two teams read many of the same buildings),
plus the queue rules below. It is not lost data: every reading is in
the match files, and every held-back item is in the queue with a reason.

## Proposals by sector

| Sector | Sheets (teams) | Fit RMS | Proposals | Queue |
|---|---|---|---|---|
| A1 | team 0 | 4.4 m | 11 | 7 |
| A2 | teams 0, 3 | 5.1 m | 25 | 13 |
| A3 | teams 3, 4 | 3.9 m | 7 | 31 |
| A4 | team 4 | — (1 control point) | 3 | 16 |
| B1 | team 1 | 4.7 m | 21 | 51 |
| B2 | teams 0, 2 | 5.8 m | 16 | 18 |
| B3 | team 5 | 6.9 m | 10 | 37 |
| B4 | teams 5, 6 | 3.2 m | 25 | 37 |
| **Total** | 12 sheets | | **118** | **210** |

## Floor-count distribution of the 118 proposals

| Floors | 1 | 2 | 3 | 4 | 5 | 6 | 7+ |
|---|---|---|---|---|---|---|---|
| Buildings | 18 | 37 | 29 | 23 | 10 | 1 | 0 |

Mean 2.77 floors. The single 6 is the highest value proposed; every
reading above the local ~7-floor limit was treated as suspect and
queued instead.

## What is in the review queue (210 items)

| Reason | Items |
|---|---|
| Floor-count reading that landed off a building polygon (near-miss; nearest building and distance recorded) | 117 |
| Name annotation matched to a building (information, not a level) | 35 |
| Conflicting readings for one building (witness or counting-convention conflicts) | 22 |
| Unreadable / non-numeric reading on a building | 15 |
| Note / use annotation on a building (information, not a level) | 10 |
| Outline annotation on a building | 4 |
| "8-like" exception glyph, unresolved after cross-check | 3 |
| Hand-drawn building with no OSM building at that position | 2 |
| Cross-sector disagreement (Culture Hall, way 39349930: 4 vs 1) | 1 |
| OSM already records a different value | 1 |

Some queue items can still become inputs after an editor's visual
check — the near-misses are mostly a few metres from a polygon edge,
and 43 queued readings already sit on a building that no proposal
covers. They are not counted in the 118 because the material alone
does not settle them; an editor looking at the sheet snippet and the
map together can.

## Counting conventions behind these numbers

- Composite notations (`6+1`, `3+1`, …) count as their **sum** — the
  convention the two-team sectors confirmed independently
  (team 3's `1+4` = team 4's `5` in A3).
- Where two teams used different counting conventions for the same
  building (notably B4: single totals vs composite splits), the
  building was normalised per-building, never averaged.
- One building, one value: proposals were merged across sectors
  before counting, which is how the single cross-sector conflict
  (Culture Hall) was caught and demoted to the queue.
