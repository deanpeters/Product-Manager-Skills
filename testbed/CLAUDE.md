# Instructions for every testbed lab

## Update, December 10, 2026 (Dean's decisions; these supersede conflicting rules below)

- **Unit of comparison:** plugin vs plugin first (Jeff's `story-mapping` against Dean's `storymap`),
  then skill vs skill. Not one skill against a whole plugin
- **Headless Claude Code runs are allowed when Dean chooses them**, with the subscription login (no API
  key, no `--bare`), the entrant's opt-outs set, and web tools blocked. An AI may play the person
  when Dean chooses it; say so, and never claim human learning from it
- **Lessons, not scores.** Write what each approach can teach and what neither does. No 0-3 ratings, no
  winner. Live sessions with a person remain the stronger evidence
- **Readouts belong in `readouts/` (tracked);** `runs/` stays git-ignored scratch
- First run under these rules: [`user-story-mapping/readouts/2026-12-10-plugin-vs-plugin/`](user-story-mapping/readouts/2026-12-10-plugin-vs-plugin/README.md)

These instructions apply to all agents and all frameworks, canvases, templates and methods in
`testbed/`. The product is learning: useful work, stronger strategic judgment and explanations a
Product Manager or Designer can adapt and teach. **Practical and pedagogic in equal measure.
ABC: Always Be Coaching.** Use the term **side-by-sides**. No overall winners or losers.

## Current scope and evidence

Dean has explicitly authorized four fresh subagents here for the Guided Chapter 5 side-by-sides,
with only their source input and allowed skills. Use `fork_turns=none`, separate source workspaces,
and the current inherited model; no Opus override, external Claude run, invented persona, API key,
author contact, publication or commit. The external CLI guard remains active. No more permission
questions are needed for this authorized work.

The root acts only as a source-bounded operator: answer from the supplied map and user request,
leave unknown facts unknown, and never invent approvals, preferences, sentiment or learner replies.
These are actual separate-context subagent trials with operator exchanges, not a human study or
native Claude plugin execution. Record both the fresh-context evidence and the limits of filesystem
isolation (instruction-enforced source boundaries are not an operating-system sandbox).

Earlier Morgan sessions and same-chat illustrative maps remain preserved history, not these guided
trials. Do not rewrite or relabel them. Keep each new trial's real questions, replies, materials used
and final output. The two Jeff trials must be separate, with no reused output between pairings.

## Read every skill within the library's teaching contract

Guided discovery is repo-wide, including component skills. Read
[Guided Context Capture](../docs/guided-context-capture.md), each skill's Input and Application,
its templates and agenda, and the [facilitation rulebook](../skills/workshop-facilitation/SKILL.md).
Link to the rulebook rather than copying a competing protocol. Use answers already supplied,
ask only about consequential gaps, expose assumptions, adapt recommendations and keep decisions
with the user. Having complete input should remove redundant questions, not remove reasoning.

A component guides one promised job. A workshop adds facilitation and helps bring in related
skills when appropriate. This library is strategy-first and composable: frame the problem and
outcome, consider alternatives and risks, then connect justified decisions to execution. Do not
reduce it to backlog production. A useful decision to defer, investigate or avoid building counts.
Read the skill inside its library; distinguish current instructions, maintainer intent and behavior.

## Choose and record the side-by-side type before a trial

Choose the type from the audience's job, the method's purpose and the question being explored.
Record the choice and its reason before running; do not silently switch to a faster mode.

| Type | Use when | Required boundary |
|---|---|---|
| Guided with Guided | Learning, discovery, strategic reasoning and facilitation matter | Both approaches get real opportunities to ask, recommend, show work and receive replies; record actual exchanges |
| Expert with Expert | The practitioner has context and wants efficient application | Define the complete starting context and what clarifications remain allowed; retain reasoning |
| Spitball with Spitball | Exploring possible directions under uncertainty | Label suggestions and assumptions; do not score imagined facts as discovered evidence |
| Declared hybrid | The job genuinely changes mode, such as context dump followed by guided discovery | Record entry mode, transition trigger and equivalent treatment on both sides |
| Cross-mode side-by-side | The research question is how modes affect the work | Treat mode as an explicit difference; do not attribute its effect solely to the skill |

