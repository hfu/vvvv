# Prompts for other agents (Gemini / ChatGPT / Copilot)

All source materials are public over HTTPS, so these prompts are
self-contained: paste, set the {variables}, run once per page.

Key URLs
- Clean printed map set (no handwriting): https://hfu.github.io/20261119/8pager.pdf
- Team scans: https://hfu.github.io/vvvv/src/team0.pdf … team6.pdf (one file per team)
- Workshop deck (method and context): https://hfu.github.io/20261119/Vientiane_Mapping_Workshop_Indoor_Activity.pdf

Working set (from the 2026-12-01 inventory): team0 A1, A2, B2 · team1 B1 ·
team2 B2 · team3 A2, A3 · team4 A3, A4 · team5 B3, B4 · team6 B4.
Page numbers inside each team PDF: 1 = overview, 2 = A1, 3 = A2, 4 = A3,
5 = A4, 6 = B1, 7 = B2, 8 = B3, 9 = B4, 10 = spare.

---

## Prompt 1 — Transcribe one annotated page

You are helping to digitize paper field-survey maps from an OpenStreetMap
workshop held in Vientiane, Laos, on 19 November 2026. Workshop participants
walked the area around Chao Anouvong Stadium with printed map sheets and
wrote, by hand on each building, the number of floors above ground
(the OpenStreetMap tag building:levels), plus occasional names and notes.

Materials (all public):
- The clean printed sheets, without handwriting:
  https://hfu.github.io/20261119/8pager.pdf
- The scanned team sheets: https://hfu.github.io/vvvv/src/team0.pdf to team6.pdf
  (files team0.pdf to team6.pdf; each has 10 pages: 1 = overview,
  2 = A1, 3 = A2, 4 = A3, 5 = A4, 6 = B1, 7 = B2, 8 = B3, 9 = B4, 10 = spare)
- The workshop deck, for the survey method:
  https://hfu.github.io/20261119/Vientiane_Mapping_Workshop_Indoor_Activity.pdf

Your task: transcribe ONE page — team {T}, page {P} (sector {S}).
Compare the scanned page with the matching clean page so you only report
handwriting, never print. For every handwritten annotation, output one row:

| # | position | type | reading | confidence | comment |

- position: where on the page, in words (e.g. "upper left, building on
  Samsenthai Road") AND approximate centre as x%, y% of the page
  (x: 0 = left edge, y: 0 = top edge).
- type: level | name | note | cross | arrow | subdivision | outline | other
  ("outline" = a building drawn by hand that is not in the print;
  "subdivision" = one printed building split by hand-drawn lines)
- reading: exactly what is written, character by character.
- confidence: high | medium | low.
- comment: anything a human reviewer should know.

Rules — read carefully:
1. The survey recorded floors ABOVE ground. Roof and basement do not count.
2. Local height limit: buildings here have at most 7 floors. A reading of
   8 or more is almost certainly a misread — look again before reporting it,
   and flag it in the comment if you still see it.
3. Writers used BOTH Arabic and Lao numerals. Lao digits: ໑=1, ໒=2, ໓=3,
   ໔=4, ໕=5, ໖=6, ໗=7, ໘=8, ໙=9, ໐=0. The Lao ໒ (2) is a loopy glyph easily
   mistaken for "8" or "3". Report which numeral system you believe each
   glyph belongs to.
4. Never guess. If a glyph cannot be read, write "unsure" — the survey's own
   rule was: if unsure, write "unsure"; do not guess.
5. Hand-drawn subdivisions: report each part's number as its own row, and
   say in the comment that they belong to one printed building.
6. Annotations may be rotated — written from any side of the sheet.
7. Names and notes (shop names, "under construction", "vacant", Lao text)
   are annotations too: transcribe them as type name / note. Transcribe Lao
   text in Lao script if you can; otherwise describe it as "Lao text" and
   give your best reading in the comment.
8. Two-glyph readings such as "10" are implausible as floor counts here
   (see rule 2): report them literally and flag them.

Output ONLY the Markdown table (plus, if the page has no handwriting at
all, the single line: NO ANNOTATIONS). No introduction, no summary.

---

## Prompt 2 — Background research (verify the local rules)

Research task, with sources cited for every claim:

1. Building height regulations in central Vientiane, Laos — especially
   around Chao Anouvong Stadium and the historic centre. Is there a height
   limit of about 7 floors (or a metre limit that implies it)? Which
   regulation or plan sets it, and where does it apply?
2. The WUCAS project (Well-being Urban Development Centered on the Chao
   Anouvong Stadium), JICA-supported: what is it, who runs it, and what is
   its current status?
3. Current OpenStreetMap coverage of the area bounded by Samsenthai Road,
   Rue de Saigon, Hengbounnoy Street and Rue Settathirath in Vientiane:
   how many buildings are mapped, and how many already carry a
   building:levels tag? (Use the Overpass API or another queryable source,
   and state the query and the date.)

Answer in English, structured by the three questions, with a source link
for each fact. Where sources disagree or you cannot confirm a claim, say
so explicitly instead of smoothing it over.
