# Georeferencing audit (issue #12) — draft, pending organiser agreement

2026-12-12. Nothing here changes the files review.html reads.
A sectors: current fit respected (work is in progress there); the new
model is recorded for reference only. B sectors: proposed replacement
files are `match-B*.new.json` / `proposals-B*.new.json` in this folder.
No OpenStreetMap writes were made; OSM data was read via API 0.6 `map`.

## What was wrong with the old fit

- One linear part for all 8 sheets (the A2 pilot): x 1.751 m/%,
  y 2.309 m/%, x-axis rotation -3.01 degrees. Reproduced exactly from
  the stored lat/lon (residual RMS 0.04 m = 6-decimal rounding).
- The axes are not orthogonal: 88.39 degrees, a 1.61-degree shear on
  every sheet. Paper is rigid; this is distortion the pilot fit absorbed.
- The 10 m scale bar measures 200.0 px at 400 ppi = 12.70 mm on all
  56 sector sheets: 1.655 m/%x, 2.340 m/%y. The old x scale is ~6% too
  large. (Scans are 400 ppi, not 300 dpi.)
- Scan/print tilt is at most 0.27 degrees (sector means 0.03-0.18),
  with a sign flip between odd/even pages (duplex registration; frame
  position also shifts ~0.9 m). The -3 degree rotation is not scan tilt.
  No north arrow, graticule or coordinates are printed; street
  directions on the sheets (~35/125 degrees) are consistent with a
  north-up print, and the north-up model below fits far better.

## New model

North-up, scale-bar scale (1.655 / 2.340 m/%), rotation 0, one
translation per sheet, fitted to maximise level readings inside OSM
building polygons (tie-break: mean distance to a building).
Per-sector parameters and named-junction positions predicted by the
model are in `<sector>.json` in this folder. Junction page positions
are model predictions, not independently picked on the scan;
residuals are therefore not claimed. One visual check: on B1,
Rue Setthatirath x Chemin Francois-Nginn is predicted at
x 95.8%, y 27.7%, where the printed roads meet at the right edge.

## Level readings inside a building: old -> new

| Sector | Old | New | Verdict |
|---|---|---|---|
| A1 | 15/17 (88%) | 16/17 (94%) | OK as-is; keep current |
| A2 | 30/40 (75%) | 37/40 (93%) | suspect at edges; keep current, see below |
| A3 | 21/31 (68%) | 28/31 (90%) | suspect; keep current for now |
| A4 | 10/15 (67%) | 15/15 (100%) | suspect (1 control point); keep current |
| B1 | 30/77 (39%) | 53/77 (69%) | wrong; correction +42 m E, -36 m N at centre |
| B2 | 43/52 (83%) | 45/52 (87%) | mostly OK; small correction |
| B3 | 24/45 (53%) | 36/45 (80%) | wrong; correction +7 m E, -6 m N |
| B4 | 48/63 (76%) | 55/63 (87%) | suspect; correction -3 m E, -14 m N |

Name checks under the new model: B3 "Hotel" lands in DoubleTree by
Hilton; B4 "Bank of Laos" stays on way/334736751 and "ibis" now lands
inside Ibis Nam Phu (was 5.9 m outside). B2 Culture Hall / Mixay
Temple remain a few metres outside their named ways.

## Caveats

- Sheet translations fitted independently do not yet form a clean
  edge-to-edge grid: east-west spacing of fitted origins is
  145-161 m in the B row against a 142 m frame width. Seam
  consistency is not yet enforced; treat B4's -14 m north shift and
  the 39 changed way assignments there with particular care.
- Two-witness sheets differ by team (e.g. B2 team 2 was already
  33/35 inside under the old fit, team 0 only 10/17). Per-team scan
  alignment may be needed; joint fits are used here.
- A2: the 4 edge proposals named in issue #12
  (ways 808014768, 808014769, 876617462, 876617463) sit outside the
  old control-point hull. Under the new model several A2 readings
  move to neighbouring ways, some already carrying building:levels
  in OSM. Do not re-apply A2 values without an iD re-check.
- Proposals already reflected in OSM (current building:levels equals
  the proposal) need a re-check in iD wherever the new model assigns
  the reading to a different way; `way_changes` in each
  `proposals-B*.new.json` lists old -> new assignments for B.

