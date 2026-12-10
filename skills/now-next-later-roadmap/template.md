# Now / Next / Later Roadmap Template

Two layers. The strategic roadmap (product outcomes) governs the tactical release plan (epics).
Share the roadmap widely; work the release plan with the team, top-down.

---

Everything ladders up: epics → product outcomes → business outcome.

## Business Outcome: what's in it for the business

[One measurable outcome, with direction and a rough target: "Cut ___ from ___ to ___"]

---

## ROADMAP: strategic (product outcomes as goals; no features, no epics, no dates)

| | NOW (>80% confidence) | NEXT (~50% confidence) | LATER (<30% confidence) |
|---|---|---|---|
| **Product outcomes** (what's in it for the customer) | [These people can do what, how we'd know] | [...] | [...] |
| **Why this confidence** (Fact / Inference / Assumption) | [...] | [...] | [...] |
| **Ladders up to the business outcome by** | [...] | [...] | [...] |

---

## RELEASE PLAN: tactical (epics, each under the outcome it serves)

### NOW: Epics to do
| Ladders up to (product outcome) | Epic: if we [build this] for [these people], we expect [outcome] to move by [how much] | Time box to complete it (1, 2, or 4 weeks) |
|---|---|---|
| [...] | [...] | [...] |

### NEXT: Epics to validate
| Ladders up to (product outcome) | Epic (solution hypothesis) | Time box to complete it (1, 2, or 4 weeks) |
|---|---|---|
| [...] | [...] | [...] |

### NEXT: Tiny Acts of Discovery (to move Next → Now)
| Assumption | Test | Result that moves it to Now |
|---|---|---|
| [...] | [...] | [...] |

### LATER: Tiny Acts of Discovery (to move Later → Next)
| Assumption | Test | Result that moves it to Next |
|---|---|---|
| [...] | [...] | [...] |

(Later has no epics. That's the point.)

### Capacity
| Outcome epics (sum of Now time boxes) | Team capacity | Share | Left for walk-ins, orphans, keep the lights on |
|---|---|---|---|
| [...] | [...] | [aim for 50-60%] | [...] |

---

## What Moved and Why
| Date | Item | From → To | Evidence |
|---|---|---|---|
| [...] | [...] | [...] | [...] |

## Checks
- [ ] Ladder, top rung: one business outcome, and every product outcome says how it moves it
- [ ] Ladder, bottom rung: every outcome epic names the product outcome it moves; each has a time box to complete it (1, 2, or 4 weeks) and one hypothesis
- [ ] Capacity: outcome epics take 50-60% of capacity; the rest is left for walk-ins, orphan epics, and keep-the-lights-on work
- [ ] No dates and no quarters anywhere on the roadmap layer
- [ ] Every Now item has evidence behind its confidence
- [ ] Later holds problems and discovery, not specs
- [ ] Every Tiny Act of Discovery names its assumption and the result that moves the item
- [ ] Roadmap visual: one self-contained HTML page from `assets/roadmap-visual.html` (unless the person says no)
