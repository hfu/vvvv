# From paper back to the map — methodology (living draft)

*Draft for publication in this repository (hfu/vvvv). Updated as the work
proceeds. Started 2026-12-01.*

## Background

On 19 November 2026, a field mapping workshop in Vientiane, Laos (JICA Laos
Office, WUCAS-related) sent participant teams out with printed paper maps
produced by [Zukaku](https://github.com/dwg7/zukaku) — a modern take on
Field Papers that deliberately omits Field Papers' scan-back round trip
(see dwg7/zukaku, CLAUDE.md: scan-back via QR codes is intentionally out of
scope). Participants wrote what they observed on the sheets — mainly
`building:levels`, plus shop names and notes — and the sheets were scanned
afterwards (`src/team0.pdf` … `team6.pdf`, served via GitHub Pages).

This project performs the missing return trip: turning the handwriting on
the scanned sheets back into OpenStreetMap data.

## Framing: assisted human editing, not automated editing

The upload to OSM is an ordinary edit by the workshop organiser under his
own account (hfu), who was present at the workshop and is responsible for
the result. AI agents assist with transcription, georeferencing and
matching; **nothing an agent produces is uploaded without the editor's
review**. Exceptions and low-confidence readings are never uploaded as-is;
they are resolved by cross-checks or dropped. This document is the public
record of how the data was produced.

## Pipeline

1. **Inventory.** Determine which pages actually carry annotations, by
   measuring ink density per page against the clean atlas (band < 200 grey,
   per-page baseline subtracted — a plain darkness threshold misses pencil).
   Result: 12 substantially annotated sector sheets; every sector covered
   by at least one team; 4 sectors covered by two teams (A2, A3, B2, B4).
   *Correction from the transcription stage:* ink density only triages
   attention — it must never decide that a sheet is empty. Two sheets the
   count classed as sparse (team 2's B2, team 6's B4) proved on reading to
   be complete surveys; team 6's B4 is the richest sheet of its sector.
   Every candidate sheet was therefore read in full at 300 dpi.
2. **Transcription.** Each annotated sheet is rendered at 300 dpi and read
   in overlapping crops. Every annotation is recorded with its position on
   the page (x %, y %), type (level / name / note / arrow / subdivision /
   outline / other), literal reading, confidence, and comment. Multiple
   agents (the organiser's assistant, and general-purpose agents such as
   Gemini / ChatGPT / Copilot given the same written instructions) can work
   page by page in parallel.
3. **Reading rules.** Ground floors only (as instructed at the workshop).
   A local prior: buildings in the survey area are at most 7 floors, so a
   reading of 8 or more is treated as an exception and re-examined, never
   entered. Both Arabic and Lao numerals appear (໑–໐); the Lao ໒ (2) is
   easily misread as "8". Readings are literal — no guessing; unreadable is
   recorded as "unsure".
4. **Cross-checks.** Where two teams surveyed the same sector, their
   readings are independent witnesses and are reconciled before use.
5. **Georeferencing.** Sheet positions are converted to coordinates with an
   affine transform fitted on street junctions identified in the OSM street
   graph (pilot: 6 junctions, residual RMS 5.1 m). Where the Zukaku page
   spec (picker state / JSON) is available, page extents are exact and this
   step reduces to scan alignment.
6. **Matching.** Each annotation point is tested against OSM building
   polygons (point-in-polygon). Points landing outside any polygon, and
   polygons receiving conflicting values, go to a human review queue with
   their distance/context — they are not silently snapped.
7. **Review and upload.** The editor reviews the proposed changes
   (way id, current value, proposed value, evidence) and uploads them
   himself, in per-sector changesets, with a changeset comment naming the
   workshop survey as the source. The working interface is a review page
   (one row per building: proposed value, confidence, evidence, status).
   Unreflected rows are red; each row links out to the iD editor for that
   building, where the editor enters the value under his own account; a
   row turns green once the value is reflected — the page can verify this
   against the live OSM API (the way's current `building:levels` equals
   the proposal). Each row also carries the evidence itself: a cropped
   image of the actual handwriting on the scanned sheet that the reading
   and confidence rest on, so the editor judges the digit with his own
   eyes, not the agent's number alone. A JOSM-ready file export is kept in mind as a bulk
   alternative, but the editor is not a JOSM user, so the page-plus-iD
   loop is the primary route.

## Pilot results (team 0, sector A2, 2026-12-01)

- 46 annotations: 36 numeric level readings (34 high confidence, 2 medium),
  4 exception glyphs, 4 shop names (RUBY, MIMI, Adidas, MANGO), 1 arrow,
  1 header mark.
- Georeferencing RMS 5.1 m from hand-picked junctions.
- 30 of 40 level annotations fall inside an OSM building polygon; all 4
  shop names match a building. The misses cluster at the sheet's north and
  south edges (outside the control-point hull) and at polygon edges —
  expected failure modes, handled by the review queue.
- One writer uses a recurring two-loop glyph that reads as "8" (4
  buildings). Under the 7-floor prior it is held as an exception; team 3's
  sheet of the same sector is the independent witness for resolving it.

**Cross-check (team 3, same sector, transcribed 2026-12-01; data in
`data/team3-A2/`):** the two witnesses agree on the plain cases (the
frontage row 3/3/3/3, among others) and disagree informatively on the
hard ones. The four exception glyphs resolved differently per building:
the Rue de Saigon building was given an 8-like glyph by team 3 as well,
independently — a genuinely high count is now a live hypothesis; the
RUBY building carries team 3's rotated note "6+1", a concrete
alternative (7); the south-block building is read by team 3 as a plain
4, uncorroborated as an 8; the fourth remains open. Other disagreements
(the Adidas building: 3 whole vs five parts of 4; a swapped 2/3 pair in
the MIMI block) are recorded in `transcription-team3-A2.md`. Two
independent transcriptions of one sector turned out to be worth more
than two transcriptions of two sectors: they calibrate each other.

## Corpus complete (2026-12-01)

All 12 annotated sheets are now transcribed (`data/`): the four
two-witness sectors (A2, A3, B2, B4) and the four single-witness
sectors (A1, A4, B1, B3). What the full corpus taught, beyond the pilot:

- **Cross-checks calibrate, again.** B2 is the cleanest pair: on
  buildings both teams recorded, there is not one conflicting value —
  a five-shop row agrees exactly (4/2/3/3/4) and at the same positions.
  A3 pairs a levels writer with a *use* writer (Hotel, Guest house,
  Spa, Parking, food garden): the sheets are complementary, not
  redundant, and the use labels are uploadable data in their own right.
- **Composite counts are sums.** Team 3's "1+4" and team 4's plain "5"
  land on the same A3 building, confirming that "a+b" notations are
  totals (which retroactively supports reading RUBY's "6+1" as 7).
  Where one writer counts plainly and another compositely on the same
  building (B4), the difference is a counting convention — rooftop or
  partial floors in or out — to be normalised per building by the
  editor, never averaged.
- **State is data.** Writers recorded Demolished and Vacant (team 6),
  "(under construction)" (teams 1 and 4), and their own uncertainty in
  words ("unsure", with arrows). One writer wrote "Construction" and
  crossed it out. Transcription keeps these as first-class rows; a
  levels-only pass would have proposed floor counts for a demolished
  building.
- **Writers drew buildings the basemap does not have.** A shop drawn on
  open ground in A4, two boxed buildings in B1 — surveyed reality that
  exists on no printed polygon. These go to the editor as candidate new
  footprints, not as level proposals.
- **Outliers stay flagged.** The 7-floor prior held almost everywhere
  (the A4 Hotel Building's main block is exactly 7). Against it stand a
  clearly written "10" with 9/6-like neighbours in B1, an "11"-like
  mark in A4, and a recurring loop glyph in B3's large buildings. All
  are recorded as read and flagged; none becomes a `building:levels`
  value without independent verification.

## Proposals for all sectors (2026-12-01)

The remaining seven sectors went through the same pipeline as the A2
pilot. Georeferencing reuses the pilot's atlas-wide linear part (the
print scale and rotation are the same on every page); each sector adds
a translation fitted from its own control points — junctions of named
streets identified in the OSM street graph and located on the sheet.
Per-sector files: `data/proposals-<sector>.json` (proposals + review
queue) and `data/match-<sector>.json` (every annotation, transformed).

| Sector | Control points | Fit RMS (B: model, see note) | Level rows inside a building | Proposals | Queue |
|---|---|---|---|---|---|
| A1 | 3 | seam-grid model | 100% (17/17) | 13 | 4 |
| A3 | 2 | seam-grid model | 90% (28/31) | 9 | 27 |
| A4 | 1 | seam-grid model | 100% (15/15) | 7 | 13 |
| B1 | 2 | seam-grid model | 81% (62/77) | 49 | 25 |
| B2 | 5 | seam-grid model | 94% (49/52) | 21 | 15 |
| B3 | 3 | seam-grid model | 80% (36/45) | 20 | 26 |
| B4 | 2 | seam-grid model | 87% (55/63) | 29 | 35 |

With A2's 24 (seam-grid model, 37/40 inside), the review page now holds
**172 proposals** and 162 queue items (all 8 sectors use the grid since
2026-12-19). Notes on the weaker fits:

- **B1** has the smallest buildings in the corpus; most of its misses
  land within a few metres of a polygon edge (the queue records the
  nearest building and distance), so its queue is long but shallow.
  A mid-sheet named hit (the "under construction" box on the building
  OSM names BlueHome Vientiane) anchors the fit.
- **A4** offered only one usable junction (Phai Nam × Le Ky Huong);
  its fit leans on named-building hits (MOES, the government offices)
  spread across the sheet.
- Fits were validated by name, not just by numbers: team 0's cursive
  "homedeal" (A1) lands on the building OSM calls *Home Ideal*; the
  Bank of Laos (team 5) and team 6's boxed "B02" land on the same way
  in B4; B3's "Hotel" lands on the DoubleTree by Hilton.
- One **cross-sector conflict** was caught by merging all sectors'
  proposals: the Culture Hall (way 39349930) is proposed as 4 by A3's
  two witnesses and as 1 by B3's sheet (an annex part, most likely).
  It was demoted to the review queue; neither value is proposed.
- Readings of 8 or more, unreadable glyphs (including B3's recurring
  loop glyph on large buildings, one of them the DoubleTree), witness
  conflicts, printed subdivisions of a single OSM polygon, and
  buildings OSM already tags with a different `building:levels` all
  stay in the queue, as in the pilot.

## Open questions

- Pencil sheets (teams 1, 3, 4) are fainter; transcription confidence will
  be lower and cross-checks matter more.
- Zukaku and the return trip: when Zukaku was built, scan-back was scoped
  out not because the idea was rejected, but because Field Papers'
  mechanism was special and complex and copying it was not considered.
  A far lighter option exists: Zukaku's range picker already encodes its
  full state (style, grid, view) in the URL fragment. Printing that
  fragment string on the atlas index page would make every atlas
  self-describing — a scan of the index page would recover the exact page
  extents, and georeferencing would need no control points. This is a
  small, opt-in change to dwg7/zukaku, proposed from this project's
  experience.
- Generalisation: nothing in the pipeline is specific to Vientiane. The
  long-term aim is a generic "paper atlas return" workflow — Zukaku
  atlases out, reviewed OSM edits back — reusable by any field mapping
  exercise. The agent instruction sheets used for transcription
  (`agent-prompts.md`) are part of the method and are published alongside
  this document.
- Buildings whose footprints changed in OSM since the workshop, and
  printed subdivisions that OSM maps as one polygon, need case-by-case
  editor judgment.

## Roles

- Field observations: workshop participants (7 teams).
- Transcription, georeferencing, matching: AI agents, instructed and
  reviewed by the editor.
- Verification and OSM upload: the editor (hfu), under his own account.
