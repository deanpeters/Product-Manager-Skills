# Now / Next / Later Roadmap Example: Industrial

Northfield Automation's SmartLink team has a position worth taking: remote, slot-level diagnostics
for NFA-500 retrofit lines (see the `competitive-matrix` industrial example). Now it needs a
roadmap.

The industrial twist: confidence moves slowly. A Tiny Act of Discovery may mean a site visit and a
plant's IT approval, and one result moved an outcome **right**.

---

## Business Outcome

**Grow NFA-500 service-contract renewals from 61% to 75%.** Plants that drop the contract say the
integrator fixes things anyway.

## ROADMAP

| | NOW (>80%) | NEXT (~50%) | LATER (<30%) |
|---|---|---|---|
| **Product outcome** | Maintenance managers know why an NFA-500 line stopped, within minutes, without a site visit | The senior tech's know-how about this plant stays when he's off shift | Managers fix most stops remotely, on any retrofitted line |
| **Why this confidence** | Field data and 3 pilot plants (Fact) | 4 of 6 plants keep a homegrown fault log (Fact); whether they'd share it with a tool is an Assumption | No data beyond NFA-500 lines (Assumption) |
| **Ladders up to the business outcome by** | Time-to-cause beats waiting for the integrator, the reason plants drop the contract | Plant-specific knowledge makes the contract hard to replace | Expands the contract's value past NFA-500 |

## RELEASE PLAN

### NOW: Epics to do
| Ladders up to | Epic | Time box |
|---|---|---|
| Know why a line stopped | If managers see slot-level faults remotely, inside the plant's network rules, time-to-cause drops from next-day to under 15 minutes | 4 weeks (plant IT approval is secured before the box starts, not inside it) |

### NEXT: Epics to validate
| Ladders up to | Epic | Time box |
|---|---|---|
| Keep the senior tech's know-how | If techs can attach notes to a slot and see "last time this happened," repeat faults get fixed faster on any shift | 4 weeks |

### NEXT: Tiny Acts of Discovery
| Assumption | Test | Result that moves it to Now |
|---|---|---|
| Senior techs will write notes into a tool | Paper card on the panel for each fault, at 2 pilot plants, for one month | Notes on half the faults or more, without nagging |

### LATER: Tiny Acts of Discovery
| Assumption | Test | Result that moves it to Next |
|---|---|---|
| Our diagnostics work on non-NFA retrofit I/O | Bench-test SmartLink against two competitor I/O racks | Slot-level detail on both |
| Plant IT will approve remote access for non-NFA lines | Ask 3 pilot plants' IT for the approval path | A path exists in 2 of 3 |

## What Moved and Why
| Date | Item | From → To | Evidence |
|---|---|---|---|
| Pilot month 2 | "Managers fix most stops remotely" | Next → Later | Bench test: competitor racks hide slot detail; remote fixes on non-NFA lines aren't feasible yet |

---

**Why this works:**
- **An item moved right, and that's the roadmap working.** "Fix most stops remotely, on any line"
  started in Next. A two-day bench test moved it to Later before anyone built it. The log makes
  that a win, not a slip.
- **The homegrown alternative became a roadmap outcome.** The matrix showed the senior tech's fault
  log was a rival. The roadmap turns it into what to build next: keep his know-how in the tool.
- **Tiny Acts of Discovery fit a plant.** A paper card on a panel is cheap, and it tests the real
  assumption (will techs write things down?) before any software exists.
- **No dates, even in a long-cycle business.** The plant's budget cycle is real, so the dated
  commitments (hardware delivery, contract renewal dates) live in a separate release schedule, off
  this roadmap.
