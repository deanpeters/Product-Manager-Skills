---
name: design-ui
description: Turn a PRD, user stories or an idea into designed pages and app screens with traceability to user needs.
argument-hint: "<product, PRD, stories, or page to design>"
uses:
  - ui-design
  - user-story-mapping
  - proto-persona
  - positioning-statement
outputs:
  - Screen inventory traced to stories
  - Key flows and per-screen specs
  - Visual mockup (design canvas or HTML)
---

# /design-ui

Design the pages or app screens for a product, grounded in its PM artifacts.

## Invocation

```text
/design-ui Mobile app for the food delivery PRD we just wrote
/design-ui Landing page for a tutoring marketplace in Dhaka
```

## Workflow

1. Reuse any persona, positioning, PRD or stories already in the conversation. If there are none and the idea is vague, create a quick `proto-persona` first.
2. If stories exist but there is no MVP slice, run `user-story-mapping` to pick the screens that matter.
3. For a landing page, make sure a `positioning-statement` exists; its one-liner becomes the hero.
4. Run `ui-design`: brief, screen inventory, flows, specs, visual direction, then produce the mockup.
5. Review with the product owner and apply one change.

## Checkpoints

- Every screen traces to a story or requirement.
- No invented statistics, testimonials or user counts.
- Assumptions are tagged.

## Next Steps

- Test the design with real users using `pol-probe`.
