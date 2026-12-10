---
name: now-next-later-roadmap
argument-hint: "[business outcome] [product or team]"
description: "Build a strategic Now / Next / Later roadmap of product outcomes, with a tactical release plan of epics under it. Use when you need a roadmap that shows intent and learning, not features by date."
intent: >-
  Build an outcome-based Now / Next / Later roadmap in the tradition of Janna Bastow and C. Todd
  Lombardo: one business outcome on top, product outcomes in three horizons sorted by confidence
  (Now above 80%, Next around 50%, Later below 30%), no dates. That is the strategic layer.
  Underneath sits the tactical release plan, governed by it: epics, each a solution hypothesis
  bounded by a time box, under the product outcome it serves (epics to do for Now, epics to validate
  plus Tiny Acts of Discovery for Next, Tiny Acts of Discovery alone for Later). Items move left as
  evidence raises confidence. Story map slices feed it directly.
type: component
theme: strategy-positioning
best_for:
  - "Turning a story map's Now / Next / Later slices into a roadmap that keeps their outcomes"
  - "Replacing a dated feature roadmap with one that shows intent, confidence, and what you're learning"
  - "Showing stakeholders why Later is fuzzy on purpose, and what would move an item to Next"
scenarios:
  - "Our roadmap is a list of features with quarters on it and we keep missing the dates"
  - "We sliced a story map into Now / Next / Later and need to turn it into a roadmap"
  - "Leadership wants dates for things we haven't validated yet"
estimated_time: "30-60 min"
---

## Purpose

Build a roadmap that says what you're trying to achieve and how sure you are, instead of what
you'll ship and when. It has two layers:
- **Strategic: the roadmap.** One **business outcome** on top; under it, **product outcomes** (the
  goals) in three horizons sorted by **confidence**: Now, Next, and Later
- **Tactical: the release plan.** **Epics** under each product outcome, each one a solution
  hypothesis bounded by a time box, plus the Tiny Acts of Discovery that would earn an outcome a
  move to the left

