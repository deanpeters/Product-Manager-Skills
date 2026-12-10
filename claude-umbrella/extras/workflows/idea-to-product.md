---
name: idea-to-product
description: Go from a Lean Canvas or one-line idea to a problem statement, persona, market analysis, PRD, story map, designed screens and an optional prototype in one guided run.
argument-hint: "<Lean Canvas text or photo, or a one-line product idea>"
uses:
  - problem-statement
  - proto-persona
  - market-landscape-scan
  - tam-sam-som-calculator
  - competitive-research-snapshot
  - positioning-statement
  - prd-development
  - user-story
  - user-story-mapping
  - ui-design
  - interactive-prototype
outputs:
  - Problem statement and proto-persona
  - Market analysis (landscape, market size, competitors)
  - Positioning statement
  - MVP PRD
  - Story map with top MVP stories
  - Designed screens
  - Optional clickable prototype
---

# /idea-to-product

The full journey from an idea to something you can see, in one session. Built for live demos and workshops as well as real work.

## Invocation

```text
/idea-to-product [paste the Lean Canvas or describe the idea]
```

## Workflow

1. **Frame**: read the canvas or idea. Ask up to 3 clarifying questions. Write a `problem-statement` and one `proto-persona`.
2. **Market analysis**: size and map the market before positioning, so positioning is grounded in real alternatives.
   - `market-landscape-scan`: segments, direct players, adjacent players, substitutes and whitespace.
   - `tam-sam-som-calculator`: TAM, SAM and SOM with every assumption and method stated. Use the canvas's Customer Segments as the starting point.
   - `competitive-research-snapshot`: 3 to 5 closest competitors or alternatives, a comparison matrix, and the "so what" for this product.
   - Use web search when it is available and cite sources. Never invent market figures: where data is missing, show the calculation with clearly labelled assumptions, or mark it as an **Open Question**.
   - Short on time (for example a live demo): run a lite version, a one-paragraph landscape, a top-down TAM/SAM/SOM estimate, and a 3-competitor table, and say it is a lite version.
3. **Position**: write a short `positioning-statement` using the competitors and whitespace from step 2 as the "unlike" alternatives.
4. **Specify**: write an MVP PRD with `prd-development`. Its business case section MUST include a **Market Analysis** subsection carrying over step 2: market size (TAM/SAM/SOM with assumptions), landscape and whitespace, competitor comparison, and why now. Tie success metrics to the canvas's Key Metrics where they exist.
5. **Slice**: run `user-story-mapping`, draw the MVP line, and write the top 3 to 5 MVP stories with `user-story` (Gherkin acceptance criteria).
6. **Design**: run `ui-design` on the MVP stories and produce the screens.
7. **Prototype** (optional, if time allows): run `interactive-prototype` to make the critical flow clickable, with Restart and hotspot helpers for presenting.
8. **Wrap up**: list what AI produced, what humans decided, and every open assumption to validate with real customers.

Pause briefly after each step so the user or product owner can correct course before the next one.

## Checkpoints

- Each step reuses the previous step's output; nothing is re-asked.
- Every gap is tagged **Assumption** or **Open Question**.
- The PRD contains a Market Analysis subsection, and every market figure has a source or a stated assumption.
- The MVP stays small enough to design in 3 to 7 screens.

## Next Steps

- `pol-probe` to test the riskiest assumption cheaply.
- `roadmap-planning` once the MVP is validated.
