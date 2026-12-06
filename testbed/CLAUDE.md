# Instructions for AI agents working in testbed/

These instructions apply to any AI agent, not only Claude. If your agent reads `AGENTS.md`
instead, point it at this file.

## What this folder is

The testbed puts two or more AI packagings of the same product framework side by side (story
mapping, canvases, templates) to find where they differ and what each difference teaches. It is
run, where possible, with the people who created the framework. Read `README.md` first.

## Rules you must follow

1. **Never declare a winner.** Don't rank entrants, total their scores or write "versus"
   comparisons. Report differences (deltas) and what each side can learn from them.
2. **Keep the roles apart.** The entrant session sees only a scenario's `opening` and
   `opening_file`. It must never see the scenario file, `answer-keys/`, `hidden_facts`, `traps`,
   the rubric or another entrant's transcript. If you are the entrant, don't open those files.
3. **Never copy an entrant into this repo.** Entrants are loaded from where their authors publish
   them, into git-ignored `vendor/` folders, under their own licenses.
4. **Respect each entrant.** Apply the `env` settings in its entrant file (for example, switching
   off usage counting). Don't modify its files.
5. **Don't edit predictions after a run.** They are dated on purpose.
6. **Don't fix an entrant mid-run.** A change made between runs means the earlier runs no longer
   describe the same thing. Record the change and start a new run.
7. **Nothing is published unreviewed.** Learning logs stay marked *unreviewed* until the
   framework's originator and the entrants' authors have read them.
8. **Cite public material only**, by name and link. Copy no book text beyond a short quote. Use no
   client material.
9. **No API keys required.** The protocol runs on your agent's normal login. Don't set up a paid
   key on the user's behalf.

## Where to go next

- To run a suite: open that suite's `CLAUDE.md` (for example `user-story-mapping/CLAUDE.md`).
- To understand the run protocol: `harness/CLAUDE.md`.
- To start a new suite: `_template/CLAUDE.md`.
