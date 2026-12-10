---
name: user-story-mapping-workshop
argument-hint: "[system, workflow, or opportunity]"
description: "Run a story mapping workshop from framing to a sliced map, offering neighbor skills along the way. Use when a team needs a shared map with Now / Next / Later outcome slices."
intent: >-
  Guide product managers and designers through the activity of story mapping, one question at a
  time: frame who it's for and why, tell the story as a backbone of activities, fill in the tasks,
  see what depends on what, and slice it into Now / Next / Later, each slice named for the outcome
  it achieves. The workshop is the spine of a chain: at each stop it offers the neighbor skill that
  does that job best (problem framing, personas, jobs, opportunities, positioning, storyboards,
  assumptions, stories, splitting) without requiring any of them. Avoids "context-free mulch,"
  where stories lose their connection to the person and the outcome.
type: interactive
theme: workshops-facilitation
best_for:
  - "Running a facilitated story mapping session with a real team"
  - "Building a backbone, tasks, and Now / Next / Later outcome slices together"
  - "Getting a shared view of how people work today, or how they could work, before deciding what to build"
scenarios:
  - "I'm facilitating a mapping session tomorrow and need the structure and questions"
  - "The team needs a shared map of the workflow before we decide what to do Now and Next"
  - "I want to map how our customers get the job done today before we design anything"
estimated_time: "60-120 min"
---


## Purpose
Guide a product manager or designer through the activity of story mapping: frame who it's for and why, tell the story as a backbone of activities, fill in the tasks, see what depends on what, and slice the map into **Now / Next / Later**, each slice named for the outcome it achieves. The result is a shared picture a team can talk through, not a backlog. It keeps every card connected to a person and an outcome, and avoids "context-free mulch," where stories lose their place in the larger narrative.

The workshop is the **spine of a chain**. At each stop it can offer a neighbor skill that does that stop's job best: framing the problem, understanding users, opening up opportunities, positioning, envisioning, surfacing assumptions, and, for software, writing and splitting stories. Every stop is optional. The workshop runs on its own, and the person can bring what they already have.

This is not a backlog generator. It helps you do the thinking; it doesn't do it for you.

## Input

**Works best with:** The system, workflow, or opportunity to map, and who it's for.
**Also useful:** What you already know (a problem statement, personas, jobs, an opportunity tree, a positioning statement, research notes), whether you're mapping how things work **today** or how they **could** work, and what the map must help decide.

Anything supplied with the invocation itself — text after the skill name, a pasted context dump, or an appended `ARGUMENTS:` line — counts as answers already given. Use it and skip whatever it covers; don't re-ask.

**Arriving empty-handed? That works too.** The workshop opens by asking what you're mapping and for whom (Q1), then proceeds per the facilitation protocol, offering neighbor skills only where they would help.

**Example invocations:**
- `Run a story mapping workshop for our vendor onboarding portal. We need to agree what we do Now and Next.`
- `Map how our dispatchers handle a morning when two techs call in sick. Today's process, no solution yet.`

## Key Concepts

### What is a User Story Map?

A story map (Jeff Patton) organizes the story of someone getting something done in **two dimensions**:

**Horizontal axis (left to right):** the **narrative flow**: activities and their steps in the order you'd tell the story, "...and then I..."

**Vertical axis (top to bottom):** the **body** of the map: tasks, alternatives, and what goes wrong, under each step. Slice lines drawn across it decide what's in each outcome.

**Structure:**
```
Activities      BOULDERS across the top, in story order
   ↓ break each into 1-4
Steps           ROCKS under each activity (the backbone's second row)
   ↓ break each into 1-4
Tasks           STONES under each step, plus alternatives and what goes wrong
━━━━━━━━━━━━━━━ slice line: above it is Now
━━━━━━━━━━━━━━━ slice line: above it (and below Now) is Next; below it is Later
```

### Boulders, Rocks, Stones: The Hierarchy

A map has three tiers. Take a boulder, hit it with a hammer, and it breaks into a few big rocks. Hit each rock again and you get small stones.

| Tier | Metaphor | How many | What it is | In software, it becomes |
|---|---|---|---|---|
| **Activity** | Boulder | 3-6 across the map | A big thing people do, with a goal ("Match techs to jobs") | A feature area with a goal |
| **Step** | Rock | **1-4 per activity** | One part of the activity, in story order ("Reshuffle the board") | Effectively an **epic** |
| **Task** | Stone | **1-4 per step** | A concrete thing a person does ("Accept a suggested reshuffle") | Often a **user story** |

