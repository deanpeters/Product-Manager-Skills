# AI Evaluation Plan Template

Every failure mode comes from reading real outputs, or is tagged `[AI-SUGGESTED, VALIDATE THIS]`.
Every tolerance without an owner's agreement stays `[NEEDS OWNER]`. Quality checks at the bottom.

---

## 1. Scope
**Feature:** [what it produces] · **Who acts on the output:** [role]
**What a wrong output costs:** [money / safety / privacy / trust / rework]
**What is changing:** [prompt / model / retrieval / tools / first release] · **Ship decider:** [name]

## 2. Error analysis

**Sample:** [n outputs, where from, dates] · **Read by:** [name]

| # | Failure mode | Count in sample | Example (short) | Tag |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |

## 3. Checks (one per failure mode)

| # | Check (pass/fail definition) | Kind (code / judge / human) | Critical? | Tolerance | Pass example | Fail example |
|---|---|---|---|---|---|---|
| 1 | | | | | | |

## 4. Judge calibration (one row per judge check)

| Check | Labelled items | Catch rate | Good-pass rate | Minimum accepted | Below minimum, then |
|---|---|---|---|---|---|

## 5. Test set (version: [vX, date])

| Slice | Cases | Source | Labelled by |
|---|---|---|---|
| Routine traffic | | | |
| Known failures | | | |
| Incidents | | | |
| Edge and restricted cases | | | |

## 6. Release gate
- **Critical checks (zero regressions):** [list]
- **Tolerance checks:** [check: allowed drop, owner]
- **Who can override a failed gate, and where it is recorded:** [name, place]

## 7. Online monitoring
- **Daily sample:** [size] · **Checks run on it:** [list]
- **Behavioral signals:** [edit rate, accept-without-edit, escalations after use]
- **When online and offline disagree:** [who adds the cases, how fast]
- **Escape rate:** [definition, reviewed by, how often]

## 8. Path checks (agents only)
| Action | Must happen first | Must never happen |
|---|---|---|

---

## Quality checks
- [ ] Failure modes came from reading at least 50 outputs, with counts
- [ ] Every check is pass/fail, with a pass and a fail example
- [ ] Code is used wherever the rule is mechanical
- [ ] Every judge is calibrated, with catch rate and good-pass rate reported separately
- [ ] The test set has a restricted slice where the right answer is to refuse, withhold, or escalate
- [ ] Critical checks are named and allow zero regressions
- [ ] Every tolerance has an owner
- [ ] Something runs on production traffic, and disagreements feed the test set