“Expert” and “spitball” describe trial intent, not new configuration keys. Map them explicitly to
the supported behavior: context dump/known context, guided, or best guess as appropriate. Preserve
each approach's own language and interface. The user's in-session choice wins. For the current
story-mapping work, use **Guided with Guided**, supported by source context, not a one-shot draft.
An AI role-play of a learner cannot establish human learning or sentiment.

Also record the supporting-skill scope: isolated entry skill, entry with named support, or whole
package. Make comparable support available to both sides, respecting their different architectures.
List entry skills, helpers, templates and related skills; record availability, recommendation,
actual use, context passed and outputs produced. Do not strip a workshop of its library or force
unnecessary handoffs. Do not change the scope mid-trial without recording a deviation.

## Separate the sessions and show what actually happened

Use a fresh session for each trial. Give it only the agreed opening, source input and its own
allowed skill package. It must not see the other output, this lab's critique, answer keys or scoring
criteria. Record the actual runtime, model if verifiable, session IDs, mode, supplied context and
exchanges. Say whether skills were installed/invoked or their instructions were supplied manually.
User-facing labels must use the author's name and exact skill/package name, with a plain-language
explanation; avoid unexplained “informed,” “standalone” or similar shorthand.

A trial needs a real exchange record. Reading a file is not executing a skill. One assistant
writing multiple outputs in an already-exposed conversation is not separate execution. If input
already answers a question, record how the skill used it instead of inventing an intake exchange.
No fake approvals. Unanswered source questions remain unknown. Similar outputs do not prove a
cache hit or equivalent behavior; a caching claim needs execution/cache evidence.

## Required readout sequence

**Page 1, exactly one readable page, in this order:**
1. Define the concept being explored and why it matters.
2. Explain similarities and meaningful differentiations between the two named approaches.
3. Identify the target audience and their strategic, practical and learning outcomes/objectives.
4. Describe the common use case, each individual session, mode and supporting-skill scope.
5. Give high-level observations and context-specific advantages, tradeoffs and starting advice.

Keep **Choose by the job on your desk** as a compact context guide. Do not replace it with a
scoreboard of tactical features. Mark planned observations as pending when no trial occurred.

**Pages 2 and 3, or additional pages only for legibility:** show approach A's complete templated
output first, then approach B's complete templated output. For story mapping, show actual maps
with activities, tasks and outcome/release slices visibly organized. Do not substitute session
notes, a feature checklist or a scoring matrix. Missing outputs stay missing; no invented repairs.

**After the outputs:** put source inputs, session records, data, inferences, assumptions, limitations,
related-skill activity and detailed side-by-side scoring. This is where the clock-building detail
belongs. Use the [readout template](_template/READOUT.md). Verify the printed first-page boundary.

## Score to learn, across strategy, learning, facilitation and execution

Choose relevant dimensions before the trial and explain why they matter to the audience's job.
Cover strategic intent, alternatives and tradeoffs, assumptions and evidence, guided context
capture, explanation/transferable learning, decision ownership, artifact usefulness, and the bridge
from strategy to action. Do not equate ticket completeness with strategic value or down-score an
approach for correctly avoiding an irrelevant epic/story handoff.

For observed behavior use 0 = not demonstrated despite a clear opportunity, 1 = partial, 2 =
adequate for the agreed job, 3 = strong with specific evidence. Use **Not observed** when evidence
is absent and **Not applicable** when the situation offers no relevant opportunity; neither is 0.
Define any quantitative measure and denominator. Every rating needs a transcript/artifact reference,
reason, consequence and limitation. Instruction/documentation support is a separate assessment,
never an observed-performance score. Learning gains require human evidence; sentiment requires
actual responses. Do not invent either. Do not sum into an overall winner.

## Evidence and author boundaries

Preserve all old runs, readouts, learning logs, source snapshots and dated predictions. Use new
output directories and stop on errors. Do not fix entrants mid-trial. Never copy proprietary plugin
files into tracked source; keep local vendor copies ignored and unchanged. Apply entrant settings,
including usage-count opt-outs, and do not send telemetry or contact authors speculatively.

Cite public sources and identify reconstructions. Jeff is an interested potential reader, not an
agreed collaborator, participant or approval gate. Maintainer review precedes sharing. Relevant
entry points: [lab overview](README.md), [harness](harness/README.md),
[story-mapping suite](user-story-mapping/README.md), [new-suite template](_template/README.md).