## Corrections to the issue note

- Scans are 400 ppi, not 300 dpi; scale bar is 12.70 mm (0.5 inch).
- Tilt is 0.03-0.27 degrees, not 0.2-0.6.
- B1 correction is larger than estimated: about +42 m east,
  -36 m north at sheet centre.
- Overview/sector scale ratio is 4.887, not 5.

## Final model adopted 2026-12-12 (organiser agreement)

Seam enforcement exposed a scale error in the draft model above.
With the scale-bar scale (k=1) a hard 4x2 edge-to-edge grid
(frame pitch 142.2 x 200.3 m) drops B inside-rate from 188/237
(independent translations, raster score) to 167/237, mainly B3/B4.
Fitting one global scale factor k over the scale-bar m/% with the
hard grid gives a sharp optimum at k=10/9 (m/% x 1.839, y 2.600;
frame pitch 158.0 x 222.6 m): B 205/237 raster, all 8 sheets
302/340. The 10/9 factor is empirical; it suggests the stored
x_pct/y_pct are percentages of a frame about 90% of the page, not
of the page itself. Rotation stays 0 (theta scan flat, best at 0).

Grid origin (frame NW corner of A1) E=-273.31 m, N=238.45 m from
lat 17.966/lon 102.606, fitted on all 8 sheets; A-sector files are
unchanged. B origins are derived from the grid, so B seams are
exact by construction (residual 0); the cost of the constraint at
k=10/9 is nil against independent translations at the same scale
(B independent 209-211/237 raster with 8 free parameters vs
205/237 with 3).

Per-team scan alignment was evaluated and not adopted:
fitted per-team offsets gain at most 1 level reading (B2 50->51,
B4 55->56) with inconsistent 0.5-4 m offsets, and corrections from
the measured per-sheet frame position/skew make inside-rate worse
(B1 64->62, B2 50->48 raster). Team differences under the old fit
were mostly the old fit's error, not scan alignment.

Final exact inside-rates (stored old -> final): B1 31->62/77,
B2 43->49/52, B3 24->36/45, B4 49->55/63. Name checks: B2
Culture Hall now inside, Mixay Temple 0.2 m outside; B4 ibis and
Bank of Laos inside; B3 Hotel inside DoubleTree.
data/match-B*.json and data/proposals-B*.json are replaced;
match-B*.new.json / proposals-B*.new.json are superseded drafts.
No OpenStreetMap writes were made.

## A sectors moved to the seam-grid model, 2026-12-19 (organiser decision)

The organiser asked to improve A as well, accepting the risk, and to
fix everything in one consistent way. A2 was checked by eye on the
scan (OSM outlines drawn on team0.pdf p.3): the grid outlines follow
the printed footprints and the old fit is shifted by about one
building along the row of ways 816933116-122.

- Same grid as B (same columns; one frame row up: N0 = B N0 + 222.56 m).
  No A-specific fitting. Level readings inside a building: A1 17/17,
  A2 37/40, A3 28/31, A4 15/15 (stored files before: 15, 30, 21, 10).
- `scripts/rebuild_sector.py write A1 A2 A3 A4` recomputes lat/lon/ways
  of `data/match-A*.json` (A2: `team0-A2/`) and rebuilds
  `proposals-A*.json`. `check` mode rebuilds from the stored ways and
  compares with the stored files: A1, A4 and all B proposals and queue
  items are reproduced exactly; the differences are listed in the PR.
- Reflected values stay as proposals (OSM is the record of progress).
  If OSM now holds a different value for a building, the row goes to
  the queue ("OSM already records ...").
- A building proposed from two sheets with the same value is one row
  (A2 note 35 + A3 3:U15 on way 808014762). A different value on two
  sheets goes to the queue (Culture Hall 39349930: A3 4 vs B3 1; the
  B3 proposal for it is removed, as the 12-02 design intended).
- B rebuilt with the same rules (same day): the 12-12 B files had
  dropped proposals whose value OSM already held (19 ways, edited
  12-07) and the name/note queue items. Both are back. B match files
  are unchanged. Result: 172 proposals, 162 queue items.
