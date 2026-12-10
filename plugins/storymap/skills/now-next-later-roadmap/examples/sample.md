# Now / Next / Later Roadmap Example: SaaS

Fieldlight's dispatch team just finished a story mapping workshop and sliced the map into Now /
Next / Later. Each slice already has an outcome. This roadmap keeps them.

The SaaS twist: leadership's last roadmap was eight features by quarter. Three slipped, and nobody
could say what the five that shipped had changed.

---

## Business Outcome

**Cut first-year churn among 10-40 truck HVAC shops from 18% to 12%.** Exit interviews blame "the
morning chaos" more than price or features.

## ROADMAP

| | NOW (>80%) | NEXT (~50%) | LATER (<30%) |
|---|---|---|---|
| **Product outcome** | Dispatchers recover from a sick call in ten minutes, without calling every customer by hand | Customers trust the new arrival window without calling the office | The day plans itself around who's working |
| **Why this confidence** | 5-shop pilot: recovery dropped from 50 to 12 minutes (Fact) | Shops say customers call to check; we haven't seen a link stop that (Inference) | Dispatchers say "the software can't know my techs" (Fact); whether it could learn is an Assumption |
| **Ladders up to the business outcome by** | Morning chaos is the top exit reason | Office call volume is the second | Long-term: removes the dispatcher bottleneck as shops grow |

## RELEASE PLAN

### NOW: Epics to do
| Ladders up to | Epic | Time box |
|---|---|---|
| Recover from a sick call in ten minutes | If we show stranded jobs and suggest a reshuffle techs can accept, dispatchers recover in under ten minutes | 4 weeks |
| Recover from a sick call in ten minutes | If customers get the new window in one tap, dispatchers stop spending the recovery on the phone | 2 weeks |

### NEXT: Epics to validate
| Ladders up to | Epic | Time box |
|---|---|---|
| Customers trust the new window | If customers see their tech's live location, "where's my tech" calls drop by a third | 4 weeks |
| Customers trust the new window | If customers can rebook by replying to a text, office reschedule calls drop | 4 weeks |

### NEXT: Tiny Acts of Discovery
| Assumption | Test | Result that moves it to Now |
|---|---|---|
| A tracking link reduces "where's my tech" calls | Fake-door link in texts at 3 shops for two weeks | Clicks on 40%+ of texts, and office calls drop |
| Customers will rebook themselves | Concierge: office rebooks by text reply at 2 shops | 30%+ of reschedules handled by reply |

### LATER: Tiny Acts of Discovery
| Assumption | Test | Result that moves it to Next |
|---|---|---|
| Most of a dispatcher's planning follows rules a system could learn | Shadow 2 dispatchers for a morning; sort decisions into rules vs. judgment | Two-thirds or more are rules |

## What Moved and Why
| Date | Item | From → To | Evidence |
|---|---|---|---|
| Pilot week 3 | Recover from a sick call | Next → Now | Recovery time 50 → 12 minutes in 5 shops |

---

**Why this works:**
- **The story map's outcomes survived.** Each slice became a product outcome, word for word, on
  the strategic layer. The epics sit underneath, each a time-boxed bet on its outcome. The two Now epics, 4 weeks and 2, shape one six-week bet.
- **The outcomes governed the epics, and the plan left room.** The two Now epics take about 55%
  of the team's capacity. When a "parts inventory" epic came up that no outcome on this roadmap
  explains, it didn't have to fight the roadmap: it went into the other 45%, alongside support
  escalations and an overdue upgrade, for the team to schedule.
- **Every confidence call carries a reason and a label.** Now is Now because of pilot data, not
  because it's next in line.
- **Later is honest.** No features, one test. The team can say "we don't know yet, and here's how
  we'll find out."
- **The move log is the pitch.** Leadership saw one item earn its way to Now with evidence. That
  did more for trust than any date.
