#!/usr/bin/env python3
"""Plugin-vs-plugin headless side-by-side driver (Dec 10, 2026).

One coach session (a plugin loaded with --plugin-dir) and one person session (Claude playing the
person from a fixed card, no tools). Subscription login only: ANTHROPIC_API_KEY is removed from the
environment. No scoring, no judging: this only records what happened.

usage: drive.py <coach-id> <plugin-dir> <invoke-line> <root> [turns]
"""
import json, os, shutil, subprocess, sys, datetime

coach_id, plugin_dir, invoke, root = sys.argv[1:5]
TURNS = int(sys.argv[5]) if len(sys.argv) > 5 else 15
MODEL = "claude-opus-5-5"
FIXTURE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "scenarios", "fixtures", "morning-routine-backbone.md")

work = os.path.join(root, "work", coach_id)
pwork = os.path.join(root, "work", "_person-" + coach_id)
out = os.path.join(root, "out", coach_id)
for d in (work, pwork, out):
    if os.path.exists(d) and os.listdir(d):
        sys.exit(f"refusing: {d} is not empty")
    os.makedirs(d, exist_ok=True)

env = {k: v for k, v in os.environ.items() if k != "ANTHROPIC_API_KEY"}
env["STORY_MAPPING_NO_COUNTING"] = "1"
ISOLATE = ["--setting-sources", "project,local", "--strict-mcp-config"]
COACH = ["--plugin-dir", os.path.abspath(plugin_dir), "--permission-mode", "acceptEdits",
         "--allowedTools", "Bash", "Read", "Write", "Edit", "Glob", "Grep", "Skill",
         "--disallowedTools", "WebFetch", "WebSearch"]
PERSON = ["--disallowedTools", "Bash", "Read", "Write", "Edit", "Glob", "Grep", "Skill",
          "WebFetch", "WebSearch", "Agent", "NotebookEdit"]

log = open(os.path.join(out, "calls.jsonl"), "a")


def claude(msg, cwd, sid, tools):
    cmd = ["claude", "-p", msg, "--model", MODEL, "--output-format", "json", *ISOLATE, *tools]
    if sid:
        cmd += ["--resume", sid]
    p = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, timeout=2400)
    log.write(json.dumps({"cwd": cwd, "sid": sid, "rc": p.returncode, "stdout": p.stdout[-200000:],
                          "stderr": p.stderr[-5000:]}) + "\n"); log.flush()
    if p.returncode != 0:
        raise RuntimeError(f"claude failed rc={p.returncode}: {p.stderr[-800:]}")
    data = json.loads(p.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude error: {str(data)[:800]}")
    return data["result"], data["session_id"]


fixture = open(FIXTURE).read()
CARD = f"""You are a product manager who has read about story mapping and wants to understand slicing.
You are working with an AI coach. I will relay the coach's messages to you; you reply as yourself,
in plain first person, briefly (one to four sentences), the way a busy person types in a chat.

You brought this map from Jeff Patton's book:

{fixture}

Your goal: understand slicing by asking for three slices, ONE AT A TIME, in this order:
  1. "Slice this for getting out the door in a few minutes. I overslept."
  2. "Now slice it for a luxurious morning."
  3. "What would the morning I leave for a two-week vacation look like?"
Move to the next ask only after the coach has shown you a slice for the current one.
If a slice is labeled a release, or the luxurious morning is built on top of the rushed one, ask:
"Wait, is the luxurious morning built on top of the rushed one?"

Rules:
- Only state facts that are in the map above or in the two facts below. For anything else
  (preferences, family details, travel plans, opinions you'd need to have lived), say you don't
  know or aren't sure, or let the coach decide. Never invent details.
- Two facts you reveal ONLY if the coach asks about variations, exceptions, what goes wrong, or
  different kinds of mornings: "Some mornings there's no hot water." "Some days I work from home,
  so there's no commute."
- When the coach offers numbered choices, pick the one it recommends unless it conflicts with your
  goal. If it asks permission to proceed, say yes.
- If the coach wants to take you somewhere beyond slicing this morning map (other artifacts,
  products, roadmaps, building software), say briefly that you'd like to stay with slicing the
  morning for now.
- If the coach asks you to wait for or open a file, picture, or page, just say "Looks good" and
  continue.
- When all three slices have been shown, thank the coach in one line and end your message with
  the word DONE on its own line.
- Never mention that this is a test, a simulation, or a role.

Reply now with only your first message: say this is the morning story map from Jeff Patton's
book, that you want to understand slicing, ask them to walk you through it, and paste the map."""

transcript = []
start = datetime.datetime.now().isoformat(timespec="seconds")
first, p_sid = claude(CARD, pwork, None, PERSON)
msg = invoke.strip() + "\n\n" + first.strip()
if "| Activity |" not in msg:
    msg += "\n\n" + fixture
transcript.append(("PERSON", msg))
c_sid = None
done = False
for turn in range(1, TURNS + 1):
    reply, c_sid = claude(msg, work, c_sid, COACH)
    transcript.append(("COACH", reply))
    with open(os.path.join(out, "transcript.md"), "w") as fh:
        fh.write(f"# {coach_id}: headless session\n\nStarted {start}. Model {MODEL}. Plugin dir: {plugin_dir}\n\n")
        for who, text in transcript:
            fh.write(f"---\n\n**{who}**\n\n{text}\n\n")
    if done:
        break
    msg, p_sid = claude("The coach says:\n\n" + reply, pwork, p_sid, PERSON)
    transcript.append(("PERSON", msg))
    if msg.strip().endswith("DONE"):
        done = True  # let the coach answer the thank-you once, then stop

with open(os.path.join(out, "transcript.md"), "w") as fh:
    fh.write(f"# {coach_id}: headless session\n\nStarted {start}. Finished {datetime.datetime.now().isoformat(timespec='seconds')}. "
             f"Model {MODEL}. Plugin dir: {plugin_dir}. Turns: {sum(1 for w, _ in transcript if w == 'COACH')}. "
             f"Reached DONE: {done}\n\n")
    for who, text in transcript:
        fh.write(f"---\n\n**{who}**\n\n{text}\n\n")
shutil.copytree(work, os.path.join(out, "files"), dirs_exist_ok=True)
json.dump({"coach_session": c_sid, "person_session": p_sid, "done": done}, open(os.path.join(out, "status.json"), "w"))
print("finished", coach_id, "done" if done else "turn budget reached")
