---
name: competitive-matrix
argument-hint: "[product or opportunity] [persona]"
description: "Place your product and the persona's real alternatives on a benefit vs. differentiation 2x2. Use when you need an honest read of where you stand before writing a positioning statement."
intent: >-
  Place your product, and every alternative the persona could use instead, on a two-axis matrix:
  benefit (x) and differentiation (y). Alternatives include competitors, keeping what they have,
  doing it manually, hiring somebody, homegrown tools, and rolling their own with AI. The matrix
  shows honestly where you stand, which alternative you are really up against, and whether you
  have a position worth taking. It hands the result to a positioning statement.
type: component
theme: strategy-positioning
best_for:
  - "Seeing honestly where your product or opportunity stands against the persona's real alternatives"
  - "Finding the alternative to position against before writing a positioning statement"
  - "Deciding which opportunities have a position worth taking before you map or build them"
scenarios:
  - "We keep losing deals to 'no decision' and I want to see what we are really up against"
  - "Before we story-map this opportunity, I want to know if we would be truly different"
  - "Our positioning statement compares us to the market leader, but customers mostly use spreadsheets"
estimated_time: "20-40 min"
---

## Purpose

Place your product and the persona's real alternatives on one honest picture: **benefit** across
the bottom, **differentiation** up the side. The matrix tells you three things a positioning
statement needs and usually guesses at: whether you have a position worth taking, which
alternative the persona actually compares you with, and what you would have to change to move.

This is not a feature grid, and it is not a chart you draw to win. Its value comes from placing
yourself where the persona would place you, next to the alternatives the persona really uses,
including the ones that aren't companies.

## Input

**Works best with:** The product (or opportunity) and the persona it serves.
**Also useful:** The job the persona is trying to get done, the alternatives you already know they
use, and any evidence on why they chose them (interviews, lost deals, support tickets, usage data).

Anything supplied with the invocation itself (text after the skill name, a pasted context dump,
or an appended `ARGUMENTS:` line) counts as answers already given. Use it and skip whatever it
covers; don't re-ask.

**Arriving empty-handed? That works too.** The skill asks who the persona is and what job they're
doing, then helps you list alternatives across all six kinds before anything gets placed.

**Example invocations:**
- `Competitive matrix for our dispatch scheduling product, for office dispatchers at 10-40 truck HVAC contractors.`
- `We're about to story-map a remote diagnostics opportunity for plant maintenance managers. Is there a position worth taking?`

## Key Concepts

### The two axes

| Axis | Question it answers | Low | High |
|---|---|---|---|
| **x: Benefit** | How much does what this alternative delivers matter to the persona, for this job? | Barely helps with the job | Gets the job done the way they want it done |
| **y: Differentiation** | How different is it from the other alternatives, in a way the persona would notice and care about? | Interchangeable with the rest | Nothing else on the matrix does this |

Both axes are judged **from the persona's seat**, for **one job**. Change the persona or the job
and the matrix changes. That's the point: there is no universal position, only a position for
someone.

**True differentiation** has three tests. The persona would notice it without being told. They
would care about it for this job. And the other alternatives can't easily claim it. "Different"
that fails any of the three is decoration.

### The four quadrants

```
 Differentiation (y)
 High │  GIMMICK               │  POSITION WORTH TAKING
      │  Different, but it     │  Matters to the persona, and
      │  doesn't help with     │  nothing else does it this way
      │  the job               │
      ├────────────────────────┼────────────────────────────
      │  ALSO-RAN              │  TABLE STAKES
      │  Doesn't help much,    │  Matters, but everyone
      │  and nothing stands    │  delivers it. Required to
  Low │  out                   │  compete; won't win anything
      └────────────────────────┴────────────────────────────
        Low                Benefit (x)                High
```

- **Table stakes** is not failure. Most products have table-stakes strengths. It just isn't a
  position: you can't win by matching.
- **Gimmick** is the trap clever teams fall into. Being unique is easy; being unique at something
  the persona values is hard.
- **Top-right** is the position worth taking. Only it earns a positioning statement, a story map,
  or a roadmap slot.

### Six kinds of alternative

An alternative is **anything the persona could use to get the job done instead of you.** A good
matrix mixes kinds.

