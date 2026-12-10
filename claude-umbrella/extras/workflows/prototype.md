---
name: prototype
description: Turn a design, PRD or user stories into a clickable, interactive prototype with a usability test script.
argument-hint: "<design, screens, PRD or stories to prototype>"
uses:
  - ui-design
  - interactive-prototype
  - discovery-interview-prep
outputs:
  - Learning goals and prototype scope
  - Interactive HTML prototype (shareable link where publishing is available)
  - Usability test script
---

# /prototype

Make the product clickable so people can feel the flow and real users can test it.

## Invocation

```text
/prototype The food delivery app screens we just designed
/prototype Checkout flow from these user stories
```

## Workflow

1. If no design exists yet, run `ui-design` Steps 1 to 5 first (brief, inventory, flows, specs, visual direction).
2. Run `interactive-prototype`: learning goals, fidelity, interaction map, build, self-check, test script.
3. If the user plans real user sessions, use `discovery-interview-prep` to plan recruiting and questions.

## Checkpoints

- Learning goals come before building.
- The critical flow and one edge case work end to end.
- Restart and hotspot helpers are present.

## Next Steps

- Run the test with 3 to 5 users, then feed findings into `user-story`, `prd-development` or `ui-design`.
