# Design — returning paper notes to OpenStreetMap

*What this project is. How it is built. What it is for. What you can
do with it. Written 2026-12-02, after all sheets were processed.
Detail: [METHODOLOGY.md](METHODOLOGY.md).
Numbers: [data/statistics.md](data/statistics.md).*

## In one paragraph

On 19 November 2026, a field mapping workshop in Vientiane, Laos
(JICA Laos Office) sent teams out with printed paper maps, made by
[Zukaku](https://github.com/dwg7/zukaku). The teams wrote what they
found on the paper: mostly building floor counts, also names, uses,
and building states. Eight sectors, around Chao Anouvong Stadium.
The sheets were scanned. This repository is the return trip: it holds
all the work that carries the handwriting back into OpenStreetMap, as
normal edits by the organiser, under his own account.

## Three goals

1. **Put the field knowledge on the map.** Paper notes fade and get
   lost. In OpenStreetMap, they help everyone. The output of all this
   work is simple on purpose: 153 buildings get a `building:levels`
   value.
2. **A person answers for each edit.** No program uploads anything.
   A person opens each building in the iD editor, checks the
   evidence, and types the value. The tools prepare, check, and
   track. They never edit.
3. **Keep the whole project in the open, for a long time.** Data,
   documents, and the review tool all live in this repository, on
   GitHub Pages. No outside service holds any part of the work.
   Anyone can pick it up from here: a participant, a new maintainer,
   or the organiser years from now. A fork copies everything.

## How the parts fit

```
paper sheets (8 sectors, 7 teams)
  │  scan
  ▼
src/team0.pdf … team6.pdf
  │  read the handwriting, sheet by sheet (12 sheets with writing)
  ▼
data/…/transcription-*.csv     504 notes, 399 of them floor counts
  │  place each note on the map: one shared print scale and rotation
  │  for all pages, plus one shift per sector, set by street corners
  │  with names. Check: a written shop name must land on the building
  │  that OpenStreetMap knows by that name.
  ▼
data/match-<sector>.json       every reading, placed on the map
  │  match to OpenStreetMap buildings; apply the queue rules below
  ▼
data/proposals-<sector>.json   153 proposals + 133 queue items
  │  review page: pick a row, open iD, type the value
  ▼
OpenStreetMap                  edited by the organiser, by hand
  │  the review page reads each building's current value back
  ▼
progress                       read from OSM; stored nowhere
```

## The decisions that matter

### OpenStreetMap is the record of progress

The review page does not store "done". Its check button reads each
building's current `building:levels` from the OpenStreetMap API. Then
it shows one of three states: *reflected* (OSM has the proposed
value), *not yet* (OSM has no value), or *different* (OSM has another
value — a person should look). Delete all local files, and progress
is still there. Run the check again. This is what makes the static
review page possible.

### Local storage holds notes, not progress

One thing OpenStreetMap cannot hold: the editor's own working notes.
"Skip this one." "Solved — it was the annexe." The static review page
keeps only these notes, in the browser's local storage. Three buttons
keep this honest:

- **Export / import (JSON)** — save the notes, or move them to
  another browser.
- **Reset** — delete all notes. A message first explains why this is
  safe: progress is in OpenStreetMap, not here.

### If it is not clear, it goes to the queue

A reading becomes a proposal only when the material is clear.
All else goes to the review queue, each item with its reason:
readings of 8 or more (buildings here are at most about seven
floors); glyphs we could not read; two teams giving different
values; one OSM building with several printed parts; readings that
land outside every building (we record the nearest building and the
distance); buildings that already have a different value in OSM.
133 items are in the queue. The
[statistics page](data/statistics.md) lists them by reason.
A queue item is not a failure. It means: a person should look at this
one, with the sheet and the map side by side.

### Counting rules are part of the data

- Notes like `6+1` count as a **sum**. Two teams covered some
  buildings on their own, and their readings confirm this rule.
- Some teams counted in different ways (one total, or a split like
  `3+1`). We set one value per building, by hand. We never averaged.
- Before counting, we merged the proposals of all sectors and
  checked them against each other. That check caught one conflict
  across sectors: the Culture Hall — 4 floors on A3's sheets, 1 on
  B3's sheet. Both values went to the queue. Neither is proposed.

### Every value can be traced back

Each proposal names the note numbers it came from. So any value leads
back to one line in a CSV file, and to one mark on a scanned sheet.
Each row of the review page also shows a small image of the
handwriting: one JPG per proposal building, in `data/snippets/`,
named by OSM way ID.

## Two review pages

The same work exists in two places, on purpose:

| | Working review page | Static review page (`review.html`) |
|---|---|---|
| Where | The organiser's AI assistant service | This repository, on GitHub Pages |
| State | Stored on that service | None — read from OSM; notes in local storage |
| Images of handwriting | Yes, cut from the scans | Yes — the same images, in `data/snippets/` |
| Life | While the organiser uses that service | As long as this repository exists |

The working page came first. The static page is the long-term form:
the same loop — pick, open iD, check — in one HTML file, with no
dependencies. The project does not need any one assistant or service
to stay finishable.

## Site structure and user journeys

This site serves two kinds of users. Its structure follows their
journeys. When the two journeys conflict, the second one wins. The
first user knows the project and can find the tools. The second user
must be guided, step by step, or they leave.

**Journey 1 — the editor** (the organiser, uploading to OSM):
review page → pick a sector → iD → check against OSM → work the
queue. The review page is one click from the home page, and it is in
the top menu of every page.

**Journey 2 — the evaluator** (JICA staff, Lao counterparts, other
communities): they ask, "What did they do? Can we do it too?"
Home page (the story in five steps, the main numbers) → the guide,
*Can we do this in our city?* → results → method → the raw data.
Each step is one click from the step before. No step asks them to
read a file list or a JSON file. The top menu follows the same order.

**One language: simple English.** All pages are in English, and the
English is kept simple and to the point. English is the one language
all readers share — Lao counterparts and Japanese staff alike — and
simple English is faster and safer to read for everyone. We do not
mix two languages on the site: copies in two languages always drift
apart, and that breaks trust.

All pages share one layout and one style sheet. No framework. The
site reads as one document, not as a pile of files.

## What you can do with this

**If you are the editor:**
1. Open the review page. Pick a sector.
2. For each proposal: open the building in iD from the row's link.
   Check the evidence. Type `building:levels`. Save, with a changeset
   comment that names the workshop and this repository.
3. Press "Check against OSM". Rows turn to *reflected* as your edits
   appear. Then work through the queue, by eye. Mark skip / solved
   and notes as local memos.
4. Export the memos if you change machines.

**If you are a reader:** start at the
[transcription index](data/index.md). It leads to the readings of
every sheet. The [statistics page](data/statistics.md) sums up what
the material added. The match files give the place of every reading,
so anyone can study the material again, or match it against a newer
copy of OpenStreetMap, without reading the sheets again.

**If you maintain this later, or fork it:** you need nothing outside
this repository — scans, readings, matches, proposals, method, and
the review tool are all here. The OSM check still works years later,
because it asks OpenStreetMap, not this project.

## State of the work (numbers updated 2026-12-19, after the B and A sector replacement)

- 12 sheets with writing, all read. Where two teams covered one
  sector, readings were checked against each other. 504 notes;
  399 floor-count readings.
- **153 proposals**: 153 different buildings. 127 high confidence, 26
  medium. Mean 2.78 floors. No value of 7 or more is proposed.
  **133 queue items.** Some proposed buildings already have the value
  in OSM: the organiser is typing, and the page reads this from OSM.
  Count them again with `scripts/make_statistics.py`.
- All 8 sectors use the seam-grid model (A since 2026-12-19). Level
  readings inside a building: A1 17/17, A2 37/40, A3 28/31, A4 15/15,
  B1 62/77, B2 49/52, B3 36/45, B4 55/63 (`data/georef/README.md`).
- History: method + A2 test case (PR #1), all transcriptions (#2),
  index (#3), proposals for all sectors (#4), statistics (#5),
  static review page (#6) — merged. This document and the site
  redesign were added after, at the organiser's direction.
- Next step: the organiser's editing session. This document does not
  count "reflected" buildings. That number changes as soon as the
  session starts — one more reason to read it from OSM, and never
  write it down here.

## Limits and open questions

- **Sector A4 was fitted on one control point** under the old model.
  Under the seam-grid model its position comes from the shared grid
  (15 of 15 level readings inside a building).
- **Sector B1 has small buildings.** With the seam-grid model, 62 of 77
  readings landed inside a building. Its queue is long, but most items miss by only a
  few metres.
- **The handwriting images cover the proposals only.** All 153
  proposal buildings have their image in `data/snippets/` (cut by
  `scripts/make_snippets.py`, see PR #15). The 133
  queue items do not; their evidence is the note numbers and the
  scanned PDFs. Queue images can be added in the same way if a later
  editing session needs them.
- **The south half of B2 has no witnesses.** Both teams left the
  market blocks blank. We record the area as not surveyed, not as
  empty.
- **An idea for Zukaku:** the atlas area is fully set by the picker's
  URL fragment. If that text were printed on the atlas cover page, a
  scan could be placed on the map from the fragment alone — no
  control points needed. (Open question: does the organiser still
  have this workshop's picker URL?)
