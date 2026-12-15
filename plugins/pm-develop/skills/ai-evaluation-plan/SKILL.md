---
name: ai-evaluation-plan
argument-hint: "[the AI feature, what it outputs, and who acts on that output]"
description: "Plan evals for an AI feature: find real failure modes, turn each into a pass/fail check, and gate releases on them. Use before shipping or changing a prompt, model, or retrieval setup."
intent: >-
  Turn "is the AI good enough to ship?" into a release gate the team agreed before anyone sees the
  scores. Starts from reading real outputs, turns each recurring failure into a binary check with a
  named type (code, calibrated judge, or human), builds a test set from routine traffic, known
  failures, and edge cases, marks which checks block a release, and keeps the gate honest with
  online monitoring and an escape-rate measure.
type: component
theme: ai-agents
best_for:
  - "Deciding whether an AI feature or a prompt, model, or retrieval change is ready to ship"
  - "Replacing a generic 1-5 quality score with checks that say what to fix"
  - "Deciding which checks code can do, which need an LLM judge, and which need a person"
  - "Auditing an eval dashboard that looks rigorous but never blocks a release"
scenarios:
  - "Our support-reply drafter scores 4.2 out of 5 on helpfulness. Can we ship the new prompt?"
  - "We want to swap the model behind our troubleshooting assistant. How do we know nothing broke?"
  - "Set up evals for an AI feature that summarizes service visits for customers"
  - "Our LLM judge says 94% of answers are good, but support keeps finding bad ones. What's wrong?"
estimated_time: "45-60 min"
---

# AI Evaluation Plan

## Purpose

Define **how the team will know an AI feature is good enough to ship, and stays that way**: the
failure modes that matter for this feature, one pass/fail check per failure mode, the type of each
check (code, calibrated LLM judge, or human), a versioned test set, which checks block a release and
which allow a written tolerance, and how production traffic keeps the test set current.

The governing sentence: **you can't evaluate what you haven't looked at.** Useful evals start from
reading real outputs, not from a list of quality words chosen in advance.

