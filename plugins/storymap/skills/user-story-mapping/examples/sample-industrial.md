# User Story Map Example — Industrial

A story map for **Northfield Automation's** NFA-500 commissioning experience — the work a systems
integrator does to get a controller installed, configured, and running on a customer's line.

**The industrial twist:** the backbone spans days and sites, not minutes and screens. Some steps
happen in a shop, some in a plant, and some at 2am. And slices are constrained by physical
delivery — you can't ship half a controller.

---

```markdown
## User Story Map: NFA-500 Commissioning

### Backbone: activities (boulders) and their steps (rocks), left to right

| Specify | Configure in shop | Install on site | Commission | | Hand off | Support |
|---|---|---|---|---|---|---|
| Size the I/O | Build the config | Mount and wire | Test the points | Get sign-off | Hand over the docs | Diagnose faults |

### Tasks (stones) under each step, sliced

| | Size the I/O | Build the config | Mount and wire | Test the points | Get sign-off | Hand over the docs | Diagnose faults |
|---|---|---|---|---|---|---|---|
| **NOW: An integrator commissions a controller end to end, by hand, and the line runs** | Select I/O modules for channel count | Build config on a laptop | Mount in panel with standard kit | Verify each I/O point | Sign a paper test sheet | Print point list for plant | Read fault codes at panel |
| **NEXT: Integrators stop paying for rework** | Validate module mix against panel space | Import config from a previous job | Verify wiring before power-up | Auto-test all points in sequence | Produce a signed test record | Generate handoff doc | Export fault history |
| **LATER: Integrators scale across jobs without extra site visits** | Quote generator from line survey | Config templates by machine type | Guided install checklist | — (empty, by choice) | Remote witness for sign-off | Plant training mode | Remote firmware update |

---

### Detail: inside three Commission tasks (this level becomes acceptance criteria)

**Verify each I/O point** (Now)
- Toggle output and confirm at the device
- Trigger input and confirm at the controller
- Record pass/fail per point

**Auto-test all points in sequence** (Next)
- Run the full point list unattended
- Flag failures with slot and point number
- Produce a signed test record

**Remote witness for sign-off** (Later)
- Customer engineer observes the test remotely
- Test record signed without a second site visit
```

---

## What this map teaches that the SaaS one can't

- **Now is genuinely thin, and it's still a real outcome.** The Now slice commissions a
  controller manually, point by point, with a printed list. Slow, and the line runs, which is the
  outcome the plant pays for. A SaaS map can slice thinner; here the floor is "the line runs."
  (How the team *builds* Now, including any walking skeleton, is a separate plan.)
- **Slices follow economics, not screens.** Next targets rework (the expensive failure in
  commissioning), Later targets scale across jobs. Neither is a feature grouping.
- **One activity spans two locations and two organizations.** "Commission" happens on the
  customer's floor, performed by an integrator, witnessed by a plant engineer. Mapping it as a
  single actor's task would have hidden the sign-off step entirely — which is where Later's value is.
- **The last column is where the product lives longest.** Support runs for a decade after
  commissioning ends. Story maps that stop at "hand off" systematically under-serve the phase with
  the most cumulative user-hours.
- **Remote witness (Later) is a workflow change disguised as a feature.** It removes a site visit from
  the customer's engineer, not the integrator's. Mapping across both actors is what made that
  visible.
