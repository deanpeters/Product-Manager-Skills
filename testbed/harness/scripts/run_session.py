#!/usr/bin/env python3
"""Rehearse a coaching session headlessly in Claude Code: an AI learner (playing a learner card)
works with one coach (a skill or plugin), keeps a private diary, then does a teach-back.
A rehearsal for real sessions with people, not evidence of learning. No API key: uses the
normal Claude Code login.

Usage:
  run_session.py --suite <suite dir> --card <learner card .md> --coach-id <name>
                 (--plugin <plugin dir> | --skills a,b) --invoke "<first line>"
                 --opening "<learner's first words>" --work <empty dir outside any repo>
                 --out <output dir> --expected-skills <skill-name> [--model claude-opus-5-5] [--turns 20] [--env K=V ...]
"""
import argparse, datetime, json, os, shutil
from run_support import (require_review, check_id, check_work_directory, reserve_directories,
                         checked_claude, skill_evidence, write_new, teach_back_questions)

require_review()

ap = argparse.ArgumentParser()
ap.add_argument("--suite", required=True); ap.add_argument("--card", required=True)
ap.add_argument("--coach-id", required=True); ap.add_argument("--plugin"); ap.add_argument("--skills")
ap.add_argument("--invoke", default=""); ap.add_argument("--opening", required=True)
ap.add_argument("--work", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--model", default="claude-opus-5-5"); ap.add_argument("--turns", type=int, default=20)
ap.add_argument("--env", nargs="*", default=[])
ap.add_argument("--expected-skills", nargs="+", required=True, help="Skill names whose invocation must be checked")
a = ap.parse_args()
check_id(a.coach_id)
for sk in (a.skills.split(",") if a.skills else []):
    check_id(sk)
if bool(a.plugin) == bool(a.skills):
    ap.error("Choose exactly one of --plugin or --skills")
if a.turns < 1:
    ap.error("--turns must be positive")

card = open(a.card).read()
questions = teach_back_questions(card)  # Fail before creating folders or making calls.

REPO = os.path.abspath(os.path.join(a.suite, "..", ".."))
ISOLATE = ["--setting-sources", "project,local", "--strict-mcp-config"]
work = os.path.join(a.work, a.coach_id); learner_dir = os.path.join(a.work, "_learner", a.coach_id)
out = os.path.join(a.out, a.coach_id)
for d in (work, learner_dir):
    check_work_directory(d)
reserve_directories((work, learner_dir, out))
write_new(os.path.join(out, "status.json"), json.dumps({"execution_status": "incomplete", "comparison_review": "not reviewed"}))
coach_args = []
if a.plugin:
    coach_args = ["--plugin-dir", os.path.abspath(a.plugin)]
for sk in (a.skills.split(",") if a.skills else []):
    shutil.copytree(os.path.join(REPO, "skills", sk), os.path.join(work, ".claude", "skills", sk))
env = dict(os.environ); env.update(dict(kv.split("=", 1) for kv in a.env))

COACH_TOOLS = ["--allowedTools", "Bash", "Read", "Write", "Edit", "Glob", "Grep", "Skill",
               "--disallowedTools", "WebFetch", "WebSearch"]
LEARNER_TOOLS = ["--disallowedTools", "Bash", "Read", "Write", "Edit", "Glob", "Grep", "Skill",
                 "WebFetch", "WebSearch", "Agent"]

def claude(msg, cwd, sid, tools):
    cmd = ["claude", "-p", msg, "--model", a.model, "--output-format", "json", *ISOLATE, *tools]
    if sid: cmd += ["--resume", sid]
    data = checked_claude(cmd, cwd, env, os.path.join(out, "calls", str(claude.calls)), 1800)
    claude.calls += 1
    if sid and data["session_id"] != sid:
        raise RuntimeError("Claude changed session ID during resume; evidence preserved, run stopped")
    return data["result"], data["session_id"]

claude.calls = 1

learner_brief = (
    "You are playing the learner described in the card below, in a rehearsal of a coaching "
    "session. I'll relay the coach's messages to you. Stay in character: write as that person "
    "would, follow the card's 'How to play it' and diary rules, and never mention that this is "
    "a rehearsal or a test.\n\n" + card)

opening = ((a.invoke.strip() + "\n\n") if a.invoke else "") + a.opening.strip()
turns, diary = [("LEARNER", a.opening.strip())], []
c_sid = l_sid = None
msg = opening
done = False
for n in range(1, a.turns + 1):
    reply, c_sid = claude(msg, work, c_sid, [*coach_args, *COACH_TOOLS])
    turns.append(("COACH", reply))
    if done:
        break
    prompt = (learner_brief + "\n\nYour first message to the coach was:\n\n" + a.opening.strip() +
              "\n\nThe coach replied:\n\n" + reply) if l_sid is None else ("The coach replied:\n\n" + reply)
    lreply, l_sid = claude(prompt + "\n\nYour next message, then your diary:", learner_dir, l_sid, LEARNER_TOOLS)
    body, _, dia = lreply.partition("---DIARY---")
    diary.append((len(diary) + 1, dia.strip()))
    if "[DONE]" in body:
        done = True
        body = body.replace("[DONE]", "").strip()
        turns.append(("LEARNER", body))
        break
    turns.append(("LEARNER", body.strip()))
    msg = body.strip()

teach = ""
if l_sid:
    q = questions
    teach, _ = claude("The session is over. Teach-back time. Answer as the learner on the supplied card, in your own words, "
                      "using only what the session taught you. No diary this time." + q,
                      learner_dir, l_sid, LEARNER_TOOLS)

k = {"LEARNER": 0, "COACH": 0}
with open(os.path.join(out, "transcript.md"), "x") as f:
    for role, text in turns:
        k[role] += 1
        f.write(f"### {role} {k[role]}\n\n{text.strip()}\n\n")
with open(os.path.join(out, "diary.md"), "x") as f:
    for i, d in diary:
        f.write(f"### After coach turn {i}\n\n{d}\n\n")
write_new(os.path.join(out, "teach-back.md"), teach.strip() + "\n")
shutil.copytree(work, os.path.join(out, "files"), ignore=shutil.ignore_patterns(".claude"), dirs_exist_ok=True)

evidence = skill_evidence(c_sid, work, a.expected_skills)
meta = {"kind": "synthetic rehearsal; not evidence of human learning",
        "date": datetime.date.today().isoformat(), "requested_model": a.model, "coach": a.coach_id,
        "plugin": a.plugin, "skills": a.skills, "invoke": a.invoke, "opening": a.opening,
        "card": os.path.abspath(a.card),
        "learner_session_id": l_sid,
        "learner_turns": k["LEARNER"], "coach_turns": k["COACH"],
        "execution_status": "completed" if done else "turn_limit",
        "isolation": {"flags": ISOLATE, "probe_status": "not performed by this runner"},
        **evidence}
write_new(os.path.join(out, "run.json"), json.dumps(meta, indent=2))
# This status file belongs to this new run; historical run files are never updated.
with open(os.path.join(out, "status.json"), "w") as f:
    json.dump({"execution_status": meta["execution_status"], "comparison_review": meta["comparison_review"]}, f)
print(json.dumps(meta))
if evidence["missing_expected_skills"] or not evidence["session_log_found"]:
    raise SystemExit("Expected skill invocation not established; evidence preserved for review")