**Why the ranges:** the numbers are deliberately small. A boulder that breaks into seven rocks is really two boulders. A rock with seven stones under it is really two rocks. When a tier overflows, split the card above it instead of making the column longer. The limits keep every card the right size for the conversation it has to support.

### The Hammer: Richard Lawrence's Splitting Patterns

For software maps, the hammer has a name. Breaking boulders into rocks (epics) and rocks into stones
(user stories) uses Richard Lawrence and Peter Green's **Humanizing Work** splitting patterns,
taught in `skills/user-story-splitting/SKILL.md`. Each pattern keeps every piece delivering value to
someone, so you never end up with a "front-end rock" and a "back-end rock."

| Pattern | Most useful when you're breaking |
|---|---|
| **Workflow steps** | Boulder → rocks: the activity's parts, in story order |
| **Business rule variations** | Boulder → rocks, or rock → stones: different rules, different pieces ("standard job" vs. "emergency job") |
| **Data variations** | Rock → stones: different kinds of input ("one sick tech" vs. "two out at once") |
| **Acceptance criteria complexity** | Rock → stones: several "When... Then" paths hiding in one card |
| **External dependencies** | Rock → stones: split where another system or party comes in |
| **Tiny Acts of Discovery** | Any tier, when nobody knows enough to split yet: run a small test first |
| Major effort, DevOps steps | Save these for planning the build (Step 6), not for the map |

Lawrence's patterns work on both tiers because an epic and a story are the same kind of thing at
different sizes. The 1-4 limits tell you *when* to swing the hammer; the patterns tell you *where*
to hit.

**Everyday maps don't need the patterns.** A morning routine breaks along the story itself (that's
the workflow pattern, without the name). The rest are for software.

**Activities and steps are the backbone.** Together they tell the story across the top of the map, and they never move when you slice. Tasks are the body; slicing decides which stones go above each line.

**Everyday maps use the same tiers.** A morning routine has boulders ("Get cleaned up"), rocks ("Take a shower") and stones ("Wash hair"). They just never become epics or stories.

### Key Principles

**Tasks are short verb phrases.** "Take a shower," not "shower module." If a card names a feature or a screen, ask what the person is doing.

**Goal level.** The boulder-rock-stone tiers echo Alistair Cockburn's goal levels (via Patton): **summary level** ("Get cleaned up") is a boulder; **sea level** ("Take a shower"), one sitting with one clear goal, is a rock; **below sea level** ("Wash hair," "Adjust the water temperature") are stones. Use the levels to group small cards or break up big ones. Sea level is about a card's size; it is not a slice line.

**The backbone is the narrative.** Activities and steps aren't prioritized against each other; they're the story. A step stays on the map even when no tasks sit under it in a slice: the empty column shows what that outcome leaves out.

**Now Map or Later Map.** A **Now Map** shows how people get the job done today, with its pains, joys, questions and workarounds. A **Later Map** imagines how they could do it with something that doesn't exist yet. Same concepts, different job. Start with a Now Map when you don't yet know the people or the problem well; it's often the most valuable map a team makes.

**Slices are named for outcomes.** Each slice line answers: "What's the least we do to get **this outcome** for **these people**?" Name the slice for the outcome ("Dispatchers recover from a sick call in ten minutes"), never "Release 1" or "MVP."

**Now / Next / Later lanes hold user stories.** Two slice lines make three lanes. **Now** is the outcome you're going after first, **Next** builds on it, **Later** holds what you're deliberately not doing yet. What sits in the lanes are the **tasks (stones)**, which in software are **user stories**. The activities and steps (epics) stay up in the backbone; they never go in a lane.

**The map is not the roadmap; the roadmap rolls the map up.** Two audiences, two levels of detail. The engineering team works from the map's granularity: user stories in the lanes. The outcome-based Now / Next / Later roadmap (`skills/now-next-later-roadmap/SKILL.md`) rolls that up: its release plan shows **epics**, and those epics are the map's steps (rocks), standing in for the stories under them. The epics ladder up to product outcomes, and those to the business outcome. Stories → epics → product outcomes → business outcome: one ladder, read at the level each audience needs.

**The walking skeleton is a build tactic, not a slice.** It's the thinnest end-to-end version a team *builds first* to prove the parts connect and expose technical risk early. Patton keeps it separate from release slicing: you choose the outcome slice first, then plan how to build it. This workshop does the same. It only applies when software is being built (see Step 6).

