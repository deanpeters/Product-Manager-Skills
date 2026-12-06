# Automated runs with Claude Code (optional)

The [by-hand protocol](README.md) works with any agent. This page describes the optional scripts in
[`scripts/`](scripts/) that drive the same three roles headlessly in Claude Code. They are
experimental: first used for the Dec 6, 2026 canon-2 shakedown.

```bash
# one entrant, one scenario (needs PyYAML); optional neutral invocation prefix
TESTBED_INVOKE="Please use your story mapping skills for this." \
python3 scripts/run_scenario.py <suite dir> <scenario-id> <entrant-id> <empty work dir outside any repo> <suite dir>/runs/<date>-<label>

# blind, order-swapped judging of two entrants' transcripts
python3 scripts/judge.py <suite dir> <runs folder> <scenario-id> <entrant-a> <entrant-b> <empty work dir>
```

`run_scenario.py` records which skills and tools the entrant used (from Claude Code's session log)
and marks a run with no skill use as invalid. Both scripts default to Claude Sonnet 5.5; pass a
model id as the last argument to change it.

## Why not `claude plugin eval` alone

`claude plugin eval` (Claude Code 2.1.269+) runs one prompt per case with no user turns in between.
Story mapping entrants hold conversations, so it can't run the main study. We use it only for **single-turn
checks** (does the right skill trigger from a natural request; does the first reply play back a
pasted document before asking anything).

## The main driver: headless multi-turn

For each (entrant, scenario, trial):

1. Make a fresh temp working directory and HOME.
2. Start: `claude -p "<opening>" --plugin-dir <entrant folder> --output-format json`, and keep the
   `session_id`. **No API key.** Runs use your normal Claude Code login, so `--bare` (which
   requires `ANTHROPIC_API_KEY`) is out. Isolation from your own skills, plugins, CLAUDE.md,
   hooks and memory must come another way. **Verified Dec 6, 2026 (Claude Code 2.1.337):** run
   from an empty folder *outside* any repo (so no project CLAUDE.md is found), with
   `--setting-sources project,local --strict-mcp-config`. That skipped user-enabled plugins,
   personal skills in `~/.claude/skills`, MCP servers and user CLAUDE.md. Only the entrant's
   skills (from `--plugin-dir`, or copied into the folder's `.claude/skills/`) plus Claude Code's
   built-in skills loaded, and the built-ins were identical for every entrant. Re-run the probe
   (ask the session to list its skills, plugins, MCP servers and instructions) on any new
   machine or Claude Code version.
3. Pass the agent's reply to the **simulated user** (a separate `claude -p` call, same login, with the scenario's
   persona, hidden facts and traps), get its answer.
4. Continue: `claude -p "<answer>" --resume <session_id> ...`. Repeat until `stop_when` or
   `turn_budget`.
5. Save the transcript (stream-json) and every file the agent wrote to `<suite>/runs/`.

Same model for every entrant, set explicitly. Three trials per (entrant, scenario); one to shake out the harness.

## Entrant folders

- **Plugins** (e.g. Jeff Patton's): unpacked to `<suite>/vendor/` (git-ignored), used as is.
- **Standalone skills** (e.g. this repo's): a generated folder with its own `.claude-plugin/plugin.json` and a `skills/`
  directory holding copies of only that entrant's skills. This repo's root can't be used: it
  would load all 95 skills.

## Rules every run follows

- Each entrant file's `env` settings (for Jeff's plugin, `STORY_MAPPING_NO_COUNTING=1`). Because the driver sets it directly (not
  through `claude plugin eval`), the exact name reaches the plugin.
- **WebFetch and WebSearch disallowed.** Jeff's counting script hands back a web address when it
  can't reach his sheet and permits Claude to fetch it; with counting off it shouldn't, but this
  closes the gap. It also keeps "do a little research" from making runs non-repeatable. (This
  costs the Patton plugin its quick research step; noted in the coverage table.)
- Bash and Write allowed inside the temp directory: the Patton plugin renders its evidence board with Python.
- Jeff's update check reads a version file from GitHub with no opt-out. It sends nothing about the
  user; we accept it.

## Known fairness costs (report them, don't hide them)

- **No buttons headless.** Jeff's plugin asks simple questions with the question tool; headless it
  falls back to listing choices inline, as its own rules say to. The PM Skills entrants have the same fallback.
- **The simulated user takes the obvious path.** If offered a menu (Jeff's opening offers learn /
  tour / dive in / start in the middle), it picks "dive in with my own idea", except in canon-2,
  where it picks "learn a bit first".
- **No evidence board judged visually.** The judge reads the map file and transcript. The Patton plugin’s
  visual board is listed in the coverage table instead.

## Judge

The entrant sees only a scenario's `opening` and `opening_file`. Everything in `answer-keys/`,
and each scenario's `answer_key`, `hidden_facts` and `traps`, goes to the simulated user or the
judge, never to the entrant.


Strip entrant-identifying text (plugin names, "Jeff Patton's way", skill names, file paths) from
transcripts and artifacts. Judge each pair in both orders with two judge models; a criterion counts
only when both orders agree. Mechanical criteria (hidden facts found, traps caught, turns, re-asks, user words) are scored
by script first.
