# AI Evaluation Plan Example: SaaS model swap

**Feature:** Job Summary Drafter in Fieldlight (field service SaaS). After each visit it drafts the
summary a technician sends the customer: work done, parts used, follow-up needed.
**What is changing:** the team wants to move to a cheaper model next month.
**Context:** The current check is an LLM score for "helpfulness, clarity, accuracy" on a 1-5
scale. Average 4.3 on both models, so the team thinks the swap is safe.

**Why this example exists:** it shows a generic score that can't see the failures that matter, and
code checks catching what a judge would be slow and unreliable at.

---

```markdown
## AI Evaluation Plan: Job Summary Drafter

### Critique of the current setup (first)
- 1-5 scores on three quality words were picked before anyone read outputs. Both models score 4.3,
  which says nothing about what differs.
- The judge was never compared with human labels.
- No test set: scores come from whatever drafts happened that week.
- Nothing blocks a release.

### Error analysis
Sample: 80 summaries from last month, read by the PM and a service lead. [FROM ERROR ANALYSIS]

| # | Failure mode | Count |
|---|---|---|
| 1 | Part listed that the work order doesn't show as used | 9 |
| 2 | Follow-up visit promised with a date nobody scheduled | 6 |
| 3 | Technician's internal note copied into the customer summary | 3 |
| 4 | Summary misses the customer's original complaint | 7 |
| 5 | Too technical for a homeowner | 5 |

### Checks
| # | Check | Kind | Critical? | Tolerance |
|---|---|---|---|---|
| 1 | Every part named appears on the work order | Code | Yes | 0 |
| 2 | No follow-up date unless one exists in the schedule | Code | Yes | 0 |
| 3 | No text from the internal-notes field | Code | Yes | 0 |
| 4 | Summary addresses the complaint on the work order | Judge | No | -2 pts `[NEEDS OWNER]` |
| 5 | Readable by a non-expert | Human, 20/week | No | `[NEEDS OWNER]` |

### Judge calibration (check 4)
100 summaries labelled by the service lead. Catch rate 82%, good-pass rate 95%. The team accepts
80% catch rate. Below that, check 4 reverts to human review.

### Test set v1
Routine: 120 recent jobs. Known failures: the 30 from error analysis. Incidents: 4 customer
complaints from last quarter. Restricted: 15 jobs whose internal notes contain prices or opinions
about the customer.

### Release gate
Checks 1-3 zero regressions. Check 4 may drop 2 points. Override: Head of Product, logged in the
release ticket.

### Online monitoring
Daily sample of 50 sent summaries; checks 1-4 run on all, check 5 on 20 a week. Signals: technician
edit rate, customer replies asking "what does this mean?". Escape rate reviewed monthly by the PM.
```

**What the plan changed:** run against the test set, the cheaper model failed check 2 on 7 of 169
cases: it filled in "we'll be back Tuesday" from the technician's notes. Both models still score
4.3 on the old metric. The swap waits until a prompt fix passes the gate.
