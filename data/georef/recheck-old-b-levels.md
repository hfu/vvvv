# Re-check: B ways with building:levels in OSM, proposed only under the old fit

Made by `scripts/recheck_old_b_levels.py` (read-only OSM API). Nothing here edits OSM.
Each row: a building that has a value in OSM, and that was proposed from a note that
the new model (seam-grid, PR #14) places elsewhere. Check each in iD by eye.

17 ways.

| Way (iD) | OSM now | Edited | Sector | Old note → value | Same note now falls on | Verdict |
|---|---|---|---|---|---|---|
| [40306701](https://www.openstreetmap.org/edit?way=40306701) | 2 | 2026-12-07 v7 | B3 | P11, P12 → 2 | P11 (2): [40306701](https://www.openstreetmap.org/edit?way=40306701) (OSM 2)<br>P12 (2): [773579764](https://www.openstreetmap.org/edit?way=773579764) (OSM –, proposal 2) | OK: a note with the same reading still lands on this building |
| [373889333](https://www.openstreetmap.org/edit?way=373889333) | 1 | 2026-12-07 v8 | B2 | 2:H28 → 1 | 2:H28 (1): [373889333](https://www.openstreetmap.org/edit?way=373889333) (OSM 1) | OK: a note with the same reading still lands on this building |
| [373889340](https://www.openstreetmap.org/edit?way=373889340) | 1 | 2026-12-07 v3 | B2 | 2:H33 → 1 | 2:H33 (1): [775079531](https://www.openstreetmap.org/edit?way=775079531) (OSM 1) | CHECK in iD: no note with this value lands here now |
| [374565098](https://www.openstreetmap.org/edit?way=374565098) | 2 | 2026-12-07 v3 | B1 | N48 → 5 | N48 (5): [875750341](https://www.openstreetmap.org/edit?way=875750341) (OSM –, proposal 5) | CHECK in iD: no note with this value lands here now (OSM 2 differs from old proposal 5) |
| [374565102](https://www.openstreetmap.org/edit?way=374565102) | 5 | 2026-12-07 v5 | B2 | 2:H1 → 5 | 2:H1 (5): [374565102](https://www.openstreetmap.org/edit?way=374565102) (OSM 5) | OK: a note with the same reading still lands on this building |
| [770829140](https://www.openstreetmap.org/edit?way=770829140) | 5 | 2026-12-07 v3 | B4 | 6:K42 → 5 | 6:K42 (5): [239451833](https://www.openstreetmap.org/edit?way=239451833) (OSM 5) | CHECK in iD: no note with this value lands here now |
| [772945716](https://www.openstreetmap.org/edit?way=772945716) | 1 | 2026-12-07 v2 | B4 | 6:K47 → 1 | 6:K47 (1): [772945715](https://www.openstreetmap.org/edit?way=772945715) (OSM 1) | CHECK in iD: no note with this value lands here now |
| [773578389](https://www.openstreetmap.org/edit?way=773578389) | 2 | 2026-12-07 v2 | B4 | 6:K14 → 2 | 6:K14 (2): [773578389](https://www.openstreetmap.org/edit?way=773578389) (OSM 2) | OK: a note with the same reading still lands on this building |
| [773809628](https://www.openstreetmap.org/edit?way=773809628) | 2 | 2026-12-07 v2 | B3 | P51 → 2 | P51 (2): [773809628](https://www.openstreetmap.org/edit?way=773809628) (OSM 2) | OK: a note with the same reading still lands on this building |
| [775079525](https://www.openstreetmap.org/edit?way=775079525) | 1 | 2026-12-07 v2 | B2 | 2:H38 → 1 | 2:H38: no building | CHECK in iD: no note with this value lands here now |
| [775079531](https://www.openstreetmap.org/edit?way=775079531) | 1 | 2026-12-07 v2 | B2 | 2:H34 → 1 | 2:H34 (1): [775079532](https://www.openstreetmap.org/edit?way=775079532) (OSM 1) | CHECK in iD: no note with this value lands here now |
| [775079534](https://www.openstreetmap.org/edit?way=775079534) | 1 | 2026-12-07 v2 | B2 | 2:H36, 2:H37 → 1 | 2:H36 (1): [775079534](https://www.openstreetmap.org/edit?way=775079534) (OSM 1)<br>2:H37 (1): [775079525](https://www.openstreetmap.org/edit?way=775079525) (OSM 1) | OK: a note with the same reading still lands on this building |
| [775079535](https://www.openstreetmap.org/edit?way=775079535) | 1 | 2026-12-07 v2 | B2 | 2:H35 → 1 | 2:H35 (1): [775079533](https://www.openstreetmap.org/edit?way=775079533) (OSM 1) | CHECK in iD: no note with this value lands here now |
| [808014782](https://www.openstreetmap.org/edit?way=808014782) | 2 | 2026-12-07 v2 | B2 | 2:H15 → 2 | 2:H15 (2): [808014772](https://www.openstreetmap.org/edit?way=808014772) (OSM 2) | CHECK in iD: no note with this value lands here now |
| [808014783](https://www.openstreetmap.org/edit?way=808014783) | 2 | 2026-12-07 v2 | B2 | 2:H14 → 2 | 2:H14 (2): [808014770](https://www.openstreetmap.org/edit?way=808014770) (OSM 2) | CHECK in iD: no note with this value lands here now |
| [808014785](https://www.openstreetmap.org/edit?way=808014785) | 3 | 2026-12-07 v2 | B2 | 0:G14, 2:H11 → 3 | 0:G14 (3): [808014785](https://www.openstreetmap.org/edit?way=808014785) (OSM 3)<br>2:H11 (3): [808014785](https://www.openstreetmap.org/edit?way=808014785) (OSM 3) | OK: a note with the same reading still lands on this building |
| [1467271499](https://www.openstreetmap.org/edit?way=1467271499) | 3 | 2026-12-07 v2 | B2 | 2:H30 → 3 | 2:H30 (3): [1467271499](https://www.openstreetmap.org/edit?way=1467271499) (OSM 3) | OK: a note with the same reading still lands on this building |

OK: 8. CHECK: 9.
