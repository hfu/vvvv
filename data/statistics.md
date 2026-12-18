# Results — what this work adds to the map

*The numbers, in one page. Counted on 2026-12-18 from the proposal
files in this repository, after the B-sector replacement (PR #14).
How we worked: [METHODOLOGY.md](../METHODOLOGY.md).*

## The main number

**153 buildings get a `building:levels` value from this work.**

- 153 proposals, for 153 different OpenStreetMap buildings. No
  building appears twice.
- Some of them already have the proposed value in OpenStreetMap: the
  organiser is typing them in. The review page reads this from OSM
  (it is the record of progress), so it is not counted here.
- Confidence: **127 high, 26 medium**.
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
| **Proposals (the output)** | **153 buildings** |
| Queue items (held back, each with a reason) | 133 |

Why does 399 become 153? Two reasons. First, two teams read many of
the same buildings, and agreed. Second, the queue rules held the
unclear readings back. No reading is lost: all of them are in the
match files, and all held-back items are in the queue, with a reason.

## Proposals by sector

| Sector | Sheets (teams) | Level readings inside a building | Proposals | Queue |
|---|---|---|---|---|
| A1 | team 0 | 17/17 | 13 | 4 |
| A2 | teams 0, 3 | 37/40 | 24 | 17 |
| A3 | teams 3, 4 | 28/31 | 9 | 27 |
| A4 | team 4 | 15/15 | 7 | 13 |
| B1 | team 1 | 62/77 | 48 | 23 |
| B2 | teams 0, 2 | 49/52 | 9 | 11 |
| B3 | team 5 | 36/45 | 17 | 18 |
| B4 | teams 5, 6 | 55/63 | 26 | 20 |
| **Total** | 12 sheets | | **153** | **133** |

All 8 sectors use the seam-grid model (B since PR #14, 2026-12-12;
A since 2026-12-19). The old "fit error in metres" column is gone:
its definition was not recorded. The inside-rates are from
`data/georef/README.md` and `scripts/rebuild_sector.py`.

## Floor counts of the 153 proposals

| Floors | 1 | 2 | 3 | 4 | 5 | 6 | 7+ |
|---|---|---|---|---|---|---|---|
| Buildings | 21 | 49 | 37 | 36 | 9 | 1 | 0 |

Mean: 2.78 floors. The highest proposed value is 6. Every reading
above the local limit of about seven floors went to the queue.

## The review queue: 133 items, by reason

| Reason | Items |
|---|---|
| Floor-count reading that landed outside every building (we record the nearest building and the distance) | 41 |
| Two readings for one building that do not agree | 27 |
| Name written on a building (information, not a floor count) | 25 |
| Reading we could not read, or not a number | 20 |
| OpenStreetMap already has a different value | 6 |
| "8-like" glyph, still not settled after checking both teams | 4 |
| Building outline drawn on a building | 3 |
| Note or use written on a building (information, not a floor count) | 3 |
| Building drawn by hand; no building in OpenStreetMap at that place | 2 |
| Reading of 10, above the local 7-floor limit | 1 |
| Two sectors disagree (Culture Hall, way 39349930: 4 vs 1) | 1 |

Name and note items are kept for A sectors only; the 12-12 B
replacement did not keep them (see `data/georef/README.md`).

Some queue items can still become inputs. An editor can check them by
eye, with the sheet and the map side by side. Many near-miss readings
are only a few metres from a building edge.

**How these numbers are made.** Run `python3 scripts/make_statistics.py`.
It counts the proposal files and groups the free-text queue reasons
by fixed rules (written in the script). The 2026-12-02 version of
this page was counted by hand; its grouping rules were not kept, so
the groups above are a re-creation and not an exact copy.

## How we count

- Notes like `6+1` count as their **sum**. Two teams confirm this:
  where both read the same building on their own, team 3's `1+4`
  matches team 4's `5` (sector A3).
- Some teams wrote one total; others wrote a split (`3+1`). We set
  one value per building. We never average the two ways.
- We merged all sectors before counting. That is how we caught the
  one conflict across sectors (the Culture Hall, above). Neither
  value is proposed.
