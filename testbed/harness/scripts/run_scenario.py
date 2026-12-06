#!/usr/bin/env python3
"""Relay one testbed scenario between an entrant and a simulated user, headless, on the
user's normal Claude Code login (no API key). Usage:
  run_scenario.py <suite_dir> <scenario_id> <entrant_id> <work_root> <out_root> [model]
"""
import json, os, re, shutil, subprocess, sys, time, datetime
import yaml

suite, scen_id, entrant, work_root, out_root = sys.argv[1:6]
model = sys.argv[6] if len(sys.argv) > 6 else "claude-sonnet-5-5"
INVOKE = os.environ.get("TESTBED_INVOKE", "")  # neutral prefix, identical for every entrant
LABEL = os.environ.get("TESTBED_LABEL", "shakedown, pre-review")
REPO = os.path.abspath(os.path.join(suite, "..", ".."))
ISOLATE = ["--setting-sources", "project,local", "--strict-mcp-config"]

scen_path = os.path.join(suite, "scenarios", scen_id + ".yaml")
scen_text = open(scen_path).read()
scen = yaml.safe_load(scen_text)
ent = yaml.safe_load(open(os.path.join(suite, "entrants", entrant + ".yaml")))

# --- working folders, outside any repo ---
work = os.path.join(work_root, entrant, scen_id)
simdir = os.path.join(work_root, "_sim", entrant, scen_id)
for d in (work, simdir):
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
entrant_args = []
if ent["format"] == "claude-plugin":
    entrant_args = ["--plugin-dir", os.path.join(suite, "vendor", entrant)]
else:
    for sk in ent["skills"]:
        shutil.copytree(os.path.join(REPO, "skills", sk), os.path.join(work, ".claude", "skills", sk))
env = dict(os.environ)
env.update({k: str(v) for k, v in (ent.get("env") or {}).items()})

def claude(msg, cwd, sid=None, extra=()):
    cmd = ["claude", "-p", msg, "--model", model, "--output-format", "json", *ISOLATE, *extra]
    if sid: cmd += ["--resume", sid]
    for attempt in range(2):
        try:
            p = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, timeout=1200, stdin=subprocess.DEVNULL)
            d = json.loads(p.stdout)
            return d.get("result") or "", d.get("session_id"), d
        except Exception as e:  # retry once
            err = str(e)
            time.sleep(5)
    return f"[RUNNER ERROR: {err}]", sid, {}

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
sim_prompt = sim_prompt.split("\n---\n", 1)[1].replace("<SCENARIO FILE>", scen_text)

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
run_dir = os.path.join(out_root, entrant, scen_id)
shutil.rmtree(run_dir, ignore_errors=True); os.makedirs(run_dir)
counters = {"USER": 0, "ENTRANT": 0}
with open(os.path.join(run_dir, "transcript.md"), "w") as f:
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
    "model": model, "entrant": entrant, "entrant_version": ent.get("version"),
    "scenario": scen_id, "env_applied": ent.get("env") or {},
    "isolation": "empty folder outside any repo; --setting-sources project,local --strict-mcp-config; probe passed Dec 6, 2026",
    "tools": {"entrant_allowed": ENTRANT_TOOLS}, "user_turns": counters["USER"],
    "ended_by": "simulated user [DONE]" if done else "turn budget",
    **stats,
}
enc = re.sub(r"[^A-Za-z0-9]", "-", os.path.realpath(work))
logdir = os.path.expanduser(os.path.join("~/.claude/projects", enc))
calls = {}
if e_sid and os.path.exists(os.path.join(logdir, e_sid + ".jsonl")):
    for line in open(os.path.join(logdir, e_sid + ".jsonl")):
        try: o = json.loads(line)
        except Exception: continue
        c = (o.get("message") or {}).get("content")
        if isinstance(c, list):
            for b in c:
                if isinstance(b, dict) and b.get("type") == "tool_use":
                    k = b["name"] + (":" + b.get("input", {}).get("skill", "") if b["name"] == "Skill" else "")
                    calls[k] = calls.get(k, 0) + 1
meta["tool_calls"] = calls
meta["entrant_args"] = entrant_args
meta["skills_used"] = sorted(k.split(":",1)[1] for k in calls if k.startswith("Skill:"))
if not meta["skills_used"]:
    meta["validity"] = "NO SKILL USED - not a comparison of entrants"
yaml.safe_dump(meta, open(os.path.join(run_dir, "run.yaml"), "w"), sort_keys=False)
print(json.dumps({"entrant": entrant, "user_turns": counters["USER"], "ended_by": meta["ended_by"], "skills_used": meta["skills_used"], "tool_calls": calls}))
