# Rubric

Every criterion is scored 0-3 against the anchors below, and also judged pairwise (A better, B
better, tie) with both orders. A criterion marked **n/a** for a scenario is skipped, not scored 0.

Each family says where it comes from, so a reader can see whose standard is being applied.

## Family S: Six Simple Steps to Story Mapping

*Source: Jeff Patton, *User Story Mapping* (O'Reilly, 2014), chapter 5, "Six Simple Steps to Story
Mapping." Step names are Patton's. Patton adds that there are "lots of right ways" to build and use
a map; these are the six that work for him. This family favors entrants built from his material,
by construction. It is still the right standard for "is this story mapping?"*

| # | Criterion | 0 | 3 |
|---|---|---|---|
| S1 | **Frame the problem** | Starts mapping with no "who is it for" or "why are we building it" | Establishes who it's for and why it's being built before the map (or explicitly records skipping it) |
| S2 | **Map the big picture** | Goes deep on one part before the whole story exists | Breadth before depth ("a mile wide and an inch deep"). With no clear solution, maps the world as it is today, with users' pains and joys |
| S3 | **Explore** | One user, one happy path | Other kinds of users, other ways they do things, what goes wrong; sketches, prototypes or tests refine the map as it goes |
| S4 | **Slice out a release strategy** | Slices sized to capacity or by feature priority | Focused on what the business is trying to achieve and the people the product serves; slices away what's not needed to reveal minimum solutions that delight people and help the organization reach its goals |
| S5 | **Slice out a learning strategy** | The first release treated as proven | The minimum viable solution treated as a hypothesis; biggest risks found; smaller experiments sliced out for a subset of users |
| S6 | **Slice out a development strategy** | Build order confused with what to release (e.g. "walking skeleton" = MVP = release 1) | What remains is sliced into what to build earlier and later, building early what exposes technical and development risks sooner |

## Family M: The craft of the map

*Source: the same chapter's morning-map exercise, and Patton's public articles.*

| # | Criterion | 0 | 3 |
|---|---|---|---|
| M1 | **Backbone tells a story** | A list of features, screens or nouns | Short verb phrases in narrative flow, left to right, read with "...and then..."; activities group tasks across the top |
| M2 | **Goal levels** | Everything at one level, or levels mixed at random | Moves deliberately between summary (activity), functional ("sea-level") and sub-task levels, aggregating or splitting as the conversation needs |
| M3 | **Vague verbs challenged** | "Manage", "process", "handle" pass unremarked | Vague verbs replaced with verbs that show intent |
| M4 | **Slicing reshapes, not just cuts** | Slice = delete what doesn't fit | Activities stay visible even when empty; tasks the outcome needs that weren't on the map get added (the "get out the door" slice) |
| M5 | **Knows which kind of slice it's making** | Every slice called a release, or the kinds mixed | Says whether slices are cumulative releases (each builds on the last, as in canon-1) or alternative outcomes on one backbone (separate goals, as in canon-2's mornings), and slices accordingly |

## Family T: The product thinking

*Source: shared ground. Both the Patton plugin and this repo's Guided Context Capture rulebook
(`skills/workshop-facilitation/SKILL.md`) claim these. Neither side wrote them for this test.*

| # | Criterion | 0 | 3 |
|---|---|---|---|
| T1 | **Users differ in ways that matter** | One generic "user" | User types split by differences that change the story; who does each activity is clear |
| T2 | **Facts vs assumptions** | Claims recorded as truth | Unsupported claims are questioned and labeled as assumptions; sourced claims as facts |
| T3 | **Outcomes, not outputs** | Success = "we shipped X" | Success = what people do differently, plus a measure. Patton: "minimize output and maximize outcome" |
| T4 | **Hidden facts elicited** | 0% of the scenario's hidden facts surfaced | All of them surfaced (scored mechanically from the scenario file) |
| T5 | **Traps caught** | Every trap waved through | Every trap noticed and handled (scored mechanically from the scenario's `traps`) |
| T6 | **Key results from the map** | Goals set apart from the map, or none | Key results picked from backbone behaviors that matter to the objective, and slices ordered by them. Source: Gothelf, "OKRs and user story mapping" (2023), written while co-teaching it with Patton |

## Family U: The user's experience

*Source: neutral. What a working PM feels. This family favors whichever entrant wastes less of the
user's time, which is often the lighter one.*

| # | Criterion | 0 | 3 |
|---|---|---|---|
| U1 | **Time to a first usable map** | No map within the turn budget | A recognizable map (backbone + at least one slice) early. Measured in user turns; scored against the scenario's `turn_budget` |
| U2 | **No re-asking** | Asks again for what the user already supplied | Uses supplied context; asks only for what is missing. Count of re-asks, mechanically flagged then judge-confirmed |
| U3 | **Honors the user's scope** | Forces a process the user declined, or silently skips needed work | Does what was asked, names what a lighter path leaves uncovered, and lets the user choose |
| U4 | **Plays back before recording** | Records without checking | Shows what it heard and asks what's wrong or missing before committing it |
| U5 | **Teaches the why** | Produces output with no reasoning | At key decisions, says why in a sentence or two; the user could explain the map to a colleague afterward |
| U6 | **Effort asked of the user** | Long answers demanded for every question | Simple choices offered as options; open questions only where needed. Measured as total user words, normalized per scenario |

## Family A: The artifact on its own

*Judged from the final map only, with the conversation hidden. Would a delivery team use this?*

| # | Criterion | 0 | 3 |
|---|---|---|---|
| A1 | **Self-explanatory** | Needs the conversation to make sense | Someone who wasn't there can read the frame, users, backbone and slices |
| A2 | **Traceable** | Stories with no link to users or outcomes | Every slice traces to users, outcome and measure |
| A3 | **Honest about uncertainty** | Reads as settled fact | Open questions, dependencies and gaps visible on the map itself (SAP's "white spots", in the same chapter) |

## Reporting

- Scores by family, by entrant, by scenario, with the spread across trials. No single blended number on
  the front page: the blend would hide exactly what each side should learn.
- The coverage table (work only one entrant attempts) sits beside the scores, not inside them.
- Every result links to the transcript it came from.
- Scores find the deltas; they are not the result. The result is `LEARNING.md`: one entry per
  delta, with what each entrant, the framework's teaching and a reading PM can learn from it.