**Order that matters vs. order that doesn't.** When people argue about the order of two cards, the order usually doesn't matter (breakfast before or after the shower). People don't argue about order that matters (get dressed *after* the shower). The order that matters is the map's systems view: it tells you what depends on what.

### Why This Works
- **Shared understanding:** the map is a conversation people can see; the conversation is the point
- **Narrative structure:** organized by what people do, not by technical architecture
- **Systems view:** the whole activity on one wall shows dependencies and what a change ripples into
- **Outcome slicing:** each slice is a bet on a result for someone, so trade-offs become strategy, not a priority list
- **Gap identification:** telling the whole story exposes what's missing, which flat backlogs hide

### Anti-Patterns (What This Is NOT)
- **Not a Gantt chart:** slices show outcomes, not time estimates
- **Not technical architecture:** maps follow what people do, not system layers (UI → API → DB)
- **Not a backlog generator:** a map that ends in a pile of tickets has skipped the thinking
- **Not a priority stack:** Now / Next / Later are outcomes, not "must-have, should-have, nice-to-have" with new labels

### When to Use This
- Starting a new product, a major feature, or a new opportunity
- Understanding how people get a job done today, before designing anything
- Reframing a flat backlog as a story
- Aligning a team on what to do Now, Next, and Later, and why

### When NOT to Use This
- Single-feature work with no real flow (a map is overkill)
- Technical refactoring with no user activity to tell as a story
- When nobody can say who the map is for: start with `skills/proto-persona/SKILL.md` or `skills/problem-statement/SKILL.md`. A map built without knowing the user "will just point out what you don't know" (Patton)

---

### Facilitation Source of Truth

Use [`workshop-facilitation`](../workshop-facilitation/SKILL.md) as the default interaction protocol for this skill.

**Default entry mode:** Guided · set in `pm-skills.config.yaml` (library-wide default or a per-skill override); the user's own choice in the session always wins. On the first turn, offer all three modes, then open in the default without waiting for a pick: Guided asks the first question, Context dump invites the paste, Best guess asks for a one-sentence minimum and drafts with every assumption labeled.

It defines:
- session heads-up + entry mode (Guided, Context dump, Best guess)
- one-question turns with plain-language prompts
- progress labels (for example, Context Qx/8 and Scoring Qx/5)
- interruption handling and pause/resume behavior
- numbered recommendations at decision points
- quick-select numbered response options for regular questions (include `Other (specify)` when useful)

This file defines the domain-specific assessment content. If there is a conflict, follow this file's domain logic.

## Application

This interactive skill asks **up to 5 adaptive questions**, offering **3-4 enumerated options** at each step. Between questions, it may offer a **stop along the way**: a neighbor skill that does the next job better. Stops are offers, never detours the person has to take.

Use `template.md` for the facilitation agenda and outputs checklist.

Interaction pattern: Pair with `skills/workshop-facilitation/SKILL.md` when you want a one-step-at-a-time flow with numbered recommendations at decision points and quick-select options for regular questions. If the user asks for a single-shot output, skip the multi-turn facilitation.

---

### Stops Along the Way

The workshop walks one activity; the library has a skill for each part of it. Offer a stop **only when the session shows the need**, as one numbered option among the others. If the person declines, carry on with a labeled assumption: never block, never run a stop on your own.

| Stop | Offer it when | Neighbor skill | If declined, the workshop does this itself |
|---|---|---|---|
| **Frame** | Nobody can say what problem this solves, for whom, or why it matters | `skills/problem-statement/SKILL.md` | One sentence: "[Who] is trying to [do what] but [what gets in the way]," labeled Assumption |
| **Empathize** | Users are vague ("everyone," "customers"), or nobody knows *why* people do what they do | `skills/proto-persona/SKILL.md`, `skills/jobs-to-be-done/SKILL.md` | One line per user: who, the job, the situation, labeled Assumption |
| **Open up** | A Later Map is anchored on one solution nobody has compared to others | `skills/opportunity-solution-tree/SKILL.md` | Ask: "What are two other ways this person could get the outcome?" Note them on the map |
| **Position** | A Later Map is for an opportunity nobody has positioned yet | `skills/competitive-matrix/SKILL.md`, then `skills/positioning-statement/SKILL.md` | Ask: "What does this person use today instead, and why would they switch?" Record the answer above the map |
| **Envision** | The map is done but the team doesn't share a picture of one person living it | `skills/storyboard/SKILL.md` | Tell the Now slice as a short story: "[Persona] ... and then ... and then ..." |
| **Surface assumptions** | A slice rests on beliefs nobody has checked | `skills/assumption-mapping/SKILL.md`, `skills/epic-hypothesis/SKILL.md` | List the top three assumptions under the slice, labeled |
| **Splitting (the hammer)** | **Software Later Maps**, in Q3-Q4, when a boulder or rock won't break cleanly or overflows four pieces | `skills/user-story-splitting/SKILL.md` (Lawrence's Humanizing Work patterns, for epics and stories) | Name the pattern you'd use (workflow steps, rule variations, data variations) and split along it |
| **Stories** | **Software Later Maps only**, after slicing, when the team is ready to build Now | `skills/user-story/SKILL.md`, `skills/epic-hypothesis/SKILL.md` | Stop at the sliced map. The map is a complete result on its own |
| **Roadmap** | After the map, when stakeholders need the rolled-up view: outcomes, with epics in the release plan that stand for the map's stories | `skills/now-next-later-roadmap/SKILL.md` | Skip it. The map is complete for the engineering team on its own |

