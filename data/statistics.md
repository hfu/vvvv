# Results — what this work adds to the map

*The numbers, in one page. Counted on 2026-12-02 from the reading
files and proposal files in this repository.
How we worked: [METHODOLOGY.md](../METHODOLOGY.md).*

## The main number

**118 buildings get a `building:levels` value from this work.**

- 118 proposals, for 118 different OpenStreetMap buildings. No
  building appears twice.
- None of the 118 has a `building:levels` value in OpenStreetMap
  today. All 118 are new values, not changes.
- Confidence: **97 high, 21 medium**.
- No value of 7 floors or more. Readings of 8 or more, glyphs we
  could not read, and readings where two teams disagreed all went to
  the review queue (below). Buildings here are at most about seven
  floors, so high readings are suspect.

## From paper to proposals

| Step | Count |
|---|---|
| Sheets with writing, read | 12 |
| Notes read (all kinds) | 504 |
| …of those, floor-count readings | 399 |
| **Proposals (the output)** | **118 buildings** |
| Queue items (held back, each with a reason) | 210 |

Why does 399 become 118? Two reasons. First, two teams read many of
the same buildings, and agreed. Second, the queue rules held the
unclear readings back. No reading is lost: all of them are in the
match files, and all held-back items are in the queue, with a reason.

## Proposals by sector

| Sector | Sheets (teams) | Fit error | Proposals | Queue |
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

## Floor counts of the 118 proposals

| Floors | 1 | 2 | 3 | 4 | 5 | 6 | 7+ |
|---|---|---|---|---|---|---|---|
| Buildings | 18 | 37 | 29 | 23 | 10 | 1 | 0 |

Mean: 2.77 floors. The highest proposed value is 6. Every reading
above the local limit of about seven floors went to the queue.

## The review queue: 210 items, by reason

| Reason | Items |
|---|---|
| Floor-count reading that landed outside every building (we record the nearest building and the distance) | 117 |
| Name written on a building (information, not a floor count) | 35 |
| Two readings for one building that do not agree | 22 |
| Reading we could not read, or not a number | 15 |
| Note or use written on a building (information, not a floor count) | 10 |
| Building outline drawn on a building | 4 |
| "8-like" glyph, still not settled after checking both teams | 3 |
| Building drawn by hand; no building in OpenStreetMap at that place | 2 |
| Two sectors disagree (Culture Hall, way 39349930: 4 vs 1) | 1 |
| OpenStreetMap already has a different value | 1 |

Some queue items can still become inputs. An editor can check them by
eye, with the sheet and the map side by side. Many near-miss readings
are only a few metres from a building edge. And 43 queue readings
already sit on a building that no proposal covers. We do not count
them in the 118: the paper alone does not settle them.

## How we count

- Notes like `6+1` count as their **sum**. Two teams confirm this:
  where both read the same building on their own, team 3's `1+4`
  matches team 4's `5` (sector A3).
- Some teams wrote one total; others wrote a split (`3+1`). We set
  one value per building. We never average the two ways.
- We merged all sectors before counting. That is how we caught the
  one conflict across sectors (the Culture Hall, above). Neither
  value is proposed.
