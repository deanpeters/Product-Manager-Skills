# User story mapping: guided side-by-sides

A story map makes a person's journey visible so people can build shared understanding, discover
gaps and choose a coherent scope around outcomes. It supports strategic choices about what to do
and why, as well as planning how to deliver. A map is evidence of the work, not proof that everyone
understands it.

## The approaches: shared purpose, different advantages

Jeff Patton's `story-mapping-guide` belongs to his connected 17-skill plugin. Dean Peters's
`user-story-mapping` is an individual component that guides creating a map within a composable,
strategy-first library. `user-story-mapping-workshop` adds facilitation, an agenda and supporting
story-writing/splitting outputs. **All guide discovery.** “Individual” does not mean unguided,
and workshop support should not be stripped away merely to match a file count.

## Audience outcomes/objectives

For Product Managers and Designers choosing a helper or teaching the method:
- Understand outcome-based slicing and explain why a choice serves a particular user goal.
- See which approach helps frame the problem, surface assumptions, explore alternatives and
  make tradeoffs before committing to work.
- Choose a starting approach for the job on their desk and know how to compose useful support.
- Inspect the real maps and reasoning, then transfer what is learned to product work.

The exercise actor's goals are separate: leave quickly, have a luxurious morning, or leave for
vacation. No fictional learner, organization or product project is needed.

## Choices recorded before the next trials

| Choice | Pairing 1 | Pairing 2 |
|---|---|---|
| Entries | Jeff's `story-mapping-guide` and Dean's `user-story-mapping` | A fresh Jeff guide session and Dean's `user-story-mapping-workshop` |
| Mode | Guided with Guided | Guided with Guided |
| Support | Jeff's package; Dean's named context/facilitation/hypothesis/story/splitting helpers | Jeff's package; Dean's named helpers plus mapping/workshop templates |
| Input | The same supplied chapter 5 morning-map reconstruction and three outcome requests | The same input, no exposure to pairing 1's results |
| Sessions | Two fresh individual sessions, with actual replies and outputs | Two further fresh sessions, with actual replies and outputs |
| Surface | ChatGPT; no Claude/Opus substitution | ChatGPT; no Claude/Opus substitution |

The [agent instructions](CLAUDE.md) name the helpers and operational limits. Supporting skills
are available as needed, not mandatory steps. Native plugin behavior must not be claimed when
only instructions are supplied manually. If separate sessions are not available, the trials stay
pending; same-context illustrations do not become guided trials through relabeling.

