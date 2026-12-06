# Story mapping suite

Evaluates AI skills and plugins that do **user story mapping**, the method Jeff Patton named in
2008 and set out in *User Story Mapping* (O'Reilly, 2014). Part of the [testbed](../README.md).

**Status:** drafted Dec 6, 2026. One shakedown run (canon-2 only, pre-review, not a baseline): see
[`LEARNING.md`](LEARNING.md). Intended as a collaboration with Jeff Patton, who
created user story mapping; he hasn't been asked yet. If he agrees, he sees the canon answer keys
before the first run and the learning log before anything is published.

## Six scenarios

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
disagree, trust the canon one: nobody taking the test wrote it.

The two canon maps teach the two meanings of "slice". In canon-1, slices are **releases that
build on each other**, ordered by key results. In canon-2, slices are **alternative outcomes** on
one backbone: a different goal selects different tasks, and nothing is cumulative. An entrant that
can't tell them apart fails one of the two.

## Entrants

| Entrant | Author | What it is |
|---|---|---|
| [patton-story-mapping-plugin](entrants/patton-story-mapping-plugin.yaml) | Jeff Patton | Claude plugin, 17 skills, one guided path |
| [pm-skills-story-mapping](entrants/pm-skills-story-mapping.yaml) | Dean Peters | Two standalone skills |
| [pm-skills-story-mapping-plus](entrants/pm-skills-story-mapping-plus.yaml) | Dean Peters | Those two plus six neighboring skills |

Entrant files describe where to get each one and how to load it. The entrants themselves are
never copied into this repo.

## Predictions (Dec 6, 2026, before any run; not edited afterward)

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

## Run it yourself

1. Clone the repo and read [`../harness/README.md`](../harness/README.md).
2. Pick the entrants your agent can run (each entrant file's `runs_on` says where it works).
3. Open your agent in this folder and ask it to walk you through a first pass. It follows
   [`CLAUDE.md`](CLAUDE.md). A first pass is one try of each scenario per entrant.
4. Share what you find: open an issue or pull request with your learning log entries.

## Files

```
CLAUDE.md        step-by-step instructions any agent can follow to run this suite
rubric.md        criteria, grouped by source; the spine is Patton's "Six Simple Steps to Story Mapping"
scenarios/       the six scenarios, their fixtures (what the entrant sees) and answer-keys/ (what
                 only the judge sees). The two canon fixtures were transcribed and analyzed by
                 Dean Peters from the original sources
entrants/        one file per entrant: source, license, how to load, run settings
results/         scored summaries, committed after review (none yet)
```
