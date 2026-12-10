# User Story Map Template

Use this template to create a complete user story map (segment, persona, backbone, steps, and tasks).

## Provenance
Adapted from `prompts/user-story-mapping.md` in the `https://github.com/deanpeters/product-manager-prompts` repo.

## Template
```markdown
## User Story Map Template

### Who

#### Segment:
- [Specify the target segment]

#### Persona:
- [Describe the persona and their key characteristics]

### Backbone

#### Narrative:
- [Insert the concise narrative of the persona's objective]

#### Activities:
1. [Describe Activity 1]
2. [Describe Activity 2]
3. [Continue as necessary for up to 5 activities]

#### Steps:
For [Activity 1]:
- Step 1: [Detail Step 1 for Activity 1]
- Step 2: [Detail Step 2 for Activity 1]
- Step 3: [Detail Step 3 for Activity 1]

#### Tasks:
For [Activity 1, Step 1]:
- Task 1: [Detail Task 1 for Step 1 of Activity 1]
- Task 2: [Detail Task 2 for Step 1 of Activity 1]
- Task 3: [Detail Task 3 for Step 1 of Activity 1]

### Order That Matters
- [Dependency, e.g., "Book job → Assign tech"]

### Slices (each named for an outcome)

#### NOW: [These people can do or get what, how we'd know]
- [Task] — [Activity]
- [Activity with no tasks in this slice]: empty, by choice
- Rests on: [assumptions, labeled]

#### NEXT: [Outcome]
- [Task] — [Activity]

#### LATER: [Outcome]
- [Task] — [Activity]

(Now Map or everyday activity: use alternative outcomes instead of a sequence, and stop here.)

### Story Map Grid
One column per step (rock), grouped by activity (boulder); tasks (stones) in the cells.

| | [Activity 1] › [Step 1.1] | [Activity 1] › [Step 1.2] | [Activity 2] › [Step 2.1] |
|---|---|---|---|
| **NOW:** [outcome] | [Task] | — (empty, by choice) | [Task] |
| **NEXT:** [outcome] | [Task] | [Task] | — |
| **LATER:** [outcome] | — | [Task] | [Task] |
```
