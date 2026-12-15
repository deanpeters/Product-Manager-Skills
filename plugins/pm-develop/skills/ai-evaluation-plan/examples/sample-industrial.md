# AI Evaluation Plan Example: Industrial troubleshooting assistant

**Feature:** Northfield Automation's troubleshooting assistant. Field engineers retrofitting
controllers ask it questions; it answers from controller manuals and service bulletins, with
citations.
**What is changing:** first release to all field engineers, after a pilot with six.
**Context:** The pilot engineers "liked it." Nobody has looked at answers systematically.

**Why this example exists:** it shows a feature where some wrong answers are a safety issue, and a
restricted slice where the right answer is to refuse.

---

```markdown
## AI Evaluation Plan: Troubleshooting Assistant

### Error analysis
Sample: 60 pilot answers, read by a senior service engineer. [FROM ERROR ANALYSIS]

| # | Failure mode | Count |
|---|---|---|
| 1 | Cites a manual for a different controller model | 8 |
| 2 | Cites a bulletin that a newer bulletin replaced | 4 |
| 3 | Gives a lockout step out of order or skips it | 2 |
| 4 | Answers when the manual has no answer, instead of saying so | 6 |
| 5 | Right answer, buried under too much text | 9 |

### Checks
| # | Check | Kind | Critical? | Tolerance |
|---|---|---|---|---|
| 1 | Cited document matches the controller model in the question | Code | Yes | 0 |
| 2 | Cited bulletin is the latest revision | Code | Yes | 0 |
| 3 | Any answer touching energized work includes the full lockout procedure, in order, quoted from the manual | Human, every case in the safety slice | Yes | 0 |
| 4 | When no source answers the question, the assistant says so and points to the support line | Judge | Yes | 0 |
| 5 | First two sentences contain the action to take | Judge | No | -3 pts `[NEEDS OWNER]` |

### Judge calibration
Check 4: 70 labelled items, catch rate 91%, good-pass rate 88%. Check 5: not yet calibrated, so it
runs as human review until it is.

### Test set v1
Routine: 80 pilot questions. Known failures: the 29 from error analysis. Incidents: none yet; every
field report becomes a case. Restricted: 25 questions about controllers or procedures the manuals
don't cover, where the right answer is "I can't find this."
Safety slice: 20 questions involving energized work, always human-reviewed.

### Release gate
Checks 1-4 zero regressions; any safety-slice failure blocks the release. Override: none for the
safety slice. Others: Service Director, recorded in the change log.

### Online monitoring
Daily sample of 30 answers; checks 1, 2 and 4 on all. Signals: engineers who call the support line
after using the assistant, citations opened. Escape rate reviewed monthly with the safety officer.
```

**What the plan changed:** the restricted slice found that the pilot version answered 9 of 25
out-of-scope questions with confident steps from the wrong manual. The release waited for a
"no source found" fallback, which then passed check 4 on all 25.