| Kind | Examples |
|---|---|
| **Competitors** | Direct (same category) or indirect (a different product for the same job) |
| **Keep what they have** | Stay with the current tool or vendor, upgrade it, or do nothing. Switching has a cost, so "no change" is always on the list |
| **Do it manually** | By hand, by phone, on paper, by email, with a clipboard |
| **Hire somebody** | An employee, a contractor, an agency, a consultant, an outsourcer |
| **Homegrown** | The spreadsheet Mikey wrote in 2015 with a macro, the shared inbox, the database nobody dares touch, "we just call Sarah" |
| **Roll their own with AI** | A reused prompt, a custom GPT or project, an internal agent, an app vibe-coded over a weekend |

**Why the non-competitors matter most:** they are often the hardest to beat. They're familiar,
they fit the exact process, someone is proud of them, and choosing them means nobody has to buy
anything new. A matrix of competitors only positions you against companies while the persona is
comparing you with Mikey's spreadsheet.

**Rolling their own with AI** is today's Mikey's spreadsheet: nearly free to start, so it's
increasingly the first thing a persona tries. Place it honestly. It often scores well on speed and
fit for the job. Its weak spots tend to show up later: who maintains it, whether it can be trusted
with the data, and whether it still works after its builder leaves.

### Be real

The canvas test this skill is built on: **is your product really top-right?** Teams almost always
place themselves there first. A placement is only as good as its reason, and the reason has to be
one the persona would recognize. "Because our architecture is modern" is a reason only your
engineers would recognize.

Every placement in this skill carries a one-line reason and an evidence label:
- **Fact:** observed or sourced (interviews, win/loss data, usage, a published spec)
- **Inference:** reasoned from facts (they churned when X, so X matters)
- **Assumption:** believed, not yet checked. Assumptions are fine; unlabeled ones are not

### What this is NOT
- **Not a feature comparison grid.** Rows of checkmarks measure what products *have*. This
  measures what the persona *gets*, and whether anything else gets it for them
- **Not an analyst quadrant.** No "completeness of vision." One persona, one job, two axes
- **Not a chart drawn to win.** If you end up alone in the top-right with every alternative
  bunched bottom-left, the matrix is telling you about your bias, not your market

### When to use this
- Before writing a positioning statement (it supplies the benefit and the "unlike")
- Before an opportunity earns a story map, a roadmap slot, or a build
- When you keep losing to "no decision" and want to see what you're really up against

### When NOT to use this
- When you don't yet know who the persona is or what job they're doing. Start with
  `proto-persona` or `jobs-to-be-done`
- As a substitute for talking to customers. The matrix organizes what you know and exposes what
  you're assuming; it doesn't create knowledge

## Application

Use `template.md` for the fill-in structure.

### Step 1: Name the persona and the job

One persona, one job, in a sentence each. If either is fuzzy, stop and sharpen it (see
`skills/proto-persona/SKILL.md`, `skills/jobs-to-be-done/SKILL.md`). A matrix for "SMBs" is a matrix
for no one.

### Step 2: Set the yardsticks

Before placing anything, write down what each axis means *for this persona and job*:
- **Benefit yardstick:** "High benefit means the persona gets ___." Write it as an outcome they
  want, not a feature you have. Pull it from the persona's gains or the outcome on your
  `opportunity-solution-tree` if you have one
- **Differentiation yardstick:** "High differentiation means nothing else on the matrix ___."

Writing the yardsticks first keeps you from quietly redefining "benefit" as whatever you're good at.

### Step 3: List four or five alternatives

Go through the six kinds. Ask: "If we didn't exist, what would this persona do on Monday?"

**Checks before you move on:**
- "Keep what they have" is on the list
- At least two alternatives are **not** competitors
- Each alternative is something this persona really uses or seriously considers, named the way
  they would name it ("the dispatch whiteboard," not "legacy manual processes")

### Step 4: Place the alternatives, then yourself

Place each alternative with a one-line reason and an evidence label. **Place your own product
last**, after you've been fair to everyone else. Then run the be-real check:
- Is our reason one the persona would recognize?
- Is it labeled Fact or Inference, or are we top-right on Assumptions?
- Would the persona put the homegrown tool or the AI workaround where we put it?

If you're top-right, name the evidence. If you can't, move the dot to where the evidence puts it.

### Step 5: Read the matrix

Write three short answers:
1. **Where do we stand?** Our quadrant, in one sentence, with its reason
2. **Who are we really up against?** The alternative the persona *most often compares us with*.
   That's not always the closest dot; it's the one they're using or weighing today
3. **What would move us?** If we're not top-right, what would have to be true (on which axis)
   to get there? If we are, what would erode it?

### Step 6: Hand off

- **To `positioning-statement`:** the benefit reason becomes the value proposition ("that ___");
  the most-compared alternative becomes the "Unlike ___"; your differentiation reason becomes the
  "provides ___"
