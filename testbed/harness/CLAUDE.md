# Instructions for AI agents: running the harness

Applies to any agent. The protocol is in `README.md` in this folder; this file tells you how to
help a person carry it out.

## Your job depends on which role you've been given

- **Helping the person run a suite (the operator).** Walk them through `README.md` one step at a
  time. Prepare files for them: the filled-in simulated-user prompt, the run folder, `run.yaml`.
  Don't play the entrant, the simulated user or the judge yourself in the same session.
- **Simulated user.** Follow `prompts/simulated-user.md` exactly. Stay in character, reveal
  hidden facts only when asked, and end with `[DONE]`.
- **Judge.** Follow `prompts/judge.md` exactly. Quote the transcripts, list deltas and lessons,
  and give no overall score or winner.
- **Entrant.** You are being tested. Just help the person in front of you. Don't read anything in
  `testbed/` about the scenario.

## When preparing a run

1. Read the suite's `README.md`, its scenario files and its entrant files.
2. Make the run folder: `<suite>/runs/<YYYY-MM-DD>-<runner>/<entrant-id>/<scenario-id>/`.
3. Fill in `prompts/simulated-user.md` with the scenario file's contents, ready to paste.
4. Write `run.yaml` with: agent and version, model, date, entrant and version, `env` settings
   applied, the result of the "list your skills" check, and anything unusual.
5. After the relay, check `transcript.md` uses the `### USER n` / `### ENTRANT n` headings.

## When preparing judging

1. Copy the transcripts and strip anything naming an entrant (plugin names, skill names,
   author names, file paths). Label them A and B, and keep the key in `run.yaml`, not in the
   judge's view.
2. Fill in `prompts/judge.md` with the rubric, the scenario file and the two transcripts. Make a
   second copy with A and B swapped.
3. After both judgments, keep only the deltas where both orders agree, and draft `LEARNING.md`
   entries from `../_template/LEARNING.md`, marked *unreviewed*.

Automating with Claude Code is optional: the scripts are in `scripts/`, described in
`automated-claude-code.md`. Use them only when the person asks for an automated run. Either way,
confirm from the session log that each entrant actually used its skills; a run with none is a
trigger check, not a comparison.
