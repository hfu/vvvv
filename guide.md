# Can we do this in our city? — a guide for counterparts

*For JICA staff, Lao counterparts, and anyone else judging whether the
Vientiane paper-map workshop is a model worth copying. Short answer:
yes, if you can print paper maps and walk — the demanding part is not
the workshop, it is the return trip afterwards, and this page is
mostly about that.*

## What the participants actually did

The workshop itself was deliberately low-tech. Teams of participants
received printed paper atlases of their assigned sector, walked it,
and wrote building floor counts, names and uses onto the paper with
pens and pencils. Nobody needed a smartphone app, an OpenStreetMap
account, mobile data, or charged batteries. Local knowledge did the
work that matters most: the surveyors knew, for example, that
buildings in this part of Vientiane do not exceed about seven floors —
a fact that later caught misreadings no software could have caught
on its own.

If your participants can walk the area and write numbers on paper,
they can do this part. That is the point of the design.

## What happened after the workshop (the return trip)

This is the part to budget for. In Vientiane it looked like this:

| Step | Who did it | What it took |
|---|---|---|
| Scanning the 12 annotated sheets | Organiser | A office scanner, an afternoon |
| Transcribing 504 annotations | AI assistants, from 300 dpi renders, following [published prompts](agent-prompts.md) | Machine time over ~2 days; every reading spot-checked against cross-team duplicates |
| Cross-checking sectors covered by two teams | AI assistants + organiser's judgement on conventions | Included above |
| Georeferencing readings onto OSM buildings | Software pipeline written for the purpose, validated by name matches | Included above |
| Deciding the rules (what counts as settled, what goes to the queue) | Organiser | The human decisions in [Method](METHODOLOGY.md) |
| Entering 118 values into OSM, checking the 210 queue items | Organiser, by hand, in the iD editor | A focused session with the [review page](review.html) |
| Merging, publishing, documenting | Organiser | Small pull requests, each reviewed before merging |

Two honest observations from this division of labour:

- **The transcription and matching are automatable; the judgement is
  not.** Deciding that composite notations (`6+1`) mean a sum, that a
  reading of "10" in a seven-floor city is suspect, or that two teams
  counted the same building differently — those calls were made by a
  person who knew the place, and the system was built to *route*
  uncertain cases to that person rather than decide them.
- **In this instance the transcription was done by AI agents.** The
  exact prompts are [published](agent-prompts.md) so the step can be
  repeated or audited. The same work could be done by the participants
  themselves in a follow-up session (typing their own sheets into a
  spreadsheet is a good second workshop), or by volunteers — budget
  days, not hours, if people do it by hand.

## What you need

- **A printable map of your area.** The atlases here were made with
  [Zukaku](https://github.com/dwg7/zukaku), which builds them from
  OpenStreetMap data. Your area needs reasonable OSM building coverage
  to match readings against afterwards — check that first; it is the
  one hard prerequisite.
- **Printing** for one atlas per team (here: 8 sector booklets), plus
  pens that survive fieldwork.
- **A scanner** (a phone camera can substitute, with more
  georeferencing error to manage).
- **One organiser** who knows the area, holds an OSM account, and owns
  the return trip: transcription, checking, uploading, documenting.
  In Vientiane that role took parts of several days spread over two
  weeks — the workshop day is the small part.
- **A place to publish the working files.** Here it is this
  repository: scans, transcriptions, proposals and the review tool
  all live together, so the work can be inspected and continued by
  others.

## What it costs, roughly

Printing and scanning are office costs. The software used is
open-source throughout (Zukaku, OpenStreetMap, the iD editor, GitHub
Pages). The real currency is the organiser's time on the return trip,
and one editing session. There is no per-participant cost and no
licence anything.

## When this fits — and when it doesn't

**It fits if** your goal is ground-truth attributes (floor counts,
names, uses) for an area people can walk; your participants are more
comfortable with paper than with mapping apps; and someone is willing
to own the return trip.

**It fits less well if** you need the data in OSM the same day (the
return trip here took days, deliberately — cross-checking is where
the quality comes from), if the area's buildings are not yet in OSM at
all (then a different, building-tracing workflow comes first), or if
nobody can take the organiser role.

## The results, so you can judge

118 buildings received a floor count, from 399 floor-count readings,
with 210 further readings held in a review queue for stated reasons
rather than silently dropped or blindly uploaded. The full numbers
are in [Results](data/statistics.md); the method is in
[Method](METHODOLOGY.md), written to be audited; and the raw material
— scans, transcriptions, proposals — is all in
[Data](data/index.md). Judge it by those, not by this page.
