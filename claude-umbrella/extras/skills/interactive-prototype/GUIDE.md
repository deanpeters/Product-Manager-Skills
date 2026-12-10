---
name: interactive-prototype
argument-hint: "[design, screens, PRD or stories to prototype]"
description: Turn UI designs, screen specs or user stories into a clickable, interactive prototype (one self-contained HTML page with working navigation, forms and fake data) plus a short usability test script. Use when the user wants to click through the product, demo it, or test it with real users.
type: workflow
theme: pm-artifacts
best_for:
  - "Making designed screens clickable for a demo or stakeholder review"
  - "Testing the MVP flow with real users before writing production code"
  - "Showing a live audience the product working end to end"
scenarios:
  - "Make these screens clickable"
  - "Build a prototype of the MVP flow I can share with the team"
  - "I want to test the checkout flow with five users this week"
estimated_time: "15-40 min"
---

## Purpose

A static design shows what the product looks like. A prototype shows how it behaves. This skill turns the output of `ui-design` (or any screen specs, PRD or stories) into something people can tap, type into and move through, so a team can feel the flow, a stakeholder can say yes or no, and real users can be tested before any production code exists.

The prototype is a learning tool, not the product. It fakes the backend, uses sample data, and only goes as deep as the questions it needs to answer.

## Input

Use whatever exists, in this order of preference:

1. A design from `ui-design` (screen inventory, flows, specs, visual direction)
2. Screen specs or wireframes from another source
3. User stories or a story map with an MVP slice
4. A PRD or only an idea (then run `ui-design` Steps 1 to 5 quickly first)

Reuse everything already in the conversation. Keep the visual direction identical to the design, so the prototype and the design match.

## Process

### Step 1: Define what the prototype must answer

Write one to three learning goals before building, for example:

- "Can a first-time user place an order in under 2 minutes without help?"
- "Do users understand the difference between the two plans?"
- "Will the product owner sign off on this flow for the MVP?"

The goals decide the scope. Anything that does not serve a goal stays static or is left out.

### Step 2: Choose the fidelity and scope

| Fidelity | When | What works |
|---|---|---|
| **Click-through** | Fast demos, early concept checks | Screens link to each other; buttons navigate |
| **Interactive** (default) | Usability tests, stakeholder sign-off | Navigation plus working forms, validation, lists that update, simple state |
| **High-fidelity** | Investor or launch demos | All of the above plus transitions, realistic data volumes, edge states |

Pick the one or two critical flows from the design (the happy path plus one edge case). Usually 3 to 7 screens.

### Step 3: Map the interactions

For each screen, list its interactive elements and what each does:

| Screen | Element | Action | Result |
|---|---|---|---|
| Home | "Order now" button | tap | go to Menu |
| Checkout | Phone field | submit empty | show "Enter your phone number" |

Include the states the learning goals need: empty, loading (a short fake delay), error, and success.

### Step 4: Build the prototype

Build ONE self-contained HTML file:

- **Structure**: each screen is a section; only one is visible at a time. A small router switches screens, and the browser back button or an on-screen back arrow returns.
- **State**: keep it in JavaScript variables (cart items, logged-in user, form values). If you persist anything in browser storage, wrap every read and write in try/catch and work without it.
- **Fake data**: a small local array of realistic, market-appropriate records (local names, places, currency such as BDT). No real personal data. Never invent statistics, reviews or testimonials presented as real.
- **Real interactions**: forms validate and show inline errors, lists filter or update, totals recalculate, toggles toggle, success screens confirm what happened.
- **Frame**: for a mobile app, show the screens inside a phone-sized frame (about 390 x 844) centred on the page; for a web app or page, use the full width and stay responsive.
- **Presenter helpers**: a small, unobtrusive toolbar with **Restart** (reset all state to the first screen) and **Show hotspots** (outline everything clickable). Hide it with one click for user tests.
- **Accessibility**: real buttons and labels, visible focus, keyboard navigation, contrast at least 4.5:1, tap targets at least 44 px.
- **No external dependencies** unless they are needed and load from a public CDN; no backend, no API keys, no tracking.

If Claude's artifact publishing is available, publish the prototype as an artifact so it has a shareable link that works on a phone. Otherwise deliver the HTML file.

### Step 5: Self-check before handing over

Click through every flow mentally or in a preview:

- Every button and link does something or is clearly disabled
- No dead ends: every screen has a way forward or back
- Restart returns to a clean state
- The edge case in each flow can be triggered on purpose
- Text fits on a small phone screen

### Step 6: Write the usability test script

Add a short script the user can run with 3 to 5 real users:

1. **Intro** (one line): "We are testing the product, not you. Please think aloud."
2. **Tasks**: two to four realistic tasks tied to the learning goals, written as scenarios, not instructions (for example, "You are hungry at the office and have 150 taka. Get lunch delivered." rather than "Tap Order now").
3. **What to observe**: where they hesitate, misclick, or ask for help; time to complete.
4. **Follow-up questions**: "What did you expect to happen here?", "What was confusing?", "Would you use this? Why or why not?"
5. **Success criteria**: the measurable signal from each learning goal.

### Step 7: Close the loop

List what the prototype fakes (payments, login, notifications, real data), the assumptions it tests, and the next step: run the test, then feed findings back into `user-story`, `prd-development` or `ui-design`.

## Quality checklist

- Learning goals written before building, and the scope matches them
- Matches the design's visual direction and content
- Critical flow works end to end, including one edge case
- Restart and hotspot helpers present
- No dead ends, no lorem ipsum, no fake proof
- Single self-contained file, works on a phone
- Usability test script included

## Anti-patterns

- **Prototyping everything**: every screen and setting made interactive. Build only what the learning goals need.
- **Building the product by accident**: real backends, databases or authentication. Fake it.
- **Leading tasks**: test scripts that tell users which button to press.
- **Demo-only paths**: a flow that works only if the presenter clicks in exactly the right order. Make it robust.
- **Testing with colleagues only**: the people who wrote the PRD are not the users.

## Related sub-skills

- Before: `ui-design`, `user-story-mapping`, `user-story`, `prd-development`
- After: `pol-probe` (frame the experiment), `discovery-interview-prep` (plan the user sessions), `user-story-splitting` (if testing exposes large stories)