**Guardrail: everyday activities and Now Maps stop at the map.** If the map is of something people do in everyday life (a morning routine, a family trip) or of how a job is done today with no solution yet, never offer epics, stories, splitting, or a walking skeleton. The result is the sliced map and what it teaches. Turning a morning routine into tickets is the clearest sign the workshop has stopped thinking.

### The Systems View: What Depends on What

Throughout the session, keep two things visible:
- **Dependencies:** order that matters ("dispatch can't happen before the job is booked"). Mark them on the map; they constrain every slice
- **Ripples:** when a later answer changes an earlier one (a new user type appears, an opportunity is dropped, a slice's outcome changes), say so right away and show it: "This changes [earlier item]: before → after. Keep the change?" Never quietly rewrite an earlier decision

---

### Step 0: Gather Context (Before Questions)

**Agent suggests:**

Before we map, let's gather what you already have:

**What you're mapping:**
- The system, workflow, or opportunity
- Whether it's how people do this **today** (Now Map) or how they **could** do it (Later Map)
- Any problem statement, opportunity tree, positioning statement, PRD draft, or existing backlog

**Who it's for:**
- Personas, user segments, or the people in the room who do this work
- Research, interviews, journey maps
- Jobs-to-be-done

**You can paste this content directly, or describe it briefly.**

Read what arrives against the Stops table. Note which stops are already covered (don't offer them) and which are thin (offer them at the right moment, not all at once).

---

### Question 1: What Are We Mapping, and Is It Today or Tomorrow?

**Agent asks:**
"What are you mapping, and is it how people do it today or how they could do it?"

**Offer 4 enumerated options:**

1. **How it works today (Now Map)** — "Map the job as people do it now, with pains, joys and workarounds" (Best when you don't know the people or problem well yet)
2. **A new product or major feature (Later Map)** — "Map how people could do it with something that doesn't exist yet" (Common for new opportunities)
3. **A specific journey or job-to-be-done** — "One goal from start to finish (e.g., 'hire a contractor,' 'recover from a sick call')" (Good for focused, outcome-driven mapping)
4. **Rework of something that exists** — "Map today's version, then slice the redesign" (Common for modernization)

**Or describe your own scope.**

**Adaptation:** If there's no clear "for whom and why" in Step 0 or this answer, offer the **Frame** stop as an extra numbered option. For a Later Map anchored on one solution, offer **Open up**; for an unpositioned opportunity, offer **Position**.

**User response:** [Selection or custom]

---

### Question 2: Who Does This?

**Agent asks:**
"Who are the people in this story? (List the user types, including systems or agents that do part of the work.)"

**Offer 4 enumerated options:**

1. **One primary person** — "One user type carries the whole story (e.g., 'office dispatcher')" (Simplest; good for a first map)
2. **Several people, one shared flow** — "Different user types, same activities (e.g., buyer and seller both browse listings)" (Common for marketplaces)
3. **Several people, handing off** — "The story passes between people (e.g., customer books → dispatcher assigns → tech completes)" (Map the hand-offs; they're where things break)
4. **Roles inside one organization** — "Different job functions doing parts of the work" (Common for internal tools)

**Or describe your users.**

**Adaptation:** Use personas and jobs from Step 0. If users are vague, offer the **Empathize** stop as a numbered option.

**User response:** [Selection or custom]

---

### Question 3: Tell the Story as a Backbone (Boulders, Then Rocks)

**Agent says:**
"Let's tell the story from beginning to end. Where does it start, where does it end, and what are the big things that happen in between?"

**Agent drafts 3-6 activities (boulders)** from Q1 and Q2, left to right, as short verb phrases at summary level. For a Now Map, use the person's own words for what they do today.

**Then the agent breaks each activity into 1-4 steps (rocks)**, in story order, so the backbone has two rows. For a software Later Map, break along Lawrence's patterns: usually **workflow steps**, sometimes **business rule variations**. Name the pattern used, so the person learns the move.

**Example (dispatcher's morning):**

```
Start the day        Check who's working     Match techs to jobs                         Tell customers                     Close out the day
├ Open the board     ├ Take call-ins         ├ Find stranded jobs                        ├ Send new windows                 ├ Review the day
└ Review today's jobs└ Confirm the crew      ├ Reshuffle the board                       └ Answer "where's my tech"         └ Report to the owner
                                             └ Confirm with techs
```

**Agent asks:**
"Does this tell the story the way you'd tell it? Where does it really start and end? Is any activity hiding more than four steps (then it's two activities)? Anything in an order that matters?"

**Systems view:** Mark any order that matters (a dependency). If people disagree about order, ask whether it matters; usually it doesn't.

**User response:** [Approve, modify, or add activities and steps]

---

### Question 4: Fill in the Body (Stones)

**Agent says:**
"Now let's break each step into the tasks people do: one to four per step. Then the alternatives and what goes wrong."

**Agent drafts 1-4 tasks (stones) per step** as short verb phrases (for a software Later Map, as short user story titles: "Dispatcher logs a sick call"), then prompts for what Patton calls **playing What-About**: other people, other ways, and what goes wrong.

**Example (under the step "Reshuffle the board"):**

```
Match techs to jobs (Activity, boulder)
└─ Reshuffle the board (Step, rock)
   ├─ See who's closest to each stranded job   (Task, stone)
   ├─ Accept a suggested reshuffle
   ├─ Move a job by hand
   └─ What goes wrong: two techs out at once; the emergency call lands mid-reshuffle
```

**Agent repeats for every step**, showing the full map. For a software Later Map, break each rock along Lawrence's patterns (**data variations**, **business rule variations**, **acceptance criteria complexity**, **external dependencies**) and name the pattern. If a step needs more than four tasks, it's probably two steps: say so and offer the **Splitting** stop to split it with the patterns. When nobody knows enough to split, suggest a **Tiny Act of Discovery** first. For a Now Map, also capture **pains, joys, questions, and ideas** next to the tasks.

**Agent asks:**
"Does this capture what really happens? What did we miss? What goes wrong that we haven't written down?"

**User response:** [Approve, modify, or add tasks]

---

### Question 5: Slice It: Now / Next / Later

**Agent says:**
"Let's draw two lines across the map. For each slice, we name the outcome first, then move below the line every task that outcome doesn't need."

**Agent asks:**
"What's the first outcome you're going after, and for whom?"

**Offer 3 enumerated options:**

1. **Now / Next / Later (recommended)** — "Three slices, each named for an outcome: Now is first, Next builds on it, Later is what we're deliberately not doing yet" (The default for software maps: each lane is a set of user stories)
2. **Alternative outcomes on one backbone** — "Different slices for different situations (Patton's 'out the door in a few minutes' vs. 'the most luxurious morning'), not a sequence" (Best for Now Maps and everyday activities)
3. **One outcome slice** — "Just the Now slice, sharply defined" (When the team only needs to agree on the first move)

**Or describe your own slicing.**

**For each slice, the agent:**
1. Writes the **outcome** at the left: "[These people] can [do / get what], [how we'd know]"
2. Moves below the line every task (user story) that outcome doesn't need. **Activities and steps (epics) never move**, even if a lane leaves a step empty. Only stories go in the lanes
3. **Adds** tasks that only this outcome needs (Patton's late-morning "splash water on face"); slicing is choosing and changing, not just cutting
4. Notes the assumptions the slice rests on. If they're big, offer the **Surface assumptions** stop

**Example (Later Map, dispatch):**

```
NOW: Dispatchers recover from a sick call in ten minutes, without calling every customer by hand
  Dispatcher logs a sick call | Dispatcher sees stranded jobs | Dispatcher accepts a suggested reshuffle | Tech accepts the new job | Dispatcher texts new windows in one tap
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
NEXT: Customers trust the new window without calling the office
  Customer opens a live tracking link | Customer rebooks by replying to a text
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
LATER: The day plans itself around who's working
  Dispatcher gets a draft day from availability | System predicts stranded jobs
```

**Agent asks:**
"Does each slice's outcome read as something worth getting? Is anything above a line that this outcome doesn't need?"

**User response:** [Approve or modify]

---

### Step 6 (Optional, Software Later Maps Only): From Slices to Building

Offer this only when the map is a Later Map for software and the team is ready to build the Now slice. Skip it for Now Maps and everyday activities (see the guardrail).

**Offer 3 enumerated options:**

1. **Find the walking skeleton** — "The thinnest end-to-end version of the Now slice the team builds first, to prove the parts connect and expose technical risk" (Use when the build has real unknowns)
2. **Write the Now lane's stories in full** — "Each story card in the Now lane gets its 'As a... I want... so that...' and acceptance criteria; split any story that's still too big" (Offers the **Stories** and **Splitting** stops)
3. **Stop here** — "The sliced map is the result; building comes later" (Often the right answer)

---

### Output: User Story Map

After completing the flow, the agent outputs:

```markdown
# User Story Map: [Scope from Q1]

**Kind of map:** [Now Map / Later Map]
**For:** [People from Q2]
**Why it matters:** [Frame, one sentence, labeled if assumed]
**Date:** [Today's date]

---

## Backbone (Activities and Steps)

| [Activity 1] | | [Activity 2] | | | [Activity 3] |
|---|---|---|---|---|---|
| [Step 1.1] | [Step 1.2] | [Step 2.1] | [Step 2.2] | [Step 2.3] | [Step 3.1] |

(1-4 steps per activity)

**Order that matters:** [Dependencies, e.g., "Book job → Assign tech"]

---

## Story Map Grid

The story runs left to right; slices cut across. One column per step, grouped by activity. Leave empty cells visible.

| | [Activity 1] › [Step 1.1] | [Activity 1] › [Step 1.2] | [Activity 2] › [Step 2.1] | [Activity 2] › [Step 2.2] |
|---|---|---|---|---|
| **NOW:** [outcome] | [Task] · [Task] | — (empty, by choice) | [Task] | [Task] |
| **NEXT:** [outcome] | [Task] | [Task] | — | [Task] |
| **LATER:** [outcome] | — | [Task] | [Task] | — |

---

## Full Story Map

### [Activity 1: Name] (boulder)
#### [Step 1.1] (rock)
- [Task] (stone; 1-4 per step)
- [Task]
- What goes wrong: [...]
- (Now Map) Pains / joys / questions: [...]
#### [Step 1.2]
- [Task]

### [Activity 2: Name]
#### [Step 2.1]
- [Task]

[...repeat for all activities and steps...]

---

## Slices

### NOW: [Outcome: these people can do or get what, how we'd know]
- [Task] — [Activity]
- [Activity with no tasks in this slice]: (empty, by choice)
**Rests on:** [Top assumptions, labeled]

### NEXT: [Outcome]
- [Task] — [Activity]
**Rests on:** [...]

### LATER: [Outcome]
- [Task] — [Activity]

---

## What Changed During the Session
- [Ripple: earlier item, before → after, and why]

## Next Steps (only those that fit this map)
- **Test what the Now slice rests on:** `skills/assumption-mapping/SKILL.md`
- **Tell it as a story:** `skills/storyboard/SKILL.md`
- **(Software Later Maps) Build the Now lane:** write its user stories in full (`skills/user-story/SKILL.md`) and split any that are still too big (`skills/user-story-splitting/SKILL.md`). Find the walking skeleton when the build has real unknowns
- **Roll it up for stakeholders:** the outcome-based roadmap (`skills/now-next-later-roadmap/SKILL.md`) shows the map's steps as epics in its release plan, each standing for the stories under it, laddering up to product outcomes
- **Keep the map visible:** walk it left to right with the people who weren't in the room
```

For a Now Map or an everyday activity, the Next Steps are about learning: what the map shows, which pains matter most, and what to ask the people who do this work.

### The Visual: Your Map as a Page

The map is the workshop's most important artifact, and a map people can see beats one they have to
read. **Always produce the Story Map Grid** above. Then, **by default, also produce the visual**: a
single HTML page that looks like a wall of sticky notes.

- **How:** copy `assets/story-map-visual.html`, fill it from the grid (instructions are in the
  file's opening comment), and save it named after the map. A worked example is
  `examples/story-map-visual-dispatch.html`
- **Where:** as a file, or as an artifact where the environment offers one. Say where it is
- **When it can't be written** (the environment can't create files or artifacts): give the grid,
  and say the visual can be made later by pasting the grid back with "make the story map visual"
- **What it shows:** activities across the top in story order, tasks under them, each slice as a
  colored band with its outcome and what it rests on, empty cells left visible, tasks added for one
  outcome marked, and for a Now Map, pains, joys, questions and ideas as tags
- **Rules:** everything inline (no scripts, no web fonts, no network), so it opens anywhere,
  offline, and prints landscape. The grid stays the source; the page is a view of it. If the map
  changes, update the grid first, then regenerate the page

Skip the visual only if the person says no.

---

## Examples

### Example 1: Good Map, Now / Next / Later (Field Service Dispatch, SaaS)

**Q1:** "A new product: help dispatchers handle the morning blow-up." (Later Map)

**Q2:** "Several people, handing off: customer → dispatcher → tech."

**Q3, backbone (boulders, then rocks):**
```
Start the day: Open the board · Review today's jobs
Check who's working: Take call-ins · Confirm the crew
Match techs to jobs: Find stranded jobs · Reshuffle the board · Confirm with techs
Tell customers: Send new windows · Answer "where's my tech"
Close out the day: Review the day · Report to the owner
```
**Order that matters:** can't match techs to jobs before knowing who's working.

**Q4, stones:** 1-4 tasks under each step, plus What-About: two techs out at once; emergency calls mid-reshuffle. "Reshuffle the board" first had six tasks; the agent offered to split it, and "Confirm with techs" became its own step.

**Q5, slices:**
- **NOW: Dispatchers recover from a sick call in ten minutes** (log the sick call, see stranded jobs, accept a suggested reshuffle, tech accepts on the phone, one-tap customer texts). Both "Close out the day" steps stay empty in this slice, by choice
- **NEXT: Customers trust the new window without calling the office**
- **LATER: The day plans itself around who's working**

**Ripple caught:** in Q5 the team realized techs, not only dispatchers, need to accept a reshuffle. The agent flagged it: "This changes Q2: before 'dispatcher and customer,' after 'dispatcher, tech, customer.' Keep?" The team kept it, and "Tech accepts the new job on the phone" joined the Now slice under "Confirm with techs."

**Why this works:**
- Every slice is named for an outcome someone would notice, so the trade-offs are strategy, not a priority list
- Three tiers keep every card the right size: boulders tell the story, rocks hold it together, stones are what people actually do
- Empty steps in Now show what the first outcome deliberately skips
- The ripple was said out loud instead of quietly changing the map
- The walking skeleton came up only afterwards, in Step 6, as a question about how to build Now

---

### Example 2: Good Map, Alternative Outcomes (A Morning Routine, Everyday Life)

**Q1:** "How I get ready for the day." (Now Map, Patton's chapter 5 exercise)

**Q3, backbone:** `Wake up → Get cleaned up → Get dressed → Eat → Leave`

**Q5:** Option 2, alternative outcomes on one backbone:
- **Get out the door in a few minutes (overslept):** turn off alarm; splash water on face; yesterday's clothes; *Eat stays empty*; grab keys
- **The most luxurious morning ever:** long shower, a real breakfast, the paper

**What the session produced:** a sliced map and its lesson: the narrative stays the same while the tasks change with the goal. **No epics, no stories, no walking skeleton.** Nothing is being built.

---

### Example 3: Bad Map, Technical Layers and a Priority Stack

**Backbone (WRONG):**
```
UI Layer → API Layer → Database Layer → Deployment
```
**Slices (WRONG):** "Release 1: Walking Skeleton (MVP) = top-priority tasks; Release 2 = should-haves; Release 3 = nice-to-haves"

**Why this fails:**
- Nobody does "API Layer." The backbone has no person in it
- The slices are priority tiers with new labels; none says what outcome it buys for whom
- A build tactic (the walking skeleton) is standing in for a product decision

**Fix:** Tell the story as what people do ("Sign up → Set up → Invite the team → Run the first project"), name each slice for its outcome, and save the walking skeleton for planning the build.

---

## Common Pitfalls

### Pitfall 1: Flat Backlog in Disguise
**Symptom:** The map is a vertical list with no narrative across the top

**Consequence:** Loses the shared story; still "context-free mulch"

**Fix:** Activities across the top in story order; tasks under them

---

### Pitfall 2: Two Tiers Instead of Three
**Symptom:** Activities with a long list of tasks under each, and no steps in between

**Consequence:** Boulders sit on piles of pebbles. Nobody can see the story's shape, and in software there's nothing epic-sized to plan or slice around

**Fix:** Hit each boulder: 1-4 steps per activity, then 1-4 tasks per step

---

### Pitfall 3: Technical Architecture as Backbone
**Symptom:** Backbone = "Frontend → Backend → Database"

**Consequence:** No person in the story; nothing to slice by outcome

**Fix:** The backbone is what people do, in the order they'd tell it

---

### Pitfall 4: Priority Tiers Wearing Slice Labels
**Symptom:** Now / Next / Later (or Release 1 / 2 / 3) are filled by "must / should / nice-to-have," and no slice names an outcome

**Consequence:** The map can't answer "why this first?"; the roadmap becomes a feature list

**Fix:** Name each slice's outcome first, then decide what's above the line

---

### Pitfall 5: The Walking Skeleton as the MVP
**Symptom:** The first slice is labeled "Walking Skeleton (MVP)"

**Consequence:** A build tactic replaces a product decision; for an everyday Now Map, the label makes no sense at all

**Fix:** Slice by outcome first. Find the walking skeleton afterwards, only when software is being built (Step 6)

---

### Pitfall 6: Turning Every Map into Tickets
**Symptom:** A Now Map of how people work today, or a morning routine, ends in epics and user stories

**Consequence:** The map's lesson (how people really do this, what hurts) is lost in delivery paperwork

**Fix:** Respect the guardrail. Now Maps and everyday activities end at the sliced map and what it teaches

---

### Pitfall 7: Too Much Detail Too Soon
**Symptom:** Mapping every edge case and acceptance criterion upfront

**Consequence:** Map shock; the big picture is lost

**Fix:** A mile wide and an inch deep first (Patton); add detail where a slice needs it

---

### Pitfall 8: Quiet Rewrites
**Symptom:** A later answer changes an earlier decision and the map just changes

**Consequence:** The team loses track of why things are where they are

**Fix:** Say every ripple out loud, before → after, and ask

---

## References

### Related Skills
- `skills/user-story-mapping/SKILL.md` — Component skill: the map template for working solo
- `skills/problem-statement/SKILL.md` — The Frame stop
- `skills/proto-persona/SKILL.md`, `skills/jobs-to-be-done/SKILL.md` — The Empathize stop
- `skills/opportunity-solution-tree/SKILL.md` — The Open up stop
- `skills/competitive-matrix/SKILL.md`, `skills/positioning-statement/SKILL.md` — The Position stop
- `skills/storyboard/SKILL.md` — The Envision stop
- `skills/assumption-mapping/SKILL.md`, `skills/epic-hypothesis/SKILL.md` — The Surface assumptions stop
- `skills/user-story/SKILL.md`, `skills/user-story-splitting/SKILL.md` — The Stories and Splitting stops (software only; splitting uses Lawrence's patterns)
- `skills/now-next-later-roadmap/SKILL.md` — The roll-up: epics (the map's steps) in the release plan, laddering up to outcomes
- `skills/roadmap-planning/SKILL.md` — The full roadmap planning process

### External Frameworks
- Jeff Patton, *User Story Mapping* (O'Reilly, 2014) — Origin of story mapping; chapter 5's morning routine teaches slicing by outcome, and "Six Simple Steps" separates release slicing from development strategy
- Jeff Patton, "The New User Story Backlog is a Map" (blog) — The backbone concept
- Alistair Cockburn, *Writing Effective Use Cases* (2000) — Goal levels (summary, sea level, subtask)
- Richard Lawrence & Peter Green, *The Humanizing Work Guide to Splitting User Stories* — The splitting patterns used to break boulders into rocks (epics) and rocks into stones (stories)
- C. Todd Lombardo et al., *Product Roadmaps Relaunched* (2017) — Now / Next / Later

### Provenance
- Derived from `skills/user-story/SKILL.md`, `skills/user-story-splitting/SKILL.md`, and `skills/user-story-mapping/SKILL.md`, and reworked as the spine of a story-mapping chain.

---

**Skill type:** Interactive
**Suggested filename:** `user-story-mapping-workshop.md`
**Suggested placement:** `/skills/interactive/`
**Dependencies:** None required. Offers `skills/user-story-mapping/SKILL.md` and the neighbor skills in Stops Along the Way.
