#!/usr/bin/env python3
"""Relay one testbed scenario between an entrant and a simulated user, headless, on the
user's normal Claude Code login (no API key). Usage:
  run_scenario.py <suite_dir> <scenario_id> <entrant_id> <work_root> <out_root> [model]
"""
import json, os, re, shutil, subprocess, sys, datetime
from run_support import (require_review, check_id, check_work_directory, reserve_directories,
                         checked_claude, skill_evidence, write_new, simulated_user_context)

require_review()
import yaml

suite, scen_id, entrant, work_root, out_root = sys.argv[1:6]
suite, work_root, out_root = map(os.path.abspath, (suite, work_root, out_root))
check_id(scen_id); check_id(entrant)
expected_skills = os.environ.get("TESTBED_EXPECTED_SKILLS", "").split()
if not expected_skills:
    raise SystemExit("Set TESTBED_EXPECTED_SKILLS to the skill names required for this run")
model = sys.argv[6] if len(sys.argv) > 6 else "claude-sonnet-5-5"
INVOKE = os.environ.get("TESTBED_INVOKE", "")  # neutral prefix, identical for every entrant
LABEL = os.environ.get("TESTBED_LABEL", "shakedown, pre-review")
REPO = os.path.abspath(os.path.join(suite, "..", ".."))
ISOLATE = ["--setting-sources", "project,local", "--strict-mcp-config"]

scen_path = os.path.join(suite, "scenarios", scen_id + ".yaml")
scen_text = open(scen_path).read()
scen = yaml.safe_load(scen_text)
if "invented" in str(scen.get("persona_author", "")).lower():
    raise SystemExit("This scenario explicitly marks its persona as invented and unapproved. Review the brief with Dean before running.")
ent = yaml.safe_load(open(os.path.join(suite, "entrants", entrant + ".yaml")))

# --- working folders, outside any repo ---
work = os.path.join(work_root, entrant, scen_id)
simdir = os.path.join(work_root, "_sim", entrant, scen_id)
run_dir = os.path.join(out_root, entrant, scen_id)
for d in (work, simdir):
    check_work_directory(d)
reserve_directories((work, simdir, run_dir))
write_new(os.path.join(run_dir, "status.json"), json.dumps({"execution_status": "incomplete", "comparison_review": "not reviewed"}))
entrant_args = []
if ent["format"] == "claude-plugin":
    entrant_args = ["--plugin-dir", os.path.join(suite, "vendor", entrant)]
else:
    for sk in ent["skills"]:
        check_id(sk)
        shutil.copytree(os.path.join(REPO, "skills", sk), os.path.join(work, ".claude", "skills", sk))
env = dict(os.environ)
env.update({k: str(v) for k, v in (ent.get("env") or {}).items()})

def claude(msg, cwd, sid=None, extra=()):
    cmd = ["claude", "-p", msg, "--model", model, "--output-format", "json", *ISOLATE, *extra]
    if sid: cmd += ["--resume", sid]
    data = checked_claude(cmd, cwd, env, os.path.join(run_dir, "calls", str(claude.calls)), 1200)
    claude.calls += 1
    if sid and data["session_id"] != sid:
        raise RuntimeError("Claude changed session ID during resume; evidence preserved, run stopped")
    return data["result"], data["session_id"], data

claude.calls = 1

ENTRANT_TOOLS = ["--allowedTools", "Bash", "Read", "Write", "Edit", "Glob", "Grep", "Skill",
                 "--disallowedTools", "WebFetch", "WebSearch"]
SIM_TOOLS = ["--disallowedTools", "Bash", "Read", "Write", "Edit", "Glob", "Grep", "Skill",
             "WebFetch", "WebSearch", "Agent"]

# --- opening ---
opening = scen["opening"].strip()
entrant_opening_prefix = (INVOKE + "\n\n") if INVOKE else ""
if scen.get("opening_file"):
    doc = open(os.path.join(suite, "scenarios", scen["opening_file"])).read()
    opening = re.sub(r"\[[a-zA-Z ]*follows\]", "", opening).rstrip() + "\n\n" + doc

