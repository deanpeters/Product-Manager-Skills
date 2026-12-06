# Harness: how to run a suite

You can run any suite with **any AI agent you already use**, such as Claude Code, Claude Desktop,
Codex, Cursor or Gemini. You don't need a script or an API key, just your agent's normal login and
three fresh chat sessions.

## The three roles

Each scenario is a conversation between an **entrant** (the skills being tested) and a
**simulated user**. A third session, the **judge**, scores the result afterward. Keep the three in
separate, fresh sessions so none of them sees what it shouldn't.

| Role | Session | Sees | Never sees |
|---|---|---|---|
| **Entrant** | Your agent with only the entrant's skills loaded | The scenario's `opening` and its `opening_file`, then the simulated user's replies | The scenario file, answer keys, hidden facts, traps, the rubric |
| **Simulated user** | Any agent or chat, with no skills loaded | [`prompts/simulated-user.md`](prompts/simulated-user.md) filled in with the scenario file, then the entrant's replies | The rubric, answer keys, other entrants' transcripts |
| **Judge** | Any agent or chat, with no skills loaded | [`prompts/judge.md`](prompts/judge.md), the suite's rubric, the scenario file, its answer key, and the transcripts | Which entrant produced which transcript (strip names first) |

## Run one scenario by hand

1. **Load the entrant, and only the entrant.** The entrant file says how. Start a fresh session in
   an empty working folder and ask: *"List the skills you have available."* If anything outside
   the entrant shows up, switch it off before going on. Apply the entrant file's `env` settings.
2. **Start the simulated user.** In a second fresh session, paste `prompts/simulated-user.md` with
   the scenario file filled in where it says.
3. **Open the conversation.** Paste the scenario's `opening` (plus the `opening_file`'s contents,
   if it has one) into the entrant session.
4. **Relay.** Copy each entrant reply to the simulated user, and each simulated-user reply back to
   the entrant, unchanged. Stop when the simulated user says `[DONE]` or the `turn_budget` is
   reached.
5. **Check the entrant used its skills.** Ask your agent which skills it invoked, or check its
   session log. A run where no skill was used tested the model, not the entrant: record it as a
   trigger check and rerun with a neutral invocation that's identical for every entrant (for
   example, "Please use your story mapping skills for this."). Record which you used in
   `run.yaml`.
6. **Save the transcript** in the format below, plus any file the entrant created.
7. **Ask the exit quiz** if the scenario has one: paste its questions into the simulated-user
   session and save the answers with the transcript.

Then do the same scenario with the next entrant. Use the **same model** for every entrant in a run,
and note which one it was.

## Save it like this

```
<suite>/runs/<YYYY-MM-DD>-<runner>/<entrant-id>/<scenario-id>/
  transcript.md      the conversation, in the format below
  files/             anything the entrant created (maps, boards, exports)
  run.yaml           agent, model, date, settings applied, anything unusual
```

`runs/` is git-ignored: transcripts stay on your machine unless you choose to share them.

`transcript.md` uses one heading per turn, so a script or a judge can count turns:

```markdown
### USER 1
<the opening>

### ENTRANT 1
<the entrant's reply>

### USER 2
...
```

## Judge

When every entrant has run the scenario:

1. Copy the transcripts and remove anything that names an entrant (plugin names, skill names,
   "the Jeff Patton way", file paths). Label them **A** and **B**.
2. In a fresh session, paste [`prompts/judge.md`](prompts/judge.md), the suite's `rubric.md`, the
   scenario file and the two transcripts.
3. Judge again with A and B swapped. Keep only the criteria where both orders agree.
4. Turn each difference into a learning log entry (the suite's `LEARNING.md`, from
   [`../_template/LEARNING.md`](../_template/LEARNING.md)). Mark it *unreviewed* until the
   framework's originator and the entrants' authors have read it.

## Automating it

[`automated-claude-code.md`](automated-claude-code.md) describes the optional scripts in
[`scripts/`](scripts/) that drive the same three roles headlessly in Claude Code. They are
experimental (first used Dec 6, 2026). The by-hand protocol above stays the reference, so anyone
can reproduce a run with any agent.
