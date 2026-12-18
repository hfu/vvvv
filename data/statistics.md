# Results — what this work adds to the map

*The numbers, in one page. Counted on 2026-12-18 from the proposal
files in this repository, after the B-sector replacement (PR #14).
How we worked: [METHODOLOGY.md](../METHODOLOGY.md).*

## The main number

**147 buildings get a `building:levels` value from this work.**

- 147 proposals, for 147 different OpenStreetMap buildings. No
  building appears twice.
- None of the 147 has a `building:levels` value in OpenStreetMap
  today. All 147 are new values, not changes.
- Confidence: **124 high, 23 medium**.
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
| **Proposals (the output)** | **147 buildings** |
| Queue items (held back, each with a reason) | 139 |

Why does 399 become 147? Two reasons. First, two teams read many of
the same buildings, and agreed. Second, the queue rules held the
unclear readings back. No reading is lost: all of them are in the
match files, and all held-back items are in the queue, with a reason.

## Proposals by sector

| Sector | Sheets (teams) | Level readings inside a building | Proposals | Queue |
|---|---|---|---|---|
| A1 | team 0 | 15/17 (old fit, kept) | 11 | 7 |
| A2 | teams 0, 3 | 30/40 (old fit, kept) | 25 | 13 |
| A3 | teams 3, 4 | 21/31 (old fit, kept) | 7 | 31 |
| A4 | team 4 | 10/15 (old fit, 1 control point) | 3 | 16 |
| B1 | team 1 | 62/77 | 48 | 23 |
| B2 | teams 0, 2 | 49/52 | 9 | 11 |
| B3 | team 5 | 36/45 | 18 | 18 |
| B4 | teams 5, 6 | 55/63 | 26 | 20 |
| **Total** | 12 sheets | | **147** | **139** |

The B sectors use the seam-grid model (PR #14, 2026-12-12). The old
"fit error in metres" column is gone: its definition was not
recorded. The inside-rate is from `data/georef/README.md`. A sectors
keep the old fit (kept on purpose, work is in progress there); their
rates are the old-model values from the same file.

## Floor counts of the 147 proposals

| Floors | 1 | 2 | 3 | 4 | 5 | 6 | 7+ |
|---|---|---|---|---|---|---|---|
| Buildings | 20 | 50 | 34 | 34 | 8 | 1 | 0 |

Mean: 2.75 floors. The highest proposed value is 6. Every reading
above the local limit of about seven floors went to the queue.

## The review queue: 139 items, by reason

| Reason | Items |
|---|---|
| Floor-count reading that landed outside every building (we record the nearest building and the distance) | 62 |
| Two readings for one building that do not agree | 25 |
| Reading we could not read, or not a number | 20 |
| Name written on a building (information, not a floor count) | 19 |
| Building outline drawn on a building | 3 |
| "8-like" glyph, still not settled after checking both teams | 3 |
| Note or use written on a building (information, not a floor count) | 2 |
| Building drawn by hand; no building in OpenStreetMap at that place | 2 |
| Reading of 10, above the local 7-floor limit | 1 |
| Two sectors disagree (Culture Hall, way 39349930: 4 vs 1) | 1 |
| OpenStreetMap already has a different value | 1 |

Some queue items can still become inputs. An editor can check them by
eye, with the sheet and the map side by side. Many near-miss readings
are only a few metres from a building edge.

**How these numbers are made.** Run `python3 scripts/make_statistics.py`.
It counts the proposal files and groups the free-text queue reasons
by fixed rules (written in the script). The 2026-12-02 version of
this page was counted by hand; its grouping rules were not kept, so
the groups above are a re-creation and not an exact copy. The old
note "43 queue readings sit on a building no proposal covers" is
removed: its rule was not recorded.

## How we count

- Notes like `6+1` count as their **sum**. Two teams confirm this:
  where both read the same building on their own, team 3's `1+4`
  matches team 4's `5` (sector A3).
- Some teams wrote one total; others wrote a split (`3+1`). We set
  one value per building. We never average the two ways.
- We merged all sectors before counting. That is how we caught the
  one conflict across sectors (the Culture Hall, above). Neither
  value is proposed.
