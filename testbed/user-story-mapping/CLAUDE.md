# User story mapping: side-by-side instructions

## Update, December 10, 2026 (Dean's decisions; these supersede conflicting rules below)

- **Unit of comparison:** plugin vs plugin first (Jeff's `story-mapping` against Dean's `storymap`),
  then skill vs skill. Not one skill against a whole plugin
- **Headless Claude Code runs are allowed when Dean chooses them**, with the subscription login (no API
  key, no `--bare`), the entrant's opt-outs set, and web tools blocked. An AI may play the person
  when Dean chooses it; say so, and never claim human learning from it
- **Lessons, not scores.** Write what each approach can teach and what neither does. No 0-3 ratings, no
  winner. Live sessions with a person remain the stronger evidence
- **Readouts belong in `readouts/` (tracked);** `runs/` stays git-ignored scratch
- First run under these rules: [`user-story-mapping/readouts/2026-12-10-plugin-vs-plugin/`](readouts/2026-12-10-plugin-vs-plugin/README.md)

Read the [lab contract](../CLAUDE.md), [suite brief](README.md),
[Guided Context Capture](../../docs/guided-context-capture.md) and [harness safeguards](../harness/README.md).

## Recorded trial choices

- **Question:** how does each approach help a Product Manager or Designer understand and apply
  outcome-based slicing, make strategic tradeoffs, and decide useful next work?
- **Pairings:** Jeff Patton's `story-mapping-guide` within his local 17-skill plugin alongside
  Dean's `user-story-mapping`; then a fresh Jeff session alongside `user-story-mapping-workshop`.
  Do not reuse one Jeff session across the pairings when reporting independent trials.
- **Mode:** Guided with Guided. Supply the existing source map as context; let each approach
  discover consequential unknowns, explain choices, propose options and receive actual replies.
  Do not replace it with a one-shot instruction review or invent participant confirmations.
- **Scope:** Jeff's guide plus its package support; each Dean entry plus named supporting skills
  and templates: `workshop-facilitation`, `proto-persona`, `jobs-to-be-done`, `problem-statement`,
  `epic-hypothesis`, `user-story`, `user-story-splitting`, `epic-breakdown-advisor`. Read the
  workshop agenda/template too. These are available as needed, not a forced sequence.
- **Runtime:** four fresh subagents in the current app, explicitly authorized by Dean, with
  `fork_turns=none` and separate source workspaces. No Opus/Claude or API-key substitution.
  Record task identities and how instructions are supplied. The root is a source-bounded operator,
  not a fictional learner. No native plugin or human-learning claim is justified.
- **Use case:** Dean's reconstruction of the chapter 5 morning routine, with three outcomes:
  out the door in a few minutes, luxurious morning, leave for a two-week vacation.
- **Actor:** the unnamed person in the source morning map; no invented persona or software project.
  Unspecified preferences/departure arrangements stay unknown. Do not fabricate replies.

## What the exercise can teach

This is a Now Map with alternative outcomes, not cumulative releases. Preserve meaningful empty
activities and consider thinning/replacing tasks. Explain goals, alternatives, tradeoffs and
uncertainty. Luxury/vacation task selections are proposed work, not completed answers in the book.
Separate the reader's goal (choosing/learning a method) from the mapped person's morning goal.

Dean's skills are strategy-first and composable. Both component and workshop guide discovery.
A workshop can call on other methods as needed. A substantial proposed product change may use
`epic-hypothesis`; selected delivery work may use `user-story`; oversized work may use splitting
or epic breakdown. The morning map itself supplies no software initiative. A justified deferral
is appropriate; do not count it as a failed handoff. Record available, recommended, actually used,
context passed and outputs. Do not claim the current workshop explicitly prescribes epic framing:
its main file and supporting template express the intended connections unevenly.

## Evidence and readout

Use four individual fresh sessions for the two pairings. They must not see answer keys, the other
output or this lab's critique. Keep raw inputs, exchanges and outputs. If fresh sessions cannot be
started, state that fact and leave trials pending. Do not create another set of authored maps.

Use the [readout template](../_template/READOUT.md): page 1 concept, similarities/differences,
audience outcomes/objectives, use case and individual sessions, high-level observations and
Choose by the job on your desk. Then the first approach's actual map on its own page, followed by
the second approach's actual map on its own page. Further details and side-by-side scoring across
strategy, learning, facilitation and execution come after both outputs. Use the [active criteria](rubric.md).

Earlier Morgan runs, same-chat illustrations and v2 instruction reviews are not these guided
trials. Preserve all evidence, dated predictions and vendor files. The external CLI guard remains
active. No more approval questions are required for authorized work, but authorization is not
proof that a session ran. No author contact, publication or commits are authorized.
