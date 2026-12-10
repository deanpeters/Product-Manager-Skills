---
name: user-story-mapping
argument-hint: "[product or workflow]"
description: "Create a user story map: activities, steps, tasks, and Now / Next / Later outcome slices. Use when you need a shared picture of how people get a job done before deciding what to do first."
intent: >-
  Visualize the user journey by creating a hierarchical map that breaks down high-level activities into steps and tasks, organized left-to-right as a narrative flow. Use this to build shared understanding across product, design, and engineering, prioritize features based on user workflows, and identify gaps or opportunities in the user experience.
type: component
theme: pm-artifacts
best_for:
  - "Laying out activities, steps, and tasks across a user's workflow"
  - "Slicing a map into Now / Next / Later, each slice named for the outcome it achieves"
  - "Finding the gaps in a journey before they become production surprises"
scenarios:
  - "We have a flat backlog and no sense of the user's actual workflow"
  - "I need to decide what we do Now, Next, and Later, and why"
  - "I want to map how our customers do this today before we design anything"
estimated_time: "30-60 min"
---


## Purpose
Visualize the user journey by creating a hierarchical map that breaks down high-level activities into steps and tasks, organized left-to-right as a narrative flow. Use this to build shared understanding across product, design, and engineering, prioritize features based on user workflows, and identify gaps or opportunities in the user experience.

This is not a backlog—it's a strategic artifact that shows *how* users accomplish their goals, which then informs *what* to build.

## Input

**Works best with:** The product or user workflow being mapped.
**Also useful:** The primary user, the end-to-end narrative as you understand it, existing backlog items to place, and release goals.

Anything supplied with the invocation itself — text after the skill name, a pasted context dump, or an appended `ARGUMENTS:` line — counts as answers already given. Use it and skip whatever it covers; don't re-ask.

**Arriving empty-handed? That works too.** The skill asks whose journey you're mapping and what they're trying to get done, then builds backbone → tasks → slices.

**Example invocation:** `Story map for our expense-reporting flow, from receipt capture to reimbursement, with a Now slice for the pilot.`

## Key Concepts

### The Jeff Patton Story Mapping Framework
Invented by Jeff Patton, story mapping organizes work into a 2D structure:

**Horizontal axis (left-to-right):** User journey over time
- **Activities (boulders):** High-level activities the user performs, each with a goal
- **Steps (rocks):** 1-4 per activity; the parts of the activity, in story order. In software, effectively epics
- **Tasks (stones):** 1-4 per step; what a person actually does. In software, often user stories

Take a boulder, hit it with a hammer, and it breaks into a few rocks; hit each rock and you get stones. The small ranges are the point: a boulder with seven rocks is two boulders, and a rock with seven stones is two rocks.

**Vertical axis (top-to-bottom):** The body of the map: details, alternatives, and what goes wrong
- **Slice lines** drawn across the map decide what's in each outcome: Now, Next, Later

### Story Map Structure

```
Segment → Persona → Narrative (User's goal)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[Activity 1] → [Activity 2] → [Activity 3] → [Activity 4] → [Activity 5]
     ↓              ↓              ↓              ↓              ↓
  [Step 1.1]     [Step 2.1]     [Step 3.1]     [Step 4.1]     [Step 5.1]
  [Step 1.2]     [Step 2.2]     [Step 3.2]     [Step 4.2]     [Step 5.2]
  [Step 1.3]     [Step 2.3]     [Step 3.3]     [Step 4.3]     [Step 5.3]
     ↓              ↓              ↓              ↓              ↓
  [Task 1.1.1]   [Task 2.1.1]   [Task 3.1.1]   [Task 4.1.1]   [Task 5.1.1]
  [Task 1.1.2]   [Task 2.1.2]   [Task 3.1.2]   [Task 4.1.2]   [Task 5.1.2]
  [Task 1.1.3]   [Task 2.1.3]   [Task 3.1.3]   [Task 4.1.3]   [Task 5.1.3]
  ...            ...            ...            ...            ...
```

