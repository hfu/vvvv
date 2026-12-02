# Data — all the readings

*New here? Start with the [home page](../README.md) for the story.
Read the [guide](../guide.md) if you ask: can we run a workshop like
this? This page is the raw material: the readings of every sheet,
sector by sector.*

We read every sheet with writing from the Vientiane field mapping
workshop (19 November 2026). Where two teams covered the same sector,
we checked their readings against each other. How to read these
files, and how we made them: [METHODOLOGY.md](../METHODOLOGY.md).
The organiser's assistant (もち) read all sheets on 2026-12-01, from
300 dpi images. Each CSV row gives one note: its place on the page
(x %, y %), its kind, the reading as written, a confidence, and a
comment.

- [Inventory of the annotated pages](inventory.md) ([CSV](inventory.csv))

## Two-witness sectors

### A2 — teams 0 and 3

- Team 0 (pen): [transcription](team0-A2/transcription-team0-A2.md) ·
  [CSV](team0-A2/transcription-team0-A2.csv) ·
  [building matches](team0-A2/match-team0-A2.json) ·
  [upload proposals](team0-A2/proposals-team0-A2.json)
- Team 3 (pencil), with the cross-check against team 0:
  [transcription](team3-A2/transcription-team3-A2.md) ·
  [CSV](team3-A2/transcription-team3-A2.csv)

### A3 — teams 3 and 4

- Team 3 (levels): [CSV](team3-A3/transcription-team3-A3.csv)
- Team 4 (uses): [CSV](team4-A3/transcription-team4-A3.csv)
- [Cross-check: levels meet uses](team4-A3/transcription-A3-team3-team4.md)

### B2 — teams 0 and 2

- Team 0: [CSV](team0-B2/transcription-team0-B2.csv)
- Team 2: [CSV](team2-B2/transcription-team2-B2.csv)
- [Cross-check: the cleanest pair](team2-B2/transcription-B2-team0-team2.md)

### B4 — teams 5 and 6

- Team 5: [CSV](team5-B4/transcription-team5-B4.csv)
- Team 6: [CSV](team6-B4/transcription-team6-B4.csv)
- [Cross-check: counting conventions and building states](team6-B4/transcription-B4-team5-team6.md)

## Statistics

[Statistics — what this material adds to the map](statistics.md):
118 buildings receive a `building:levels` value, out of 504 transcribed
annotations (399 floor-count readings); the page also breaks down the
210 review-queue items by reason.

## Upload proposals (all sectors)

Per-sector proposal files — each holds the `building:levels` proposals
for the review page plus the review queue (conflicts, exceptions,
off-polygon readings with the nearest building and distance, and
name/note annotations matched to a building) — and the georeferenced
annotation tables they were built from:

- A1: [proposals](proposals-A1.json) · [matches](match-A1.json)
- A2: [proposals](team0-A2/proposals-team0-A2.json) ·
  [matches](team0-A2/match-team0-A2.json)
- A3: [proposals](proposals-A3.json) · [matches](match-A3.json)
- A4: [proposals](proposals-A4.json) · [matches](match-A4.json)
- B1: [proposals](proposals-B1.json) · [matches](match-B1.json)
- B2: [proposals](proposals-B2.json) · [matches](match-B2.json)
- B3: [proposals](proposals-B3.json) · [matches](match-B3.json)
- B4: [proposals](proposals-B4.json) · [matches](match-B4.json)

118 proposals in total; see METHODOLOGY.md, "Proposals for all
sectors", for fit quality per sector.

## Single-witness sectors

No second sheet exists for these; medium- and low-confidence readings
stand alone and are flagged in the files.

### A1 — team 0

- [Transcription notes](team0-A1/transcription-team0-A1.md) ·
  [CSV](team0-A1/transcription-team0-A1.csv)

### A4 — team 4 (the stadium sector)

- [Transcription notes](team4-A4/transcription-team4-A4.md) ·
  [CSV](team4-A4/transcription-team4-A4.csv)

### B1 — team 1 (the densest sheet, 81 rows)

- [Transcription notes](team1-B1/transcription-team1-B1.md) ·
  [CSV](team1-B1/transcription-team1-B1.csv)

### B3 — team 5

- [Transcription notes](team5-B3/transcription-team5-B3.md) ·
  [CSV](team5-B3/transcription-team5-B3.csv)