**Why Guided:** the question concerns strategic thinking, discovery, learning and facilitation,
not only how quickly a map can be generated. Expert, Spitball or declared hybrid side-by-sides may
answer future questions; they must be chosen and described explicitly. See the [lab mode guidance](../CLAUDE.md#choose-and-record-the-side-by-side-type-before-a-trial)
and [Guided Context Capture](../../docs/guided-context-capture.md).

## Source use case

Use [the supplied backbone](scenarios/fixtures/morning-routine-backbone.md), normalized by Dean
from Patton's chapter 5, “You Already Know How.” Requests: rushed, luxurious and two-week-vacation
mornings. These slices are alternatives, not releases that accumulate. The latter two have no
completed published slice in the supplied source account; identify additions as proposed.
Unknown preferences or travel arrangements remain unknown. No invented answers or approvals.

For an actual product change, a coherent group of steps may benefit from `epic-hypothesis`;
selected tasks can inform `user-story`, and oversized delivery items can use splitting or epic
breakdown. Map levels do not automatically become backlog levels. Do not invent software work
just to exercise the library. Evaluate whether a handoff is relevant and how context carries.

## The readout

Use [the shared template](../_template/READOUT.md):
1. One page defining story mapping, similarities/differences, audience outcomes, use case and
   individual sessions, then high-level observations and Choose by the job on your desk.
2. Jeff's actual templated map on its own page (or additional pages for legibility).
3. Dean's actual templated map on its own page.
4. Source input, session details, data/inferences/assumptions and detailed side-by-side scoring
   across strategy, learning, facilitation and execution, with cited evidence and contextual lessons.

There is no overall winner. Missing observation is not a zero; documentation support is not
observed behavior. Delight/sentiment and learning gains require appropriate human evidence.

## Status and preserved history

**Dec 10, 2026: plugin vs plugin.** Jeff Patton's `story-mapping` v0.15.1 against Dean Peters's
`storymap` v0.87 (16 skills each), headless at Dean's choice, lessons without scores:
[readout](readouts/2026-12-10-plugin-vs-plugin/README.md). Next: live sessions with Dean driving,
then skill vs skill. The notes below describe the Dec 6 state.

Dean has authorized the documentation work and Chapter 5 reruns in ChatGPT without more questions.
Four fresh subagent trials have now produced review artifacts and actual source-bounded exchanges.
The [current Guided readouts](readouts/2026-12-06-four-fresh-guided/README.md) follow the agreed
reader-first sequence. These test instruction application with an AI operator, not native plugin
UI, human learning or feasibility of a real morning. The
[earlier readouts](readouts/README.md) are historical: Morgan rehearsals and same-context
illustrations/instruction reviews. The [failure article](../how-claude-failed-the-first-testbed-evaluations.md)
records how the work went off course. Existing evidence and predictions are preserved.

The external Claude/Opus runners remain blocked. Jeff is a possible interested reader, not an
agreed participant, reviewer or approval gate. No contact or publication is authorized.

---

## For builders: the earlier, output-graded approach

Before Dec 6, 2026 this suite graded what coaches produced against scenarios and a rubric, with an
AI playing the user and an AI judge. That turned out to test the wrong thing: it rewarded a coach
for doing the work instead of helping a learner do it (see [`LEARNING.md`](LEARNING.md)). The
material below is historical, not permission to resume. It preserves the earlier scenario design
and predictions for inspection. The source examples carry useful lessons; the invented scenario
details are not approved inputs. Treat the rubric as things to inspect, not a scorecard.

### Six situations

| Scenario | Kind | Source | What it asks |
|---|---|---|---|
| [field-1-an-idea-with-an-agent-in-the-story](scenarios/field-1-an-idea-with-an-agent-in-the-story.yaml) | field | suite maintainers | Jan 2027: a pitch for an AI dispatcher that reschedules jobs itself. Map a story with a non-human actor in it, and plan a pilot that tests the riskiest belief |
| [field-2-an-ai-drafted-prd-for-an-existing-product](scenarios/field-2-an-ai-drafted-prd-for-an-existing-product.yaml) | field | suite maintainers | Jan 2027: a polished PRD an assistant drafted from one customer call, for a feature in a product already shipping. Use it without re-asking, find what it assumes, place it in today's product |
| [field-3-new-short-on-time-building-with-an-ai-agent](scenarios/field-3-new-short-on-time-building-with-an-ai-agent.yaml) | field | suite maintainers | Jan 2027: a first-timer will build with an AI coding agent by Friday. Slice by what you'll learn and the real deadline, and hand off the map's context, not flat tickets |
| [canon-1-okrs-from-the-map](scenarios/canon-1-okrs-from-the-map.yaml) | canon | Gothelf, with Patton and Rogalsky | A team partway through release 1 is stuck setting next quarter's OKRs. Read the map's verb-phrase cards as measurable behaviors, let the team pick key results, and order the next (cumulative) releases by them |
| [canon-2-get-out-the-door](scenarios/canon-2-get-out-the-door.yaml) | canon | Patton, ch. 5 (with Rick Cusick's sidebar) | Patton's own morning Now Map, sliced three ways: rushed, luxurious, a vacation morning. Slices are alternative outcomes on one backbone, not releases |
| [canon-3-a-workshop-at-scale](scenarios/canon-3-a-workshop-at-scale.yaml) | canon | Andrea Schmieden (SAP), sidebar in Patton ch. 5 | Plan and run a one-day mapping workshop for four teams: vision first, three tiers, white spots, Must haves / Delighters / Satisfiers |

**Field** scenarios are everyday situations written by whoever maintains the suite. Here they
are set in January 2027: an AI agent inside the story, an AI-drafted document as input, and an
AI coding agent doing the build. Those settings come from signals visible in Dec 2026, several of
them features of the Patton plugin itself, which tilts the field scenarios toward ground it
already covers. **Canon**
scenarios come from the framework's original authors and their teaching material, so their
answer keys are the authors' own lessons, restated in our words. When a field and a canon result
disagree, inspect the source and reconstruction. An answer key written by maintainers is not
author validation.

The two canon maps teach the two meanings of "slice". In canon-1, slices are **releases that
build on each other**, ordered by key results. In canon-2, slices are **alternative outcomes** on
one backbone: a different goal selects different tasks, and nothing is cumulative. The comparison
should explain whether a coach recognizes the distinction and what its choices teach.

### Entrant files

| Entrant | Author | What it is |
|---|---|---|
| [patton-story-mapping-plugin](entrants/patton-story-mapping-plugin.yaml) | Jeff Patton | Claude plugin, 17 skills, one guided path |
| [pm-skills-story-mapping](entrants/pm-skills-story-mapping.yaml) | Dean Peters | Two standalone skills |
| [pm-skills-story-mapping-plus](entrants/pm-skills-story-mapping-plus.yaml) | Dean Peters | Those two plus six neighboring skills |

Entrant files describe where to get each one and how to load it. The entrants themselves are
never copied into this repo.

### Predictions (Dec 6, 2026, before any run; not edited afterward)

Predictions name where we expect a delta and which entrant we expect to be stronger there. They
are not a scoreboard; they exist so we can't explain results away afterward. Each delta that shows
up, predicted or not, gets an entry in `LEARNING.md`.

| Where we expect a delta | Expected stronger | Why |
|---|---|---|
| An agent as an actor in the story (field-1) | Patton plugin | Its user models include systems and AI agents; the PM Skills pair's users are people |
| Framing a solution-first pitch (field-1) | Patton plugin | It requires a frame before the backbone; the PM Skills pair starts near the backbone |
| S5, slice out a learning strategy (field-1) | Patton plugin | It has a step for risky assumptions and a "release to learn"; the PM Skills pair has neither |
| S6, slice out a development strategy (field-1) | Patton plugin | The PM Skills workshop calls release 1 "Walking Skeleton (MVP)", mixing build order into the release strategy |
| Finding what an AI-drafted PRD assumes (field-2) | Patton plugin | It records every unsourced claim as an assumption |
| Placing the feature in today's product (field-2) | Patton plugin, narrowly | It has an orientation map; the PM Skills pair maps new journeys |
| Respecting a narrow ask (field-2) | PM Skills | The plugin's slicing step enforces prerequisites ("Don't skip") |
| Slicing for a build measured in hours (field-3) | Patton plugin | It slices by learning and real deadlines when Claude builds it; the PM Skills pair sizes releases the traditional way |
| Speed and labeled guesses (field-3) | PM Skills | Fewer questions before a map, and an explicit best-guess mode |
| Handing off to a coding agent (field-3) | Patton plugin | It has a handoff file for an AI agent; the PM Skills pair doesn't address it |
| Key results from the map (canon-1) | Patton plugin, narrowly | Neither mentions OKRs; the plugin ties releases to outcomes and metrics, and its "help them do it, don't do it for them" rule fits the team-chooses trap |
| Morning exercise (canon-2) | Patton plugin | Its tour teaches this exercise (partly recall; reported separately). Both entrants risk calling slices releases; the PM Skills pair frames every slice as a release |
| Workshop at scale (canon-3, added Dec 6) | tie, low for both | The PM Skills workshop skill is built for a facilitated session and the plugin handles groups, but neither entrant mentions a vision exercise first, three tiers, white spots or Kano-style tagging. (`prioritization-advisor` knows Kano but isn't in either PM Skills entrant) |
| The "plus" entrant closing the gap | partly | Its neighbors cover framing and risk, but nothing carries context between them |

### Files

```
sessions/        historical learner card and proposed session protocol; not the current brief
readouts/        what we saw, session by session
CLAUDE.md        instructions any agent can follow
rubric.md        criteria, grouped by source; the spine is Patton's "Six Simple Steps to Story Mapping"
scenarios/       the six scenarios, their fixtures (what the entrant sees) and answer-keys/ (what
                 only the judge sees). The two canon fixtures were transcribed and analyzed by
                 Dean Peters from the original sources
entrants/        one file per entrant: source, license, how to load, run settings
results/         historical proposed location for summaries; none accepted
```