**Everything ladders up.** Epics ladder up to product outcomes (what's in it for the customer),
and product outcomes ladder up to the business outcome (what's in it for the business). The
strategic layer governs the tactical one: what goes into the release plan is decided by the
product outcomes above it, and what goes on the roadmap is decided by the business outcome above
that.

**Leave room.** Outcome epics get **50-60% of the team's capacity**, not all of it. The rest is for
work that doesn't ladder up and still has to happen: walk-ins, orphan epics, and keep-the-lights-on
work. This skill shapes the outcome-based roadmap; what fills the rest is the team's call, made later
by the people doing the work.

It's built on Janna Bastow's Now / Next / Later roadmap and C. Todd Lombardo's outcome-based
roadmapping. The core idea from both: **a roadmap is a statement of intent, not a delivery
schedule.** Dates on uncertain work are guesses that turn into promises.

## Input

**Works best with:** The business outcome you're working toward, and the product or team the
roadmap is for.
**Also useful:** A story map sliced into Now / Next / Later, an opportunity solution tree, current
OKRs or goals, the assumptions you already know about, and who the roadmap is for (team,
leadership, customers).

Anything supplied with the invocation itself (text after the skill name, a pasted context dump,
or an appended `ARGUMENTS:` line) counts as answers already given. Use it and skip whatever it
covers; don't re-ask.

**Arriving empty-handed? That works too.** The skill asks for the business outcome first, then
works down: product outcomes, a confidence call for each, then the release plan.

**Example invocations:**
- `Now / Next / Later roadmap from our dispatch story map. Business outcome: cut first-year churn in mid-size HVAC shops.`
- `Our roadmap is features by quarter. Turn it into Now / Next / Later outcomes for the SmartLink team.`

## Key Concepts

### The ladder

```
BUSINESS OUTCOME      What's in it for the business      "Cut first-year churn from 18% to 12%"
      ▲ ladders up
PRODUCT OUTCOMES      What's in it for the customer      "Dispatchers recover from a sick call in ten minutes"
      ▲ ladders up
EPICS                 What we'll build to get there      "If we suggest a reshuffle techs can accept,
                                                          recovery drops under ten minutes" (4-week box)
```

Read it **up** to check: every epic should say which product outcome it moves, and every product
outcome should say how it moves the business outcome. Read it **down** to plan: the business
outcome decides which customer outcomes matter, and those decide which epics are worth a time box.

Each rung answers "why?" for the rung below it. A product outcome that helps customers but not the
business is a nice thing to do, not a roadmap item. A business outcome with no customer outcome
under it is a hope, not a plan: customers have to do something different for the business number
to move.

### Two layers: strategic roadmap, tactical release plan

```
                        BUSINESS OUTCOME
     ┌───────────────────────┼───────────────────────┐
     NOW                     NEXT                    LATER
     >80% confidence         ~50% confidence         <30% confidence
     ─────────────────────────────────────────────────────────── ROADMAP
     Product outcomes        Product outcomes        Product outcomes
     · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · ·
     Epics to DO             Epics to VALIDATE       Tiny Acts of
     (time-boxed             + Tiny Acts of          Discovery:
     solution                Discovery: to move      assumptions to
     hypotheses)             Next → Now              test to move
                                                     Later → Next
                                                     ─── RELEASE PLAN
```

- **Strategic: the roadmap** (above the dotted line). The business outcome and the product
  outcomes, the goals, in each horizon. This is what you share widely. No features, no epics, no
  dates
- **Tactical: the release plan** (below it). How the team works toward the target product outcomes:
  epics to build, epics to validate, discovery to run
- **Governance runs top-down.** The product outcomes decide what goes in the outcome part of the
  release plan. Every outcome epic sits under the outcome it serves. When an outcome moves (left,
  right, or off), its epics move with it
- **The release plan is a roll-up, not the detail.** The engineering team works from user stories,
  often laid out on a story map (`skills/user-story-mapping-workshop/SKILL.md`). The release plan
  shows the **epics** those stories roll up into: on a story map, the steps (rocks) whose stories
  sit in the lanes. Stories → epics → product outcomes → business outcome is one ladder; the roadmap
  shows its top three rungs, the map shows the bottom two

### Leave room: 50-60% for outcome epics

Plan outcome epics to **50-60% of capacity**. The other 40-50% is unplanned on purpose:

- **Walk-ins:** the urgent customer request, the escalation, the deal that needs one thing
- **Orphan epics:** worthwhile work that doesn't ladder up to this roadmap's outcomes. Allowed. The
  people doing the work decide on them later; the roadmap doesn't police them
- **Keep the lights on:** bugs, upgrades, security patches, tech debt, support

A plan at 100% outcome epics breaks the first week something walks in, and something always does.
Then the roadmap slips, and the slip gets blamed on the roadmap. The space is what lets the outcome
work keep its time boxes.

### Horizons are confidence, not calendar

| Horizon | Confidence | What it means | What sits underneath |
|---|---|---|---|
| **Now** | Above 80% | We know the problem and the solution well enough to commit | **Epics to do:** time-boxed solution hypotheses being built |
| **Next** | About 50% | The problem is real; the solution still has to prove itself | **Epics to validate** + **Tiny Acts of Discovery** to move them to Now |
| **Later** | Below 30% | A worthwhile problem; we don't know enough to shape a solution | **Tiny Acts of Discovery** only, to move it to Next. No epics yet |

Bastow's point: the further out, the fuzzier, and that's honest. Now is fine-grained, Next is
problem-shaped, Later is big-picture. **Later with no features in it is not a gap. It's the
roadmap telling the truth.**

### Business outcome, product outcome, epic

- **Business outcome (what's in it for the business):** what the business needs ("cut first-year
  churn among mid-size shops from 18% to 12%")
- **Product outcome (what's in it for the customer; strategic):** a change in what people do that
  drives it ("dispatchers recover
  from a sick call in ten minutes"). Measurable, about people, solution-neutral. These are the
  roadmap's goals
- **Epic (tactical, an output):** a solution hypothesis bounded by a time box: "If we [build this] for [these
  people], we expect [the product outcome] to move by [how much]." Two limits keep it honest:
  - **The time box: how long we have to complete the epic.** Not how long the feature runs before
    we measure. It caps the user stories that fit inside, so there's no epic that never ends. When
    time runs out, the epic is done; scope flexes, time doesn't. Use **1, 2, or 4 weeks**
  - **The hypothesis's scope:** only the stories it takes to test that one bet
  See `skills/epic-hypothesis/SKILL.md`

**Why 1, 2, or 4 weeks.** Fixed time, variable scope, influenced by Shape Up (Ryan Singer, Basecamp):
decide how much time the problem deserves before deciding what to build. Small boxes stack: a 4
and a 2, or three 2s, shape a **six-week bet**, and six-week bets fit inside a planning increment
(a SAFe PI, a quarter) without fighting the cadence the organization already runs.

The test: if a roadmap item could ship and nothing changes for anyone, it's an epic or a feature,
and it belongs in the release plan under an outcome, not on the roadmap.

### Tiny Acts of Discovery

Small, cheap tests of the assumption that's keeping an item out of the column to its left: a few
interviews, a fake door, a prototype with five users, a concierge run, a data pull. Each one names
the assumption, the test, and what result would move the item left (or kill it). They're how
confidence goes up on purpose, instead of by meeting.

### Items move left

A roadmap is a living thing. When a Tiny Act of Discovery raises confidence, the item moves left:
Later → Next, Next → Now. When evidence lowers it, the item moves right or comes off. **Moving
right is good news, not failure:** you learned before you built.

### What this is NOT
- **Not a release schedule with fuzzier labels.** "Now = this quarter, Next = next quarter" brings
  the dates back in through the side door
- **Not a feature list.** Features live in the release plan, under the outcome they serve
- **Not a promise.** It's a statement of intent and direction, as of today

### When to use this
- After slicing a story map into Now / Next / Later
- When a dated feature roadmap keeps breaking its promises
- When stakeholders need to see direction and confidence, not just a delivery list

### When NOT to use this
- For a contractual delivery commitment (regulatory dates, a customer contract). Use a dated
  release plan for that work and keep it off the outcome roadmap
- When there's no business outcome yet. Settle that first

## Application

Use `template.md` for the fill-in structure.

### Step 1: Name the business outcome
One outcome, measurable, with a direction and a rough target. If there are several, pick the one
this roadmap serves; a second outcome usually means a second roadmap.

### Step 2: List the product outcomes
Write each as a change in what people do: "[These people] can [do what], [how we'd know]." Pull them
from wherever they already exist:
- **Story map:** a lane's outcome often echoes a product outcome, and the steps above its stories
  are your epics for Step 4 (`skills/user-story-mapping-workshop/SKILL.md`)
- **Opportunity solution tree:** the outcomes and opportunities (`skills/opportunity-solution-tree/SKILL.md`)

**Ladder check:** each product outcome says how it moves the business outcome, in one line. If you
can't say how, it doesn't belong on this roadmap. And if the business outcome has no product
outcome under it, find the customer change that would move it before going further.

### Step 3: Make the confidence call
For each product outcome, ask: "How sure are we that we know the problem and a solution that works?"
Put it in Now (above 80%), Next (about 50%), or Later (below 30%). Say *why* in one line, and label
the reason Fact, Inference, or Assumption.

**Watch for:** a crowded Now. If most items are above 80%, either the team is unusually well
informed or confidence is being inflated to get things on the schedule. Ask for the evidence.

### Step 4: Fill in the release plan (tactical, governed by Step 3)
Work outcome by outcome, never from a list of epics looking for a home.
- **Now:** the epics being built, each under the outcome it serves. Each is a solution hypothesis
  with a time box (`skills/epic-hypothesis/SKILL.md`)
- **Next:** the epics you'd build if they hold up, plus the Tiny Acts of Discovery that would move
  them to Now
- **Later:** Tiny Acts of Discovery only. For each: the assumption, the test, and what result moves
  it to Next

**Ladder check:** every outcome epic names the product outcome it moves. If a proposed epic can't,
it may be serving an outcome missing from the roadmap (go back to Step 2), or it's an orphan. Orphans
are allowed; leave them for the team to place in the space outside the outcome plan.

**Time box check:** every epic is 1, 2, or 4 weeks, the time to complete it. If its stories don't
fit, cut stories or split the epic (`skills/user-story-splitting/SKILL.md`); don't stretch the box.

**Capacity check:** add up the outcome epics' time boxes against the team's capacity. Stop at 50-60%.
For the riskiest assumptions, see `skills/assumption-mapping/SKILL.md`.

### Step 5: Share the right layer
- **Wide audiences** (leadership, customers, sales): the roadmap layer only. Business outcome and
  product outcomes, no features, no dates
- **The team:** both layers, read top-down: outcomes first, then the epics they govern
- Add a line on how items move: "Items move left as we learn. Moving right means we learned before
  we built."

### Step 6: Draw it

**By default, also produce the roadmap as a page:** copy `assets/roadmap-visual.html`, fill it
(instructions are in the file's opening comment), and save it named after the roadmap. It shows
the ladder at a glance: the business outcome on top, Now / Next / Later columns with their
confidence, product outcomes with their "ladders up" line, the release plan under the dotted line,
and a capacity bar showing the room left for walk-ins, orphan epics, and keeping the lights on.
A worked example is `examples/roadmap-visual-dispatch.html`.

- **Rules:** everything inline (no scripts, no web fonts, no network), so it opens anywhere,
  offline, and prints landscape. The markdown stays the source; the page is a view of it
- **When it can't be written** (no files or artifacts in this environment): give the markdown, and
  say the visual can be made later by pasting it back

Skip the visual only if the person says no.

### Step 7: Revisit on a rhythm
Review when a Tiny Act of Discovery comes back, and on a regular cadence. Move items left or right
by evidence. Keep a short "what moved and why" log; it's the roadmap's most persuasive artifact.

## Examples

Full worked examples:
- `examples/sample.md`: Fieldlight's dispatch roadmap (SaaS), fed by the story map's Now / Next /
  Later slices
- `examples/sample-industrial.md`: Northfield's SmartLink roadmap (industrial), where a Tiny Act of
  Discovery moves an outcome right instead of left
- `examples/roadmap-visual-dispatch.html`: the Fieldlight roadmap as a page

Mini excerpt (Fieldlight):

```
BUSINESS OUTCOME: Cut first-year churn among 10-40 truck HVAC shops from 18% to 12%

NOW (>80%)   Dispatchers recover from a sick call in ten minutes
  Epic to do: If we suggest a reshuffle and text customers in one tap, recovery drops under
  ten minutes (4-week time box)
NEXT (~50%)  Customers trust the new window without calling the office
  Epic to validate: If customers can see their tech's location, "where's my tech" calls drop
  Tiny Acts of Discovery: fake-door "track your tech" link in 3 shops; does call volume drop?
LATER (<30%) The day plans itself around who's working
  Tiny Acts of Discovery: shadow 2 dispatchers; how much of planning is rules vs. judgment?
```

## Common Pitfalls

### Pitfall 1: Quarters in Disguise
**Symptom:** Now = Q1, Next = Q2, Later = Q3+
**Consequence:** Every item becomes a dated promise, and the roadmap breaks the first time
discovery changes anything.
**Fix:** Horizons are confidence. Remove the dates, and say how sure you are instead.

### Pitfall 2: Features as Headlines
**Symptom:** The roadmap layer reads "Slack integration, SSO, mobile app"
**Consequence:** Stakeholders hold you to the feature, not the result. You ship it and nothing
changes.
**Fix:** Headline the product outcome; put the epic underneath it in the release plan.

### Pitfall 3: Planning to 100%
**Symptom:** Outcome epics fill the team's whole capacity
**Consequence:** The first walk-in, outage, or must-have request bumps an outcome epic. Time boxes
slip, confidence calls stop meaning anything, and the roadmap gets blamed.
**Fix:** Plan outcome epics to 50-60%. Leave the rest for walk-ins, orphan epics, and keeping the
lights on, decided by the team as the work arrives.

### Pitfall 4: A Full Later
**Symptom:** Later is packed with specific features, sometimes with estimates
**Consequence:** False precision on the work you know least about. People plan around it.
**Fix:** Later holds problems and Tiny Acts of Discovery. If you can write the epic, it probably
belongs in Next, with evidence.

### Pitfall 5: Inflated Now
**Symptom:** Everything is "above 80%" because that's how it gets resourced
**Consequence:** The team builds on untested assumptions, with a confident label on top.
**Fix:** Ask what evidence backs each Now item. No evidence, no Now.

### Pitfall 6: Discovery With No Destination
**Symptom:** Tiny Acts of Discovery with no named assumption or result
**Consequence:** Busywork that never moves anything.
**Fix:** Every one names the assumption it tests and the result that moves the item.

### Pitfall 7: Outcomes That Don't Connect
**Symptom:** Product outcomes nobody can link to the business outcome
**Consequence:** A roadmap of good intentions that the business can't prioritize.
**Fix:** Draw the line from each product outcome to the business outcome. Cut what you can't link.

### Pitfall 8: The Epic That Never Ends
**Symptom:** An epic with no time box, or a time box read as "how long until we measure," so stories
keep getting added and it's always "almost done"
**Consequence:** The epic eats the capacity meant for other outcomes, and nobody can say when the bet
was placed or whether it paid off.
**Fix:** The time box is how long you have to complete the epic: 1, 2, or 4 weeks. Only the stories
that fit go in. When time's up, the epic ends and you decide what's next.

## References

### Related Skills
- `skills/user-story-mapping-workshop/SKILL.md`: the granular view under the release plan; the map's steps are the epics, its lanes the stories
- `skills/user-story-mapping/SKILL.md`: the same slicing, solo
- `skills/opportunity-solution-tree/SKILL.md`: outcomes and opportunities that feed the roadmap
- `skills/assumption-mapping/SKILL.md`: which assumptions to test first
- `skills/epic-hypothesis/SKILL.md`: each epic in the release plan, as a time-boxed solution hypothesis
- `skills/user-story-splitting/SKILL.md`: Tiny Acts of Discovery as a split pattern
- `skills/roadmap-planning/SKILL.md`: the full roadmap planning process, including prioritization and stakeholder alignment

### External Frameworks
- Janna Bastow, Now / Next / Later roadmap (ProdPad): horizons by certainty instead of dates;
  problems and outcomes, not features
- C. Todd Lombardo, Bruce McCarthy, Evan Ryan, Michael Connors, *Product Roadmaps Relaunched*
  (O'Reilly, 2017): a roadmap as a statement of intent and direction; outcomes over outputs;
  broad timeframes
- Teresa Torres, *Continuous Discovery Habits* (2021): outcomes, opportunities, and small tests

### Provenance
- Distilled from practitioner experience running outcome-based roadmapping and release planning
  with product teams.
