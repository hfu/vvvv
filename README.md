# From paper back to the map

<p class="lede">In Vientiane, Laos, workshop teams walked the city with printed
paper maps. They wrote what they found on the paper: floor counts,
names, uses. This site shows how we read that handwriting, checked it,
and put it into OpenStreetMap. It also shows how you can do the same
in your city.</p>

<div class="stats">
  <div class="stat"><b>118</b><span>buildings get a floor count<br>(building:levels) in OpenStreetMap</span></div>
  <div class="stat"><b>504</b><span>handwritten notes<br>read from the paper</span></div>
  <div class="stat"><b>12</b><span>sheets with writing,<br>8 sectors, 7 teams</span></div>
</div>

<div class="cards">
  <div class="card">
    <h3>Can we do this in our city?</h3>
    <p>You run workshops, or you work with a mapping community. You want
    to know: does this paper-first way work for us? What does it take?
    What does it cost? Which parts need people, and which parts can
    software do?</p>
    <p><a href="guide.html">Read the guide →</a></p>
  </div>
  <div class="card">
    <h3>Do the upload work</h3>
    <p>You are here to put the values into OpenStreetMap. The review page
    lists each building, its value, and the evidence. It also checks
    your progress against OpenStreetMap.</p>
    <p><a href="review.html">Open the review page →</a></p>
  </div>
</div>

## What happened, in five steps

1. **Print.** We printed paper atlases of central Vientiane with
   [Zukaku](https://github.com/dwg7/zukaku), a free tool that makes map
   books from OpenStreetMap data. Eight sectors, around Chao Anouvong
   Stadium.
2. **Walk and write.** On 19 November 2026, at a workshop at the JICA
   Laos Office, teams walked their sectors and wrote floor counts and
   names on the paper. No apps. No accounts. No batteries.
3. **Scan and read.** We scanned the sheets
   ([team 0](src/team0.pdf) … [team 6](src/team6.pdf)) and read every
   note: 504 in total. Two teams covered some sectors. We checked their
   readings against each other.
4. **Match to the map.** We placed each reading on the map and matched
   it to an OpenStreetMap building. We did not guess the hard cases.
   Unclear readings went to a review queue, each with a reason.
   118 buildings came out as clear proposals.
5. **Upload, by hand.** The organiser types each value into the iD
   editor, under his own account. He checks the evidence for each
   building first. Nothing is uploaded by a program. The
   [review page](review.html) reads OpenStreetMap to show what is
   done. OpenStreetMap is the record.

More detail: [Results](data/statistics.md) for the numbers,
[Method](METHODOLOGY.md) for how we read and checked the sheets, and
[Design](DESIGN.md) for why the project is built this way.

## What is here

- **[Guide](guide.md)** — Can we do this in our city? What you need,
  what it costs, who does what.
- **[Results](data/statistics.md)** — What the workshop added to the
  map, sector by sector. It also lists what we held back, and why.
- **[Method](METHODOLOGY.md)** — How we did the work, step by step, so
  others can check it and repeat it.
- **[Design](DESIGN.md)** — The goals of the project, and how the
  parts fit together.
- **[Data](data/index.md)** — All the readings, sector by sector, and
  the proposal files.
- **[Review page](review.html)** — The tool for the upload work.
- **[Prompts for helper agents](agent-prompts.md)** — AI assistants
  read the handwriting. These are the exact prompts we gave them, so
  that step can be checked and repeated too.

The uploads are normal edits by the workshop organiser, under his own
OpenStreetMap account. AI assistants helped with the reading and
checking. No edit is automatic.
