# Can we do this in our city? — a guide

*For JICA staff, Lao counterparts, and others who ask: can we copy
this workshop? Short answer: yes, if you can print paper maps and
walk. The workshop is the easy part. The work after the workshop —
the return trip — is the part to plan for. This page is about that.*

## What the participants did

The workshop used no new technology. Each team got a printed paper
atlas of one sector. They walked the sector. They wrote floor counts,
names, and uses on the paper, with pens and pencils.

No smartphone app. No OpenStreetMap account. No mobile data. No
batteries.

Local knowledge did the most important work. The teams knew that
buildings in this part of Vientiane are at most about seven floors.
Later, that one fact caught wrong readings that software alone would
have missed.

If your participants can walk and write numbers on paper, they can do
this part. That is the point.

## The return trip: the work after the workshop

Plan time and a person for this part. In Vientiane it went like this:

| Step | Who did it | What it took |
|---|---|---|
| Scan the 12 sheets with writing | Organiser | An office scanner, one afternoon |
| Read 504 notes from the scans | AI assistants, with [published prompts](agent-prompts.md) | About two days of machine time; readings checked against the second team's readings |
| Check sectors that two teams covered | AI assistants, with the organiser's decisions | Part of the same work |
| Place readings on the map, match them to buildings | A small program, checked by name matches | Part of the same work |
| Set the rules: what is clear, what goes to the queue | Organiser | Human decisions — see [Method](METHODOLOGY.md) |
| Type 118 values into OpenStreetMap; check 210 queue items | Organiser, by hand, in the iD editor | One focused session, with the [review page](review.html) |
| Publish and document the work | Organiser | Small steps, each checked before it went public |

Two honest points:

- **Software can do the reading and matching. It cannot do the
  judging.** Is `6+1` a sum? Is a reading of "10" wrong in a city of
  seven-floor buildings? Did two teams count the same building in two
  ways? A person who knows the place must decide. So the system sends
  every hard case to that person. It does not decide alone.
- **Here, AI assistants did the reading.** We published the
  [exact prompts](agent-prompts.md), so anyone can check or repeat
  that step. People can also do it: participants can type up their own
  sheets in a second workshop, or volunteers can read them. By hand,
  plan days, not hours.

## What you need

- **A printed map of your area.** We used
  [Zukaku](https://github.com/dwg7/zukaku). It builds paper atlases
  from OpenStreetMap data. Check one thing first: your area needs
  buildings in OpenStreetMap, so readings can be matched to them
  later. This is the one hard need.
- **Printing**: one atlas per team. Here, eight sector booklets. Pens
  that work in the field.
- **A scanner.** A phone camera can work, but positions get less
  exact.
- **One organiser.** A person who knows the area, has an
  OpenStreetMap account, and owns the return trip: reading, checking,
  uploading, documenting. In Vientiane this took parts of several
  days, spread over two weeks. The workshop day is the small part.
- **A place to publish the files.** Here, it is this website: scans,
  readings, proposals, and the review tool in one place, open for
  anyone to check and to continue.

## What it costs

Printing and scanning are normal office costs. All the software is
free and open: Zukaku, OpenStreetMap, the iD editor, GitHub Pages.
No licences. No cost per participant. The real cost is the
organiser's time.

## When this fits, and when it does not

**It fits if** you want ground facts — floor counts, names, uses —
for an area people can walk; your participants like paper more than
apps; and one person will own the return trip.

**It does not fit if** you need the data in OpenStreetMap on the same
day. Here the return trip took days, on purpose: the checking is
where the quality comes from. It also does not fit if your area has
no buildings in OpenStreetMap yet — then drawing the buildings comes
first, with a different method. And it does not fit if nobody can be
the organiser.

## Judge it by the results

118 buildings got a floor count, from 399 floor-count readings.
210 readings are in a review queue, each with a reason. We did not
drop them in silence, and we did not upload them blind.
See [Results](data/statistics.md) for the numbers,
[Method](METHODOLOGY.md) for how we worked, and
[Data](data/index.md) for the raw material.
