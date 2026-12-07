# Side-by-side execution safeguards

The [lab contract](../CLAUDE.md) defines mode selection, supporting-skill scope, individual sessions,
strategy/learning/facilitation/execution evidence and the readout order. Choose and record mode and
scope before every trial. For Chapter 5 the choice is Guided with Guided in ChatGPT. Dean has
already authorized the work without more confirmation; the previous Opus request was superseded.

The old Claude CLI scripts are not the requested ChatGPT execution route and remain blocked by
`RUNS_PAUSED_FOR_REVIEW`. Local fixture checks are allowed. These safeguards do not themselves
provide fresh ChatGPT sessions or a valid guided exchange. Do not treat them as a new testing
framework or silently switch runtime. If fresh sessions cannot be started, leave trials pending.

Readouts: page 1 concept, similarities/differences, audience outcomes, use case/individual sessions,
high-level observations; then each approach's templated output on its own page; then source data,
inferences, assumptions and detailed side-by-side scoring. Do not substitute another illustration
for missing session outputs. Use [the template](../_template/READOUT.md).

## What these scripts can establish

The existing scripts relay messages and save evidence. They cannot establish human learning,
framework-author approval, or whether a side-by-side fulfills its brief.

- `run_scenario.py` relays a scenario between a coach and a simulated user. The simulated user
  now receives only its role, opening, hidden facts, traps, stopping condition and turn budget;
  it does not receive the answer key or rubric. Scenarios explicitly marked as having invented,
  unapproved personas are refused. Both current canon-1 and canon-2 YAML files carry that warning;
  they remain unchanged for review.
- `run_session.py` is the historical synthetic learner rehearsal runner. It is not the requested
  canon-2 exercise. A supplied learner card can script reactions, so those reactions are not
  independent evidence about usability or learning. Do not reuse Morgan as an approved brief.
- `judge.py` retains the earlier scored judging implementation for audit. It is paused and is
  not the current side-by-side method. Lifting the general hold would not approve this method.
- `observe.py` drafts observations from supplied records. It is paused too. Its interpretation
  requires review; it is not a person who attended a session.
- `make_readouts_2026-12-06.py` is retired and exits without writing. Its hardcoded report content
  remains in the source for audit. Existing HTML and PDF reports are preserved, not regenerated.
- `render_readout.sh` renders a supplied Markdown readout. It refuses to overwrite an existing
  output, including a symlink, and leaves renderer errors visible. Rendering does not validate content.

## Evidence is kept, never replaced

Choose new run and working directories. Existing directories are refused, including empty ones
and symlinks. The runners no longer delete a directory before starting. Output files are created
exclusively; rerunning a script is not a way to update old evidence. Work folders must be outside
repositories. The scripts do not sandbox the coach's Bash access; directory checks are not a
filesystem security boundary.

Each model attempt saves its request, raw stdout, raw stderr and return code under a new `calls/`
subdirectory (judging and observation use their own call folders). Timeout output is saved when
available. These requests contain scenario text: keep them private along with transcripts.
Process failures, API error responses, malformed/empty JSON results and missing session IDs stop
execution. There are no automatic retries. A resumed conversation must return the same session ID.

Relay runners create `status.json` as `incomplete` before starting. If interrupted or failed, the
raw attempt records remain and the status stays incomplete. Successful relay execution records
`completed` or `turn_limit`; neither is a validated side-by-side. Files created by a coach remain in
its work folder on failure; completed relays also copy them into the run's `files/` folder.

## Read the metadata literally

- `requested_model` records the command-line choice. `models_in_session_log` records model IDs
  observed in the coach's local session log, if found. Report the distinction.
- `expected_skills`, `skills_used` and `missing_expected_skills` distinguish the intended skill
  from any skill invocation. A missing log or missing expected invocation causes a nonzero exit
  after the evidence is saved. Invocation does not prove successful application of a framework.
- `comparison_review` remains unreviewed. There is no automatic `valid: true` flag.
- Isolation records the supplied flags and says the runner did not perform a probe. It does not
  repeat an old probe's date as a fresh assurance. Any future claim of isolation needs a saved,
  contemporaneous inventory of available skills, plugins, instructions and tools.

The historical `run.json` and `run.yaml` files still contain their original fields and claims.
They have not been rewritten to match the new schema.

## What to record before a trial

Guided discovery is a repo-wide expectation, not a feature reserved for the interactive type.
Use [Guided Context Capture](../../docs/guided-context-capture.md) and the
[lab teaching contract](../CLAUDE.md#read-every-skill-within-the-librarys-teaching-contract).
Compare the guidance appropriate to each skill's purpose. Read templates and workshop agendas,
agree which supporting skills will be available, and distinguish availability, recommendation,
invocation and produced work. The setup must not silently remove a workshop's library context.

Use the [story-mapping brief](../user-story-mapping/README.md) and
[lab rules](../CLAUDE.md). Agree the source situation, input, outcome requests, exact skills,
model and visible deliverables. Do not substitute an invented persona or another exercise. Record modes and support before execution.

For each side-by-side, save the exact opening and supplied input. Keep answer keys and review
notes away from the coach. Show each approach's actual templated output on its own page after the concept/audience/use-case
brief. Put inputs, detailed evidence, assumptions and side-by-side scoring after both outputs.
Cite turns/artifacts for scores across strategy, learning, facilitation and execution. Distinguish
recommended support from actual use; do not invent human confidence or sentiment.
Jeff's participation is not required or presumed. Nothing is shared without Dean's review.

Builder reference: [`automated-claude-code.md`](automated-claude-code.md). It documents script
arguments for a later authorized run, not an instruction to start one now.

## Verify the fixes locally

From the repository root, run this standard-library check. All model execution is mocked;
fixtures use temporary directories. It does not start a side-by-side or change old evidence.

```bash
PYTHONDONTWRITEBYTECODE=1 python3 testbed/harness/scripts/check_safeguards.py
```

The checks cover the review hold, error responses, missing/empty results, timeouts, no retries,
directory/file collisions, the retired report generator, expected skill evidence, observed model
IDs and keeping answer keys out of simulated-user prompts. Live CLI behavior remains untested
under the hold.