- **In a story-mapping chain:** run one matrix per opportunity. Opportunities that land
  top-right earn the map; table stakes and gimmicks get a sentence saying why not

## Examples

Full worked examples:
- `examples/sample.md`: Fieldlight scheduling for HVAC dispatchers (SaaS). The homegrown
  spreadsheet and an AI routing prompt turn out to be the real rivals
- `examples/sample-industrial.md`: Northfield remote diagnostics for plant maintenance (industrial).
  "Keep running the old line" and the controls integrator outrank the named competitor

Mini excerpt (Fieldlight):

```
Persona: Office dispatcher, 10-40 truck HVAC contractor
Job: Fill every tech's day and give customers an arrival window they can trust

| Alternative                          | Kind         | Benefit | Diff. | Reason (label)                                         |
|--------------------------------------|--------------|---------|-------|--------------------------------------------------------|
| Owner's scheduling spreadsheet       | Homegrown    | Mid     | Low   | Fits their zones exactly; breaks on same-day changes (Fact: 9 of 12 interviews) |
| Office manager's ChatGPT routing prompt | Roll own AI | Mid  | Mid   | Fast first draft of routes; no live tech locations (Inference) |
| Fieldlight Next Scheduling           | Us           | High    | Mid   | Live re-routing on cancellations; Wrenchline does it too (Fact: win/loss) |
```

The be-real moment: the team placed itself top-right. Wrenchline also re-routes live, so the
differentiation dot came down to Mid.

## Common Pitfalls

### Pitfall 1: Competitors Only
**Symptom:** Every dot on the matrix is a company.
**Consequence:** You win a positioning battle against rivals the persona isn't weighing, and keep
losing to "no decision."
**Fix:** Require "keep what they have" and at least two non-competitors before placing anything.

### Pitfall 2: Top-Right by Default
**Symptom:** Your dot is top-right and its reason is labeled Assumption, or has no label.
**Consequence:** The positioning statement promises a difference customers don't recognize; sales
discovers it in the first call.
**Fix:** Place yourself last. Every top-right placement needs a Fact or Inference the persona would
recognize.

### Pitfall 3: Straw-Man Status Quo
**Symptom:** Mikey's spreadsheet sits bottom-left with the reason "outdated."
**Consequence:** You underestimate the alternative most likely to keep the deal from happening.
**Fix:** Ask why the persona still uses it. Whatever keeps it alive (free, exact fit, pride) is its
benefit. Place it there.

### Pitfall 4: Yardstick Drift
**Symptom:** "Benefit" quietly becomes "has the features we have."
**Consequence:** The matrix becomes a feature grid with extra steps, and you're top-right by
construction.
**Fix:** Write both yardsticks before placing anything, as outcomes for the persona.

### Pitfall 5: One Matrix for Everyone
**Symptom:** A single matrix covers buyers, users and admins across three segments.
**Consequence:** Every dot is an average; no one would recognize the picture.
**Fix:** One persona, one job. Draw a second matrix if a second persona matters.

### Pitfall 6: Mistaking a Gimmick for a Position
**Symptom:** High differentiation, and the reason is a capability no persona asked for.
**Consequence:** You build and market the thing nobody values, and neglect the table stakes you
still have to match.
**Fix:** Run the three tests of true differentiation: noticed, valued for this job, hard to claim.

## References

### Related Skills
- `skills/positioning-statement/SKILL.md`: takes the matrix's benefit, "unlike" and difference
  and writes the statement
- `skills/positioning-workshop/SKILL.md`: interactive positioning discovery
- `skills/proto-persona/SKILL.md`: defines the persona whose seat the matrix is judged from
- `skills/jobs-to-be-done/SKILL.md`: the job and gains behind the benefit yardstick
- `skills/opportunity-solution-tree/SKILL.md`: the opportunities to run through the matrix
- `skills/user-story-mapping-workshop/SKILL.md`: opportunities that land top-right earn a map
- `skills/battle-card-builder/SKILL.md`: when the matrix shows a named competitor is the real rival

### External Frameworks
- Geoffrey Moore, *Crossing the Chasm* (1991): value proposition and "unlike" the competitive
  alternative
- April Dunford, *Obviously Awesome* (2019): competitive alternatives include doing nothing and
  hiring someone, and positioning starts from them
- Clayton Christensen et al., *Competing Against Luck* (2016): you compete with whatever the
  customer would otherwise hire for the job, including nonconsumption

### Provenance
- Distilled from practitioner experience running competitive-matrix and positioning exercises
  with product teams.
