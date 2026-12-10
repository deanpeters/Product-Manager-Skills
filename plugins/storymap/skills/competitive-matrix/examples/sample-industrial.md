# Competitive Matrix Example: Industrial

Northfield Automation has an opportunity on its tree: **SmartLink remote diagnostics** for lines
running on the NFA-500. Before the team story-maps it, the PM runs the matrix to see whether
there's a position worth taking.

The industrial twist: the named competitor is the least of it. A line that runs is a line nobody
wants to touch, and plants have people they already trust.

---

## 1. Persona and job

- **Persona:** Maintenance manager at a mid-size plant, two shifts, a small controls team, legacy
  lines retrofitted over the years
- **Job:** "Know why a line stopped and get it running again, fast, without waiting for someone to
  drive in"

## 2. Yardsticks

- **High benefit means the persona gets:** the cause of a stop in minutes, and the line back up
  within the shift, without a site visit
- **High differentiation means nothing else on the matrix:** shows the cause at the slot level on
  retrofitted lines, from wherever the manager is

## 3. Alternatives

| # | Alternative | Kind |
|---|---|---|
| 1 | Keep running as is: walk the line, read the panel, call the night tech | Keep what they have |
| 2 | Call the controls integrator who did the last retrofit | Hire somebody |
| 3 | The fault log the senior tech keeps in a spreadsheet, plus his memory | Homegrown |
| 4 | An engineer's Raspberry Pi logger with an AI chat that explains fault codes | Roll their own with AI |
| 5 | Helix Connect remote monitoring | Competitor (direct) |

Checks: keep-what-they-have ✓ · four non-competitors ✓ · named the way the manager names them ✓

## 4. Placements

| Alternative | Benefit | Diff. | Reason | Label |
|---|---|---|---|---|
| Keep running as is | Mid | Low | Works because the night tech knows the line; fails when he's off | Fact: 6 site visits |
| Controls integrator | High | Mid | Finds anything; earliest visit is next day, billed by the hour | Fact: service records |
| Senior tech's fault log | Mid | Mid | Knows this plant's quirks no tool knows; lives in one man's head | Fact: 4 of 6 plants |
| Pi logger + AI chat | Low | Mid | Explains codes well; can't see the I/O, and IT won't let it on the network | Inference: 2 plants piloted, both stalled at IT |
| Helix Connect | Mid | Low | Dashboards; generic to new machines, weak on retrofitted I/O | Fact: Helix spec sheet |
| **SmartLink diagnostics** | High | **High** | Slot-level fault detail on retrofitted NFA-500 lines, remote, inside the plant's network rules | Fact: NFA-500 field data, 3 pilot plants |

## 5. The matrix

```
 Differentiation
 High │                        │  SmartLink ●
      │                        │
      ├────────────────────────┼────────────────────────
      │  Pi logger + AI ●      │  Senior tech's log ●  Integrator ●
      │                        │
  Low │       Keep as is ●     │  Helix ●
      └────────────────────────┴────────────────────────
        Low                Benefit                 High
```

(Keep as is and the senior tech's log sit at Mid benefit, on the center line.)

## 6. Be real

The team's first instinct was to dismiss "keep running as is" as Low benefit. The site visits said
no: on a normal shift with the night tech on, the plant does fine. That's why nobody buys. It moved
to Mid.

SmartLink's top-right placement held, but only for **NFA-500 lines.** The team was tempted to claim
"any retrofitted line." There is no field data for that, so it's an Assumption, and the dot stays
scoped to where the evidence is.

The Pi logger was placed honestly too. It explains fault codes better than Helix does. Its
problem isn't the AI; it's that it can't see the I/O and IT won't approve it.

## 7. Reading

1. **Where we stand:** Position worth taking, scoped to NFA-500 lines.
2. **Who we're really up against:** **The controls integrator.** Managers trust their integrator and
   already have the number. SmartLink wins on time-to-cause (minutes, not next day), not on
   expertise. The second rival is the senior tech's log: winning means *capturing* what he knows,
   not replacing him.
3. **What would erode us:** Helix adding retrofit I/O support, or the integrator offering remote
   access. Watch both.

## 8. Hand-off to positioning-statement

- **that** shows why a retrofitted line stopped, down to the slot, within minutes and without a
  site visit
- **Unlike** waiting for the controls integrator to drive in
- **provides** remote, slot-level diagnostics built for NFA-500 retrofit lines, inside the plant's
  own network rules

---

**Why this works:**
- **"Hire somebody" turned out to be the rival.** Positioning against Helix would have argued about
  dashboards. The real comparison is the integrator's next-day visit.
- **The scope held the line on honesty.** SmartLink is top-right where there's evidence (NFA-500)
  and nowhere else yet. That scoping goes straight into the story map: the first slice serves
  NFA-500 plants.
- **The homegrown alternative pointed to a feature.** The senior tech's log is valued *because* it
  holds plant-specific knowledge. That's a design hint, not just a competitor.