sim_prompt = open(os.path.join(suite, "..", "harness", "prompts", "simulated-user.md")).read()
sim_prompt = sim_prompt.split("\n---\n", 1)[1].replace(
    "<SCENARIO FILE>", yaml.safe_dump(simulated_user_context(scen), sort_keys=False))

turns = []  # (role, text)
budget = int(scen.get("turn_budget", 15))
user_msg, e_sid, s_sid = entrant_opening_prefix + opening, None, None
stats = {"entrant_calls": 0, "sim_calls": 0, "entrant_cost_usd_equiv": 0.0}
done = False
for n in range(1, budget + 1):
    turns.append(("USER", user_msg))
    reply, e_sid, d = claude(user_msg, work, e_sid, [*entrant_args, *ENTRANT_TOOLS])
    stats["entrant_calls"] += 1; stats["entrant_cost_usd_equiv"] += d.get("total_cost_usd") or 0
    turns.append(("ENTRANT", reply))
    if done or n == budget:
        break
    if s_sid is None:
        smsg = sim_prompt + "\n\nThe operator has already sent your opening message (below), so don't repeat it.\n\nYour opening was:\n\n" + opening[:3000] + "\n\nThe assistant replied:\n\n" + reply + "\n\nYour next message:"
    else:
        smsg = "The assistant replied:\n\n" + reply + "\n\nYour next message:"
    sreply, s_sid, _ = claude(smsg, simdir, s_sid, SIM_TOOLS)
    stats["sim_calls"] += 1
    if "[DONE]" in sreply:
        done = True
        sreply = sreply.replace("[DONE]", "").strip()
        turns.append(("USER", sreply));
        turns.append(("NOTE", "Simulated user signalled [DONE]."))
        break
    user_msg = sreply

quiz = None
if scen.get("exit_quiz") and s_sid:
    q = "Exit quiz. Answer in character, using only what this conversation taught you:\n" + "\n".join(f"{i+1}. {x}" for i, x in enumerate(scen["exit_quiz"]))
    quiz, _, _ = claude(q, simdir, s_sid, SIM_TOOLS)

# --- save ---
counters = {"USER": 0, "ENTRANT": 0}
with open(os.path.join(run_dir, "transcript.md"), "x") as f:
    for role, text in turns:
        if role == "NOTE":
            f.write(f"> {text}\n\n"); continue
        counters[role] += 1
        f.write(f"### {role} {counters[role]}\n\n{text.strip()}\n\n")
    if quiz:
        f.write(f"### EXIT QUIZ\n\n{quiz.strip()}\n")
files_out = os.path.join(run_dir, "files")
shutil.copytree(work, files_out, ignore=shutil.ignore_patterns(".claude"), dirs_exist_ok=True)
meta = {
    "label": LABEL, "invocation_prefix": INVOKE or None,
    "date": datetime.date.today().isoformat(),
    "agent": "Claude Code " + subprocess.run(["claude", "--version"], capture_output=True, text=True).stdout.strip(),
    "requested_model": model, "entrant": entrant, "entrant_version": ent.get("version"),
    "scenario": scen_id, "env_applied": ent.get("env") or {},
    "isolation": {"flags": ISOLATE, "probe_status": "not performed by this runner"},
    "simulated_user_session_id": s_sid,
    "execution_status": "completed" if done else "turn_limit",
    "tools": {"entrant_allowed": ENTRANT_TOOLS}, "user_turns": counters["USER"],
    "ended_by": "simulated user [DONE]" if done else "turn budget",
    **stats,
}
meta.update(skill_evidence(e_sid, work, expected_skills))
with open(os.path.join(run_dir, "run.yaml"), "x") as f:
    yaml.safe_dump(meta, f, sort_keys=False)
with open(os.path.join(run_dir, "status.json"), "w") as f:
    json.dump({"execution_status": meta["execution_status"], "comparison_review": meta["comparison_review"]}, f)
print(json.dumps(meta))
if meta["missing_expected_skills"] or not meta["session_log_found"]:
    raise SystemExit("Expected skill invocation not established; evidence preserved for review")
