# Design — returning paper annotations to OpenStreetMap

*What this repository is, how it is put together, what it is for, and
what you can do with it. Written 2026-12-02, after the full corpus was
processed. The method in detail: [METHODOLOGY.md](METHODOLOGY.md).
The numbers: [data/statistics.md](data/statistics.md).*

## What happened, in one paragraph

On 19 November 2026, a field mapping workshop in Vientiane, Laos
(JICA Laos Office, WUCAS-related) sent participant teams out with
printed paper atlases produced by
[Zukaku](https://github.com/dwg7/zukaku). The teams wrote what they
found on the ground — mostly building floor counts (`building:levels`),
plus names, uses and building states — directly onto the paper, across
eight sectors (A1–A4, B1–B4) around Chao Anouvong Stadium. The sheets
were scanned, and this repository is the return trip: everything needed
to carry the handwriting back into OpenStreetMap, as ordinary,
accountable edits by the workshop organiser.

## What it aims at

1. **Return the field knowledge to the map.** Paper annotations are
   perishable; OSM is where they become useful to everyone. The output
   of the whole pipeline is deliberately boring: 118 buildings get a
   `building:levels` value.
2. **Keep a human accountable for every edit.** Nothing here uploads
   automatically. A person opens each building in iD, looks at the
   evidence, and types the value under their own account. The tooling
   prepares, cross-checks and tracks — it never edits.
3. **Complete itself in the open, for the long term.** Data, documents
   and the review tool all live in this repository and are served by
   GitHub Pages. No external service holds any part of the workflow,
   so anyone — a participant, a future maintainer, the organiser years
   from now — can pick the work up from the repository alone, and a
   fork carries the whole thing.

## The shape of the whole thing

```
paper sheets (8 sectors, 7 teams)
  │  scan
  ▼
src/team0.pdf … team6.pdf
  │  transcription at 300 dpi, sector by sector (12 annotated sheets)
  ▼
data/…/transcription-*.csv        504 annotations, 399 of them floor counts
  │  georeferencing: one atlas-wide linear part (print scale/rotation)
  │  + a per-sector translation fitted on named street junctions,
  │  validated by name hits (a handwritten shop name must land on the
  │  building OSM knows by that name)
  ▼
data/match-<sector>.json          every reading, placed on the map
  │  matching against OSM building polygons + the queue rules below
  ▼
data/proposals-<sector>.json      118 proposals + 210 queue items
  │  review page: pick a row, open it in iD, type the value
  ▼
OpenStreetMap                     edited by the organiser, by hand
  │  review page reads each way's current building:levels back
  ▼
progress                          derived from OSM, stored nowhere
```

## The design decisions that matter

### OSM is the source of truth for progress

The review page never records "done" anywhere. Its check button reads
each building's current `building:levels` from the OSM API and derives
the state live: *reflected* (OSM has the proposed value), *not yet*
(no value), *different* (OSM has another value — a human should look).
Delete every local file and the progress is still fully recoverable:
run the check again. This is what makes the static page below possible
at all.

### Local storage is for editorial memos only

The one thing OSM cannot store is the editor's own working notes:
"skip this one", "resolved, it was the annexe", a free-text note. The
static review page keeps exactly those, and nothing else, in the
browser's local storage — behind a small storage layer, with three
buttons that make the arrangement honest:

- **Export / import (JSON)** — back the memos up, or carry them to
  another browser.
- **Reset** — wipe all memos, with a confirmation that says plainly
  why it is safe: progress lives in OSM, not here.

### Queue, don't guess

A reading becomes a proposal only when the material settles it.
Everything else goes to the review queue *with its reason attached*:
readings of 8+ (the local height limit is about 7 floors), unreadable
glyphs, witnesses disagreeing, one OSM building carrying several
printed subdivisions, readings that land off any building polygon
(the nearest building and its distance are recorded), and buildings
OSM already tags with a different value. 210 items are queued; the
breakdown by reason is in the statistics page. A queue item is not a
failure — it is the pipeline saying "a human should look at this one
with the sheet and the map side by side".

### Counting conventions are part of the data

- Composite notations (`6+1`, `3+1`) count as their **sum** — confirmed
  where two teams independently covered the same building.
- Where teams counted differently (single totals vs composite splits,
  notably B4), each building is normalised individually, never averaged.
- Proposals from all sectors are merged and cross-checked before
  counting; that merge caught the one cross-sector conflict
  (the Culture Hall: 4 floors from A3's sheets, 1 from B3's — demoted
  to the queue, neither value proposed).

### Evidence stays attached

Every proposal carries the note IDs of the transcription rows it came
from, so any value can be traced back to a line in a CSV and a mark on
a scanned sheet. Each proposal row also shows a cropped image snippet
of the handwriting itself: one JPG per proposal building, kept in
`data/snippets/` and named by OSM way ID.

## The two review pages

The same workflow exists twice, on purpose:

| | Working review page | Static review page (`review.html`) |
|---|---|---|
| Where | the organiser's AI assistant environment | this repository, via GitHub Pages |
| State | server-side, in that environment | none — derived from OSM; memos in local storage |
| Evidence snippets | yes, cropped from the scans | yes — the same crops, in `data/snippets/` |
| Lifetime | while the organiser uses that environment | as long as the repository exists |

The working page came first and is where the bulk editing session was
prepared. The static page is the long-term form: it is the same pick →
iD → check loop, re-implemented as one dependency-free HTML file, so
the project does not depend on any particular assistant or service to
remain completable.

## What you can do with this

**As the editor (the intended workflow):**
1. Open the review page and choose a sector.
2. For each proposal: open the building in iD from the row's link,
   compare the sheet evidence, type `building:levels`, save with a
   changeset comment naming the workshop and this repository.
3. Press "Check against OSM" — rows turn to *reflected* as OSM picks
   up the edits. Work through the queue afterwards, resolving items by
   eye; mark skip/resolved and notes as local memos as you go.
4. Export the memos if you switch machines.

**As a reader:** the transcription index (`data/index.md`) leads to
every sheet's readings; the statistics page summarises what the
material added; the match files give every reading's coordinates, so
the corpus can be re-analysed or re-matched against a newer OSM
extract without redoing the transcription.

**As a future maintainer or a fork:** everything needed is in the
repository — scans, transcriptions, the fitted transforms' outputs,
the proposals, the methodology, and the review tool. Re-running the
OSM check on a years-old fork still works, because the check asks OSM,
not any project infrastructure.

## Site structure and user journeys

The published site serves two audiences, and its structure is
designed journey-first — where the two journeys conflict, the second
one wins, because the first user already knows the project and can
find the tools; the second user has to be carried, or they drop off.

**Journey 1 — the editor** (the organiser, uploading to OSM):
review page → pick a sector → iD → check against OSM → work the
queue. One click from the home page's "Do the upload work" card, and
the review page is also in the top navigation of every page.

**Journey 2 — the evaluator** (JICA staff, Lao counterparts, other
communities judging "what did they do, and could we do it?"):
home page (the story in five steps, the headline numbers) → the
guide, *Can we do this in our city?* (what participants did, what the
return trip takes, what you need, when it fits and when it doesn't) →
results (the statistics) → method (auditable detail) → the raw data.
Every step is one click from the previous one, the top navigation
mirrors the same order, and no step requires reading a file listing
or a JSON document.

All pages share one layout and one stylesheet — no framework, no
build beyond Jekyll itself — so the site reads as one document, not
as a pile of files that happen to be hosted together.

## Current state (2026-12-02)

- 12 annotated sheets transcribed and, where two teams covered a
  sector, cross-checked. 504 annotations; 399 floor-count readings.
- **118 proposals** (118 distinct buildings, all currently untagged in
  OSM; 97 high / 21 medium confidence; mean 2.77 floors; nothing of
  7+ proposed) and **210 queue items**.
- Georeferencing fit RMS per sector: 3.2–6.9 m (the A2 pilot: 5.1 m).
- Repository history: methodology + A2 reference implementation (PR
  #1), full transcription corpus (#2), transcription index (#3),
  proposals for all sectors (#4) — merged. Statistics, the static
  review page, this document and the site redesign were consolidated
  into a single follow-up pull request at the organiser's direction
  (the site restructure rewrote files the individual PRs touched).
- The editing session itself is the organiser's next step; this
  document will be wrong about the counts of *reflected* buildings as
  soon as it starts, which is exactly why reflected state is read from
  OSM and never written down here.

## Known limitations and open questions

- **A4's fit rests on a single control point** (translation only, no
  residual). Its 3 proposals were verified against their handwriting
  snippets and named-building hits, but the sector deserves the most
  care in iD.
- **B1's buildings are small**; only 40% of its readings landed inside
  a polygon. Its queue is long but shallow — most near-misses are a
  few metres from an edge.
- **Evidence snippets cover the proposals only.** All 118 proposal
  buildings have their handwriting crop in `data/snippets/`; the 210
  queue items do not — their evidence is the note IDs and the scanned
  PDFs. Crops for queue items can be added the same way if a future
  editing session needs them.
- **B2's southern half (the market blocks) has no witnesses** — both
  teams left it blank. It is recorded as unsurveyed, not as empty.
- **Zukaku, looking forward:** the atlas range selection lives
  entirely in the picker URL's fragment. Printing that string on the
  atlas overview page would let a scan be georeferenced from the
  fragment alone, with no control points at all. (Whether the original
  picker URL from this workshop survives is an open question for the
  organiser's files.)
