---
name: ui-design
argument-hint: "[product, PRD, stories, or page to design]"
description: Turn a product idea, PRD or user stories into designed pages and app screens (web pages, landing pages, mobile and web app UIs) with a screen inventory, user flows, per-screen specs and a visual mockup. Use when the user wants to see what the product looks like.
type: workflow
theme: pm-artifacts
best_for:
  - "Going from PRD and stories to screens a team can react to"
  - "Designing a landing page or marketing site for a product idea"
  - "Showing a live demo audience what an idea looks like in minutes"
scenarios:
  - "We have a PRD; show me the main app screens"
  - "Design the landing page for this product"
  - "Mock up the MVP flow from these user stories"
estimated_time: "10-30 min"
---

## Purpose

Turn product thinking into something people can see. This skill connects the upstream PM artifacts (canvas, problem statement, persona, PRD, stories, story map) to concrete pages and screens, so every screen exists for a reason and traces back to a user need.

It covers two kinds of design:

- **App designs**: screens for a mobile app, web app, dashboard or tool, organised around user flows.
- **Page designs**: a landing page, marketing site, product page or single web page, organised around a narrative that moves a visitor to one action.

This is not pixel-perfect production design. It is a fast, credible first version that a product owner, a team or an audience can react to, change and validate.

## Input

Use whatever exists, in this order of preference:

1. User stories or a story map with an MVP slice (best: screens map directly to stories)
2. A PRD (use its functional requirements and scope)
3. A problem statement, proto-persona, positioning statement or Lean Canvas
4. Only an idea in one sentence (then state your assumptions clearly)

If earlier steps in this conversation produced any of these, reuse them. Do not ask for what you already have.

## Process

### Step 1: Clarify the design brief (ask at most 3 questions)

Ask only what changes the design, and skip any question the inputs already answer:

- **Platform**: mobile app, web app, responsive website, landing page, or several?
- **Look and feel**: any brand, colours, design system, or reference products? If none, propose a direction.
- **Language and audience**: which languages (for example English and Bangla), and anything about the users that affects the UI (low bandwidth, older users, field use, accessibility needs)?

If no one can answer, pick sensible defaults, state them in one line, and continue.

### Step 2: Build the screen inventory

List every screen or page section the MVP needs, and trace each one to the stories or requirements it serves. Keep the MVP small: usually 3 to 7 app screens, or 5 to 9 landing page sections.

| Screen or section | Purpose | Stories or requirements served | Primary action |
|---|---|---|---|

Any screen that serves no story is out of scope. Any MVP story with no screen is a gap: add a screen or flag it.

### Step 3: Map the key flows (app designs)

Write the happy path for the one or two most important jobs as a short sequence, for example: Onboarding > Home > Create order > Confirm > Track. Add one edge case per flow (error, empty data, no connection). For page designs, write the narrative instead: hook > problem > solution > proof > how it works > call to action.

### Step 4: Specify each screen

For each screen, in a compact block:

- **Layout regions**: header, main content, navigation, footer, and what sits in each
- **Components**: lists, cards, forms, tabs, buttons, charts, with real labels
- **Content**: realistic sample content that fits the persona and market (local names, currency, places). Never lorem ipsum. Use bracketed placeholders like [price] only for facts you do not know.
- **States**: empty, loading, error and success, where they apply
- **Accessibility**: tap targets at least 44 px, contrast at least 4.5:1 for body text, labels on every input, nothing communicated by colour alone

### Step 5: Set the visual direction

If a brand or design system exists, follow it. Otherwise choose and state once: one dark and one light colour, one or two accents, a type pairing, a spacing scale, corner radius, and a tone (for example calm and trustworthy, or bold and playful) that fits the persona and positioning. For multilingual products, choose fonts that cover every script used (for example Noto Sans Bengali or Hind Siliguri for Bangla).

### Step 6: Produce the design

Make the design visible, not just described:

- **If Claude's Design artifact type is available**, create the design from it: one artboard per screen or page, laid out in flow order, with the specs from Step 4 applied.
- **Otherwise**, build a self-contained HTML mockup: mobile screens as phone-sized frames side by side, or a landing page as one scrolling page. Use real copy and the visual direction from Step 5.
- If the user only wants a spec (for a designer or a design tool), deliver Steps 2 to 5 using `template.md` and skip the mockup.

### Step 7: Review and iterate

Close with:

1. A traceability check: each screen and the stories it covers, plus any gaps
2. Assumptions and open questions, tagged **Assumption** or **Open Question**
3. One question to the product owner: "Is this what you imagined? What is the one thing you would change?" Apply that change if they answer.

## Landing page pattern

For a page design, a strong default section order is:

1. **Hero**: the positioning in one line, one supporting line, one primary call to action, and a product visual
2. **Problem**: the pain in the customer's words (from the problem statement)
3. **Solution**: three key benefits, not features
4. **How it works**: three steps
5. **Proof**: testimonials, numbers, logos or a pilot result (placeholders if none exist yet; never invent them)
6. **Pricing or offer**, if relevant
7. **FAQ**: the top objections
8. **Final call to action** and footer

## Quality checklist

- Every screen traces to a story or requirement, and every MVP story has a screen
- One primary action per screen, visually dominant
- Real, market-appropriate content; no lorem ipsum; no invented statistics or testimonials
- Empty, loading and error states considered for data screens
- Consistent components, spacing and colours across screens
- Accessible contrast, tap targets and labels
- Assumptions visible, not hidden

## Anti-patterns

- **Designing before framing**: screens with no problem or user behind them. Go back to `problem-statement` or `proto-persona` first.
- **Feature soup**: every requirement crammed onto the home screen. Use the MVP slice from `user-story-mapping`.
- **Pretty but untraceable**: beautiful screens that no story asks for.
- **Fake proof**: made-up testimonials, user counts or ratings on a landing page.
- **Happy path only**: no empty, error or offline states.

## Related sub-skills

- Before: `problem-statement`, `proto-persona`, `positioning-statement`, `prd-development`, `user-story`, `user-story-mapping`, `storyboard`, `customer-journey-map`
- After: `pol-probe` (test the design cheaply with real users), `user-story-splitting` (if review exposes large stories)