### Now Map or Later Map
- **Now Map:** how people get the job done today, with pains, joys, questions and workarounds. Start here when you don't know the people or problem well yet
- **Later Map:** how they could do it with something that doesn't exist yet. Same concepts, different job

### Slices Are Named for Outcomes
Each slice line answers: "What's the least we do to get **this outcome** for **these people**?"
- **Now / Next / Later:** two lines, three lanes. Now is the first outcome, Next builds on it, Later is what you're deliberately not doing yet. **The lanes hold user stories (tasks)**; activities and steps (epics) stay in the backbone. The map is the engineering team's granularity; the outcome-based roadmap (`skills/now-next-later-roadmap/SKILL.md`) rolls it up, showing the steps as epics in its release plan, laddering up to product outcomes
- **Alternative outcomes:** for a Now Map or an everyday activity, slices can be different goals on the same backbone (Patton's "out the door in a few minutes" vs. "the most luxurious morning"), not a sequence
- **Activities and steps never move:** they stay on the map even when a lane has no stories under them. The empty column shows what that outcome leaves out
- **Slicing changes tasks, not just cuts them:** an outcome can add tasks only it needs

### The Walking Skeleton Is a Build Tactic, Not a Slice
The walking skeleton is the thinnest end-to-end version a team *builds first* to prove the parts connect and expose technical risk. Jeff Patton keeps it separate from release slicing: choose the outcome slice first, then plan how to build it. It applies only when software is being built. Labeling the first slice "Walking Skeleton (MVP)" swaps a product decision for a build tactic.

### Guardrail: Everyday Maps Stop at the Map
A map of an everyday activity (a morning routine) or a Now Map with no solution yet ends at the sliced map and what it teaches. No epics, no stories, no walking skeleton.

### Why This Works
- **User-centric:** Organizes work around user goals, not engineering modules
- **Shared understanding:** Product, design, engineering all see the same journey
- **Outcome clarity:** each slice says what result it buys for whom, so "why this first?" has an answer
- **Gap identification:** Missing steps or tasks become obvious
- **Systems view:** the whole activity in one picture shows what depends on what

### Anti-Patterns (What This Is NOT)
- **Not a Gantt chart:** This isn't project management—it's user journey visualization
- **Not a feature list:** Activities aren't features—they're user behaviors
- **Not static:** Story maps evolve as you learn more about users

### When to Use This
- Kicking off a new product or major feature
- Aligning stakeholders on user workflow
- Prioritizing backlog based on user needs
- Deciding what to do Now, Next, and Later, and why
- Onboarding new team members to the product vision

### When NOT to Use This
- For trivial features (don't map what you already understand)
- When user workflows are constantly changing (map stabilizes workflows)
- As a replacement for user stories (the map informs stories, doesn't replace them)

---

## Application

### Step 1: Define the Context

Use `template.md` for the full fill-in structure.

#### Segment
Who are you building for?

```markdown
### Segment:
- [Specify the target segment, e.g., "Small business owners using DIY accounting software"]
```

**Quality checks:**
- **Specific:** Not "users" but "enterprise IT admins" or "freelance designers"

---

#### Persona
Provide details about the persona within this segment (reference `skills/proto-persona/SKILL.md`).

```markdown
### Persona:
- [Describe the persona: demographics, behaviors, pains, goals]
```

**Example:**
- "Sarah, 35-year-old freelance graphic designer, manages 5-10 client projects at once, struggles with invoicing and payment tracking, wants to spend less time on admin and more time designing"

---

### Step 2: Define the Narrative
What is the user trying to accomplish? Frame this as a Jobs-to-be-Done statement (reference `skills/jobs-to-be-done/SKILL.md`).

```markdown
### Narrative:
- [Concise narrative of the persona's objective, e.g., "Complete a client project from kickoff to final payment"]
```

**Quality checks:**
- **Outcome-focused:** Not "use the product" but "deliver a client project on time and get paid"
- **One sentence:** If it takes more than one sentence, the scope may be too broad

---

### Step 3: Identify Activities (Backbone)
List 3-6 high-level activities (boulders) the persona engages in to fulfill the narrative. With their steps, these form the backbone of your map.

```markdown
### Activities:
1. [Activity 1, e.g., "Negotiate project scope and pricing"]
2. [Activity 2, e.g., "Execute design work"]
3. [Activity 3, e.g., "Deliver final assets to client"]
4. [Activity 4, e.g., "Send invoice and receive payment"]
5. [Activity 5, optional]
```

**Quality checks:**
- **Sequential:** Activities happen in order (left-to-right)
- **User actions:** Describe what the user *does*, not what the product *provides*
- **3-6 activities:** Too few = oversimplified, too many = overwhelming

---

### Step 4: Break Activities into Steps (Rocks)
For each activity, list 1-4 steps that detail how the activity is carried out. More than four means the activity is really two. For software, break along Richard Lawrence's Humanizing Work patterns, usually **workflow steps** or **business rule variations** (see `skills/user-story-splitting/SKILL.md`).

```markdown
### Steps:

**For Activity 1: [Activity Name]**
- Step 1: [Detail step 1, e.g., "Review client brief"]
- Step 2: [Detail step 2, e.g., "Draft project proposal"]
- Step 3: [Detail step 3, e.g., "Negotiate timeline and budget"]
- Step 4: [Optional step 4]

**For Activity 2: [Activity Name]**
- Step 1: [Detail step 1]
- Step 2: [Detail step 2]
...
```

**Quality checks:**
- **Actionable:** Each step is something the user does
- **Observable:** You could watch someone perform this step
- **Logical sequence:** Steps follow a natural order

---

### Step 5: Break Steps into Tasks (Stones)
For each step, list 1-4 tasks a person does. More than four means the step is really two. For software, break along Lawrence's patterns (**data variations**, **business rule variations**, **acceptance criteria complexity**, **external dependencies**); when nobody knows enough to split, run a **Tiny Act of Discovery** first.

```markdown
### Tasks:

**For Activity 1, Step 1: [Step Name]**
- Task 1: [Detail task 1, e.g., "Read client brief document"]
- Task 2: [Detail task 2, e.g., "Identify key deliverables"]
- Task 3: [Detail task 3, e.g., "Note budget constraints"]
- Task 4: [Detail task 4, e.g., "Clarify timeline expectations"]

**For Activity 1, Step 2: [Step Name]**
- Task 1: [Detail task 1]
...
```

**Quality checks:**
- **Granular:** Tasks are small, specific actions
- **User-facing or behind-the-scenes:** Include both (e.g., "Send email" and "Receive confirmation")
- **Sliceable:** Each task is small enough to sit above or below a slice line on its own

---

### Step 6: Slice by Outcome: Now / Next / Later
Draw two slice lines across the map. For each slice:
1. **Name the outcome first:** "[These people] can [do or get what], [how we'd know]"
2. **Move below the line** every task that outcome doesn't need. Activities stay, even if empty
3. **Add** any task only this outcome needs
4. **Note the assumptions** the slice rests on (see `skills/assumption-mapping/SKILL.md`)

```markdown
### NOW: [Outcome]
- [Task] — [Activity]
### NEXT: [Outcome]
- [Task] — [Activity]
### LATER: [Outcome]
- [Task] — [Activity]
```

**Quality checks:**
- **Outcome, not tier:** If a slice reads "must-haves," it's a priority tier. Rename it for the result it buys
- **For whom:** Each outcome names the people who get it
- **Now Map or everyday activity?** Use alternative outcomes instead of a sequence, and stop at the map

**Software only, after slicing:** write the Now lane's user stories in full (`skills/user-story/SKILL.md`) and split any that are still too big (`skills/user-story-splitting/SKILL.md`). Find the walking skeleton when the build has real unknowns.

---

### Step 7: Identify Gaps and Opportunities
Review the map and ask:
- Are there missing steps or tasks?
- Are there pain points we're not addressing?
- Are there opportunities to delight users?
- Do all activities flow logically?
- What depends on what? Mark the order that matters; it constrains every slice

### Step 8: Draw It
Lay the map out as the **Story Map Grid** in `template.md`: activities across the top, slices
down the side, empty cells left visible. A map people can see beats one they have to read. For a
shareable page that looks like a wall of sticky notes, the workshop's
`skills/user-story-mapping-workshop/assets/story-map-visual.html` turns the grid into one
self-contained HTML file.

---

## Examples

See `examples/sample.md` for a full story map example.

---

## Common Pitfalls

### Pitfall 1: Activities Are Features, Not User Behaviors
**Symptom:** "Activity 1: Use the dashboard. Activity 2: Generate reports."

**Consequence:** You've mapped the product, not the user journey.

**Fix:** Reframe as user actions: "Activity 1: Monitor project progress. Activity 2: Summarize work for stakeholders."

---

### Pitfall 2: Too Many Activities
**Symptom:** 10+ activities across the backbone

**Consequence:** Map becomes overwhelming and loses focus.

**Fix:** Consolidate. If you have 10 activities, you're likely mixing activities with steps. Aim for 3-6 activities, each with 1-4 steps.

---

### Pitfall 3: Tasks Are Too Vague
**Symptom:** "Task 1: Do the thing"

**Consequence:** Can't prioritize or estimate vague tasks.

**Fix:** Be specific: "Task 1: Enter client email address in the 'Bill To' field."

---

### Pitfall 4: Slices Without Outcomes
**Symptom:** No slice lines at all, or slices labeled "Release 1 / 2 / 3" and filled by must-have, should-have, nice-to-have

**Consequence:** No answer to "why this first?"; the roadmap becomes a feature list.

**Fix:** Draw Now / Next / Later and name each slice for the outcome it buys, for whom.

---

### Pitfall 5: The Walking Skeleton as the MVP
**Symptom:** The first slice is labeled "Walking Skeleton (MVP)"

**Consequence:** A build tactic replaces a product decision. On an everyday Now Map, the label makes no sense at all.

**Fix:** Slice by outcome first. Find the walking skeleton afterwards, only when software is being built.

---

### Pitfall 6: Mapping in Isolation
**Symptom:** PM creates the map alone, then presents it to the team

**Consequence:** No shared ownership or understanding.

**Fix:** Map collaboratively. Run a story mapping workshop with product, design, and engineering.

---

## References

### Related Skills
- `skills/proto-persona/SKILL.md` — Defines the persona for the story map
- `skills/jobs-to-be-done/SKILL.md` — Informs the narrative and activities
- `skills/user-story/SKILL.md` — Tasks from the map become user stories
- `skills/problem-statement/SKILL.md` — Problem statement frames the narrative
- `skills/user-story-mapping-workshop/SKILL.md` — The facilitated version, with neighbor skills offered along the way
- `skills/user-story-splitting/SKILL.md` — Splitting stories from the Now slice (software only)
- `skills/now-next-later-roadmap/SKILL.md` — The roll-up: the map's steps become release-plan epics, laddering up to outcomes

### External Frameworks
- Richard Lawrence & Peter Green, *The Humanizing Work Guide to Splitting User Stories* — The patterns for breaking steps (epics) and tasks (stories)
- Jeff Patton, *User Story Mapping* (2014) — Origin of the story mapping technique; slicing by outcome, and release slicing kept separate from development strategy
- C. Todd Lombardo et al., *Product Roadmaps Relaunched* (2017) — Now / Next / Later
- Teresa Torres, *Continuous Discovery Habits* (2021) — Opportunity solution trees (complementary to story maps)

### Dean's Work
- User Story Mapping Prompt (adapted from Jeff Patton's methodology)

### Provenance
- Adapted from `prompts/user-story-mapping.md` in the `https://github.com/deanpeters/product-manager-prompts` repo.

---

**Skill type:** Component
**Suggested filename:** `user-story-mapping.md`
**Suggested placement:** `/skills/components/`
**Dependencies:** References `skills/proto-persona/SKILL.md`, `skills/jobs-to-be-done/SKILL.md`, `skills/user-story/SKILL.md`, `skills/problem-statement/SKILL.md`
