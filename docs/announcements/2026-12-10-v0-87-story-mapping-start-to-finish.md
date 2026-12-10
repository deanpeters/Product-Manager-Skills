# v0.87: Story Mapping, Start to Finish

**Released:** December 10, 2026
**Library:** 97 skills, up from 95 (38 Component, 34 Interactive, 25 Workflow) + 6 commands
**New:** the `storymap` activity plugin (16 skills); `competitive-matrix`; `now-next-later-roadmap`; HTML visuals for the story map, the opportunity solution tree, and the roadmap

---

## Why this release

Story mapping is rarely one technique done alone. A good session frames the problem, gets to
know the people in the story, opens up more than one way to solve it, checks that the idea is
worth taking to market, and only then maps, slices, and splits. Most teams do the map and skip
the rest, then wonder why the Now slice is a list of features nobody asked for.

So v0.87 packages story mapping the way it's actually done: as **one activity, walked as a chain
of skills**. The workshop leads, and offers each neighbor skill as a stop when the session needs
it. You don't have to run every stop. Every skill still runs on its own.

## The `storymap` plugin

```text
/plugin marketplace add deanpeters/Product-Manager-Skills
/plugin install storymap@pm-skills
```

Then start with `/storymap:user-story-mapping-workshop`. The plugin's name is the namespace, so
every skill in it is `/storymap:<skill>`.

The chain:

1. **Frame:** `problem-statement`
2. **Empathize:** `proto-persona`, `jobs-to-be-done`
3. **Open up:** `opportunity-solution-tree`
4. **Position:** `competitive-matrix` (new), `positioning-statement`
5. **Map:** `user-story-mapping-workshop`, `user-story-mapping`
6. **Splitting:** `user-story-splitting`
7. **Envision:** `storyboard`
8. **Surface assumptions:** `assumption-mapping`, `epic-hypothesis`
9. **Stories:** `user-story`
10. **Roadmap:** `now-next-later-roadmap` (new), `roadmap-planning`

Plus `workshop-facilitation`, the rulebook every guided skill follows. That makes 16.

This is the library's first **activity plugin**. The six lifecycle bundles (`pm-determine`
through `pm-drive`) group skills by phase; an activity plugin groups them by one piece of work
you do from start to finish.

## Boulders, rocks, stones

A story map has three tiers, and the skills now teach them with one picture. Take a boulder,
hit it with a hammer, and it breaks into a few rocks. Hit each rock and you get stones.

| Tier | How many | In software, it becomes |
|---|---|---|
| **Activity** (boulder) | 3-6 across the map | A feature area with a goal |
| **Step** (rock) | 1-4 per activity | Effectively an epic |
| **Task** (stone) | 1-4 per step | Often a user story |

The small ranges are the lesson. A boulder with seven rocks is really two boulders; a rock with
seven stones is really two rocks. When a tier overflows, split the card above it.

**The hammer has a name:** Richard Lawrence and Peter Green's Humanizing Work splitting patterns
(workflow steps, business rule variations, data variations, acceptance criteria, external
dependencies, and Tiny Acts of Discovery when nobody knows enough to split yet). They work on
both tiers because an epic and a story are the same kind of thing at different sizes.

**The Now / Next / Later lanes hold user stories.** Each lane is named for an outcome someone
would notice, never "Release 1" or "MVP." The activities and steps stay in the backbone and never
move. Empty cells stay visible: they show what each outcome deliberately skips.

**Everyday maps work too.** A morning routine has boulders ("Get cleaned up"), rocks ("Take a
shower") and stones ("Wash hair"). They just never become epics, and the workshop stops at the
map.

## Two new skills

**[`competitive-matrix`](../../skills/competitive-matrix/SKILL.md)** (Component). Plot every
real alternative on two axes: **benefit** (x) and **true differentiation** (y). True means three
tests: the customer notices it, values it, and the alternative can't easily claim it. The
alternatives that actually beat you are rarely competitors. They're doing nothing, doing it by
hand, hiring someone, the spreadsheet someone wrote in 2015 with a macro, and now, rolling their
own AI. The skill makes you name them and place yourself last.

**[`now-next-later-roadmap`](../../skills/now-next-later-roadmap/SKILL.md)** (Component). An
outcome-based roadmap in two layers, after Janna Bastow and C. Todd Lombardo:

- **One ladder:** a business outcome (what's in it for the business), product outcomes (what's in
  it for the customer) that ladder up to it, and epics that ladder up to those
- **Strategic roadmap over a tactical release plan.** The outcomes govern what goes in the plan
- **Horizons are confidence, not calendar:** Now >80%, Next ~50%, Later <30%. Later holds only
  Tiny Acts of Discovery
- **Leave room:** outcome epics get 50-60% of capacity. The rest is for walk-ins, orphan epics,
  and keeping the lights on

**The map and the roadmap are one ladder read at two levels.** The engineering team works from
the map's user stories. The roadmap rolls them up: its release-plan epics are the map's steps,
laddering up to product outcomes and the business outcome.

## Visuals you can open and print

Three skills now produce their output as a page as well as markdown, by default:

- **Story map:** activities and steps across the top, Now / Next / Later lanes of user stories
- **Opportunity solution tree:** outcome, opportunities with evidence labels, solutions, and the
  chosen one with its experiment
- **Now / Next / Later roadmap:** the business outcome, three confidence columns, the release plan
  under a dotted line, and a capacity bar showing the room left

Each is one self-contained HTML file: no scripts, nothing from the web. They open offline and
print landscape. Every skill ships a blank template in `assets/` and a worked example that
follows one Fieldlight dispatch story from tree to map to roadmap.

## Also

- `user-story-mapping` (the solo skill) follows the same hierarchy and Now / Next / Later lanes
- `roadmap-planning` now defines Now / Next / Later by confidence, not quarters
- New config key `activity_plugins:`; `build-plugins.py` and `check-bundles.py` generate and
  validate activity plugins alongside the bundles

## Sources

- Jeff Patton, *User Story Mapping* (2014)
- Richard Lawrence & Peter Green, *The Humanizing Work Guide to Splitting User Stories*
- Janna Bastow (ProdPad), Now / Next / Later roadmaps
- C. Todd Lombardo et al., *Product Roadmaps Relaunched* (2017)
- Teresa Torres, *Continuous Discovery Habits* (opportunity solution trees)
- Alistair Cockburn, *Writing Effective Use Cases* (goal levels)
