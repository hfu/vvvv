# Vientiane field-mapping sheets — inventory (2026-12-01, by もち)

Sources: team0–team6 PDFs (github.com/hfu/vvvv/tree/main/src), clean base = 8pager.pdf
(hfu.github.io/20261119/). Each team PDF = 10 pages: overview + 8 sector sheets
(A1–A4, B1–B4) + 1 spare (blank).

Method: rendered all pages at 100 dpi; measured "ink" as pixels darker than
grey 200, minus the per-page baseline (blankest scan / clean page). Print is
light grey; handwriting is darker. First pass with a near-black threshold
missed the pencil teams — corrected after visual checks.

Legend: X = densely annotated, x = annotated, . = light ink (possibly a few
marks or just a team name), blank = nothing detected.

| team | overview | A1 | A2 | A3 | A4 | B1 | B2 | B3 | B4 | spare |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | x | x | x | | | | x | | | |
| 1 | | | | | | X | . | | | |
| 2 | | | | | | | x | | | |
| 3 | . | | X | x | . | | | | | |
| 4 | | | | X | X | | | | | |
| 5 | | | | | | | | x | x | |
| 6 | . | | | | | | | | X | |

## Sector coverage and duplication

Every sector was surveyed by at least one team. 12 sector sheets carry the
bulk of the annotations:

- A1: team 0
- A2: teams 0, 3  ← duplicated
- A3: teams 3, 4  ← duplicated
- A4: team 4 (team 3 has light ink)
- B1: team 1 (densest sheet of all)
- B2: teams 0, 2  ← duplicated
- B3: team 5
- B4: teams 5, 6  ← duplicated

Duplicated sectors (conflict resolution needed): A2, A3, B2, B4.

## What the annotations look like (visual checks: team0 A2, team3 A2, team1 B1, team1 A2 blank)

- Writing instruments differ by team: team 0 used dark pen; teams 1, 3, 4 used
  pencil (grey strokes).
- Digits are written inside building polygons, one per building — mostly
  building:levels (floors above ground).
- Both Arabic and Lao numerals are used. Lao ໒ (2) is a loopy glyph that is
  easy to misread as "8" or "3". Given the local height limit of 7 floors,
  any reading of 8+ is an exception candidate, not a value.
- Apparent two-glyph "10" readings occur (team1 B1) — implausible as levels
  under the 7-floor cap; flag for human judgment.
- More than levels: shop names (RUBY, Adidas, MIMI, MANGO), notes in English
  and Lao ("under construction", "vacant space"), hand-drawn outlines of
  buildings missing from the printed base, hand-drawn subdivisions of printed
  buildings with a number per part, and occasional arrows / "?" marks.
- Text is written from any side of the sheet (rotated annotations exist).

## Working set

12 primary sheets (above) + 2 light sheets (team1 B2, team3 A4) + 4 duplicated
sectors to reconcile. Raw numbers: inventory.csv in this folder.