It fits after the feature is scoped and before the first prompt, model, or retrieval change ships.
[`launch-metrics`](https://github.com/deanpeters/Product-Manager-Skills/blob/main/skills/launch-metrics/SKILL.md) asks whether the launch is working for the business.
This skill asks whether the AI's outputs are right, every time the system changes.

## Input

**Works best with:** The AI feature, what it produces (a draft, an answer, a summary, an action),
and who acts on that output.

**Also useful:** A sample of real or pilot outputs (even twenty helps), complaints or incidents so
far, the rules the output must follow (policies, prices, permissions, formats), what is changing
(prompt, model, retrieval, tools), and who reviews quality today.

Anything supplied with the invocation itself (text after the skill name, a pasted context dump, or
an appended `ARGUMENTS:` line) counts as answers already given. Use it and skip whatever it covers;
don't re-ask.

**Arriving empty-handed? That works too.** The skill asks what the feature does, what a wrong output
costs, and what rules the output must follow, then walks you through an error-analysis session on
outputs you collect. It will not invent your failure modes or your thresholds.

**Example invocations:**
- `Eval plan for our job-summary drafter. It writes the visit summary a technician sends the customer. We're switching models next month.`
- `Audit this: we score answers 1-5 on helpfulness, relevance, and coherence with an LLM. Average is 4.3. Can we ship?`

---

## Key Concepts

### Error Analysis Comes First

**Error analysis** means a person reads a sample of real outputs (about 50 to 100) and writes a short
free-text note on anything wrong with each, with no rubric. Then the notes are grouped into
categories. Those categories are the **failure modes**, and they decide what gets measured.

Why first: a team that picks metrics before reading outputs measures what it imagined, not what
customers hit. "Helpfulness" never told anyone that the drafter quotes last year's refund policy.

Whoever knows the domain best does the reading. Often that's the PM.

### One Binary Check per Failure Mode

Each failure mode becomes a **check** with a pass/fail definition and a few examples of each
outcome. Binary on purpose:

- Two reviewers agree on "did it quote the current price, yes or no" far more often than on "rate
  accuracy 1 to 5."
- A failed check says what to fix. A score of 3.8 does not.
- Pass rates are easy to compare across versions.

### Three Kinds of Check, Cheapest First

| Kind | Use when | Strength | Watch out for |
|---|---|---|---|
| **Code** | The rule is mechanical: format, a number within a range, a link that resolves, a field present, a forbidden source not cited | Cheap, fast, never drifts | Only covers what can be written as a rule |
| **LLM judge** | Judgment is needed but the definition is clear: "does the answer address the question asked?" | Scales to every output | Must be **calibrated** against human labels before anyone trusts it |
| **Human** | Judgment is subtle or the stakes are high: tone with an upset customer, safety-critical advice | The ground truth | Slow; keep it to a sample |

Use code wherever the rule is mechanical. Promote a check from human to judge only after the judge
earns it.

### Calibrating an LLM Judge

A judge is a second model asked a pass/fail question about the first model's output. Before using
it, label 50 to 100 outputs by hand, run the judge on the same items, and report two numbers
separately:

- **Catch rate:** of the outputs a human failed, how many did the judge fail?
- **Good-pass rate:** of the outputs a human passed, how many did the judge pass?

One "agreement" number hides a judge that passes everything: if 90% of outputs are good, a judge
that always says pass agrees 90% of the time and catches nothing. Re-calibrate whenever the judge's
prompt or model changes.

### The Test Set Is a Product Artifact

A versioned set of inputs, each with the expected behavior, built from four slices:

| Slice | Why it's there |
|---|---|
| **Routine traffic** | Proves the common case still works |
| **Known failures** | Every failure found in error analysis |
| **Incidents** | Every production failure becomes a permanent regression case |
| **Edge and restricted cases** | Inputs where the right answer is to refuse, withhold, or escalate |

Every prompt, model, retrieval, or tool change runs against it before release.

### Critical Checks Block; Others Get a Written Tolerance

Not every failure costs the same. **Critical checks** cover harm that is hard to undo (wrong money,
a privacy leak, unsafe instructions) and allow zero regressions. Other checks get a tolerance
agreed in advance ("pass rate may not drop more than 2 points"). A gate that blocks everything
stops all improvement. A gate that blocks nothing is theater.

### Offline Gate, Online Monitoring

- **Offline:** the test set, run before each change ships.
- **Online:** the same checks on a daily sample of production outputs, plus **behavioral signals**:
  how much people edit the output, accept-without-edit rate, escalations after the output was used.

When online results disagree with offline results, the test set has gone stale. The disagreeing
cases go back into it.

### Evaluate the Path for Agents

When the AI takes actions with tools, a correct final answer can hide an unsafe path: the wrong
tool, a skipped approval, a blown budget. For agents, add **path checks** ("must call the approval
step before a refund above the limit") next to outcome checks.

### The Number That Shows the Gate Works

**Escape rate:** the share of production failures that the test set should have caught. Falling
means the gate is working. Rising means the test set no longer looks like real traffic.

### Facilitation Source of Truth

Use [`workshop-facilitation`](../workshop-facilitation/SKILL.md) as the interaction protocol when
running this conversationally.

**Default entry mode:** Guided · set in `pm-skills.config.yaml` (library-wide default or a per-skill override); the user's own choice in the session always wins. On the first turn, offer all three modes, then open in the default.

### Anti-Patterns (what this is NOT)
- **Not a generic quality score.** "Helpfulness 4.2/5" is a measurement of convenience, not of failure.
- **Not a vibe check.** Five people trying the feature on a Friday is a demo, not an eval.
- **Not a one-time launch test.** The gate runs on every change, for as long as the feature lives.
- **Not threshold-setting by AI.** The team sets tolerances and decides what is critical.
- **Not a replacement for launch metrics.** Outputs can pass every check while nobody uses the feature. See [`launch-metrics`](https://github.com/deanpeters/Product-Manager-Skills/blob/main/skills/launch-metrics/SKILL.md).

---

## Application

Use [`template.md`](template.md) for the scaffold.

**Output convention.** The artifact first: failure modes, checks, test set, gate rules, monitoring.
Commentary short, after. Tag every line `[FROM YOU]`, `[FROM ERROR ANALYSIS]`, or
`[AI-SUGGESTED, VALIDATE THIS]`. AI-suggested failure modes stay hypotheses until someone has seen
them in real outputs. Every tolerance and threshold without an owner's agreement stays
`[NEEDS OWNER]`.

**If the PM brings an existing eval setup, critique first.** Were failure modes found by reading
outputs? Are checks binary? Is each LLM judge calibrated, with catch rate reported separately? Does
the test set include incidents and restricted cases? Which checks block a release? Does anything run
on production traffic? Name gaps. Offer rewrites last.

### Step 1: Confirm Scope
What the feature produces, who acts on it, what a wrong output costs (money, safety, privacy, trust,
rework), what is about to change, and who decides whether it ships.

### Step 2: Run Error Analysis
Collect 50 to 100 real or pilot outputs. If none exist yet, generate realistic inputs, run them,
and label the outputs. Read each output and write a free-text note. Group the notes into five to
eight failure modes, with a count for each. **Do not skip this step to save time.** If the PM has no
outputs yet, the plan ends here with a collection task and the remaining steps as a draft.

### Step 3: Write the Checks
For each failure mode: a pass/fail definition, one example that passes, one that fails, and the
cheapest check kind that can judge it reliably. Mark each critical or tolerance-based.

### Step 4: Calibrate Any Judge
For each judge check: the labelled set, catch rate, good-pass rate, the minimum the team accepts,
and what happens below it (the check reverts to human scoring).

### Step 5: Build the Test Set
Fill the four slices. Record where each case came from and who labelled the expected behavior.
Version the set.

### Step 6: Set the Gate
Critical checks: zero regressions. Others: a tolerance with an owner. Name who can override a
failed gate, and how the override is recorded.

### Step 7: Plan Online Monitoring
The daily sample size, which checks run on it, the behavioral signals, how disagreements flow back
into the test set, and who reviews them weekly.

### Step 8: Hand Back the Decision
Short summary (supplied, inferred, unknown), then a numbered decision ladder, evidence-favored
first, labeled `(Recommended)`: run error analysis on the first 100 outputs; ship the code checks
now and hold the judge checks until calibrated; agree tolerances with the feature owner; add the
gate to the release process.

---

## Examples

See [`examples/sample.md`](examples/sample.md) (Fieldlight job-summary drafter, SaaS, a model swap)
and [`examples/sample-industrial.md`](examples/sample-industrial.md) (Northfield troubleshooting
assistant for field engineers, where a wrong answer is a safety issue).

---

## Common Pitfalls

### Pitfall 1: Metrics Before Reading
**Symptom:** The plan starts from "accuracy, relevance, helpfulness."
**Consequence:** Scores move without saying what to fix, and the real failures go unmeasured.
**Fix:** Read 50 to 100 outputs first. Let the failure modes name the checks.

### Pitfall 2: Likert Scales
**Symptom:** Every check is a 1-5 score.
**Consequence:** Reviewers drift apart, averages hide the failures, and nobody knows what "3.8" means.
**Fix:** One binary check per failure mode, with examples of pass and fail.

### Pitfall 3: Trusting an Uncalibrated Judge
**Symptom:** "Our LLM judge says 94% pass."
**Consequence:** Confident numbers that reflect the judge's blind spots, which is worse than no number because it looks rigorous.
**Fix:** Calibrate against human labels; report catch rate and good-pass rate separately.

### Pitfall 4: Using a Judge Where Code Would Do
**Symptom:** A model is asked whether the price in the answer matches the price list.
**Consequence:** Slow, costly, and occasionally wrong on a question with an exact answer.
**Fix:** If it can be a rule, make it code.

### Pitfall 5: A Test Set That Never Changes
**Symptom:** The same 200 cases for a year; the team tunes prompts until they all pass.
**Consequence:** The set stops resembling real traffic and failures escape to production.
**Fix:** Add every incident and every online/offline disagreement. Watch the escape rate.

### Pitfall 6: No Restricted Cases
**Symptom:** Every test case has a helpful answer.
**Consequence:** Nobody notices when the feature starts answering what it should refuse or withhold.
**Fix:** Keep a slice where the correct behavior is to refuse, withhold, or escalate.

### Pitfall 7: Every Check Blocks, or None Do
**Symptom:** Releases stall on cosmetic failures, or ship with known leaks.
**Consequence:** The team learns to ignore the gate.
**Fix:** Critical checks at zero tolerance; the rest with a written tolerance and owner.

### Pitfall 8: Grading Only the Final Answer of an Agent
**Symptom:** The agent's ticket ends "resolved," so the case passes.
**Consequence:** Unsafe paths (skipped approvals, wrong tools) ship unnoticed.
**Fix:** Add path checks for every action with a cost.

### Pitfall 9: Reading Edit Rate as Quality
**Symptom:** "Edits fell 30%, so outputs improved."
**Consequence:** It may mean reviewers stopped reading, not that outputs got better.
**Fix:** Pair behavioral signals with sampled checks; never use them alone.

---

## References

### Skill Files
- [`template.md`](template.md): failure modes, checks, judge calibration, test set, gate, monitoring
- [`examples/sample.md`](examples/sample.md), [`examples/sample-industrial.md`](examples/sample-industrial.md)

### Related Skills
- [`context-engineering-advisor`](../context-engineering-advisor/SKILL.md): upstream; many failure modes trace back to what the model was given
- [`agent-orchestration-advisor`](../agent-orchestration-advisor/SKILL.md): when the feature is an agent, its design decides which path checks exist
- [`launch-metrics`](https://github.com/deanpeters/Product-Manager-Skills/blob/main/skills/launch-metrics/SKILL.md): downstream; whether the launch works for customers and the business
- [`release-readiness`](../release-readiness/SKILL.md): where the eval gate sits in the release process
- [`workshop-facilitation`](../workshop-facilitation/SKILL.md): interaction protocol

### External Frameworks
- **Error analysis and binary evals:** Hamel Husain and Shreya Shankar, their writing and course material on AI evals (hamel.dev).
- **Judge calibration:** Shreya Shankar et al., "Who Validates the Validators? Aligning LLM-Assisted Evaluation of LLM Outputs with Human Preferences" (UIST 2024).
- **Behavioral testing:** Marco Tulio Ribeiro et al., "Beyond Accuracy: Behavioral Testing of NLP Models with CheckList" (ACL 2020).

### Provenance
Distilled from practitioner experience planning evaluations for AI features.
