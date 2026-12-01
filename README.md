# From paper back to the map

<p class="lede">At a field mapping workshop in Vientiane, Laos, teams walked the
city with printed paper maps and wrote what they found — building floor
counts, names, uses — directly onto the paper. This site is the return
trip: how that handwriting was read, checked, and carried back into
OpenStreetMap, and how you could do the same in your city.</p>

<div class="stats">
  <div class="stat"><b>118</b><span>buildings receive a floor count<br>(building:levels) in OpenStreetMap</span></div>
  <div class="stat"><b>504</b><span>handwritten annotations<br>transcribed from the paper</span></div>
  <div class="stat"><b>12</b><span>annotated sheets,<br>8 sectors, 7 teams</span></div>
</div>

<div class="cards">
  <div class="card">
    <h3>Can we do this in our city?</h3>
    <p>You run workshops, or work with a mapping community, and you are
    wondering whether this paper-first approach would work for you —
    what it takes, what it costs, and which parts need people like you
    rather than software.</p>
    <p><a href="guide.html">Read the guide: what happened, and what you would need →</a></p>
  </div>
  <div class="card">
    <h3>Do the upload work</h3>
    <p>You are here to put the values into OpenStreetMap. The review
    page lists every proposal with its evidence and an iD link, and
    checks your progress against OSM itself.</p>
    <p><a href="review.html">Open the review page →</a></p>
  </div>
</div>

## What happened, in five steps

1. **Print.** Paper atlases of central Vientiane (eight sectors around
   Chao Anouvong Stadium) were printed with
   [Zukaku](https://github.com/dwg7/zukaku), an open-source tool that
   turns OpenStreetMap data into printable map books.
2. **Walk and write.** At the workshop (19 November 2026, JICA Laos
   Office, WUCAS-related), participant teams surveyed their sectors on
   foot and wrote floor counts and names onto the paper — no apps, no
   accounts, no batteries.
3. **Scan and transcribe.** The sheets were scanned
   ([team 0](src/team0.pdf) … [team 6](src/team6.pdf)) and every
   annotation was transcribed — 504 in total. Where two teams covered
   the same sector, their readings were cross-checked against each
   other.
4. **Match to the map.** Each reading was georeferenced and matched to
   an OpenStreetMap building. Readings the material could not settle —
   conflicts, unreadable glyphs, values above the local height limit —
   were not guessed; they went to a review queue with the reason
   attached. 118 buildings came out as solid proposals.
5. **Upload, by hand.** The organiser enters each value in the iD
   editor under his own account, looking at the evidence for each
   building. Nothing is uploaded automatically. The
   [review page](review.html) tracks progress by reading OpenStreetMap
   itself — OSM is the record of what is done.

The full account is in [Results](data/statistics.md) (the numbers),
[Method](METHODOLOGY.md) (how the readings were produced and checked),
and [Design](DESIGN.md) (why the project is built the way it is).

## What's here

- **[Guide — Can we do this?](guide.md)** — for JICA staff, Lao
  counterparts, and anyone judging whether to run this in their city:
  what you need, what it costs, what people did vs what software did.
- **[Results](data/statistics.md)** — what the material added to the
  map, sector by sector, including what was held back and why.
- **[Method](METHODOLOGY.md)** — transcription, georeferencing and
  cross-checking, written so the work can be audited and repeated.
- **[Design](DESIGN.md)** — the project's aims and architecture,
  including why progress is read back from OSM and why this site is
  self-contained.
- **[Data](data/index.md)** — every sheet's transcriptions, the
  georeferenced readings, and the proposal files, sector by sector.
- **[Review page](review.html)** — the working tool for the upload
  itself.
- **[Instructions for helper agents](agent-prompts.md)** — the exact
  prompts given to the AI assistants that did the transcription, so
  that part of the work is reproducible too.

Uploads to OpenStreetMap are ordinary edits by the workshop organiser
under his own account, assisted by AI agents — not automated edits.
See [Method](METHODOLOGY.md) for the framing.
