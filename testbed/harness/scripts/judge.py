#!/usr/bin/env python3
"""Blind, order-swapped judging of two transcripts for one scenario.
Usage: judge.py <suite_dir> <run_root> <scenario_id> <entrant_a> <entrant_b> <work_root> [model]
"""
import json, os, re, subprocess, sys, yaml

suite, run_root, scen_id, ea, eb, work_root = sys.argv[1:7]
model = sys.argv[7] if len(sys.argv) > 7 else "claude-sonnet-5-5"

STRIP = [
    (r"story-mapping:[a-z-]+", "[skill]"),
    (r"user-story-mapping-workshop|user-story-mapping", "[skill]"),
    (r"Jeff Patton[’']s", "the author's"), (r"Jeff Patton", "the author"),
    (r"Patton[’']s", "the author's"), (r"\bPatton\b", "the author"),
    (r"\bJeff[’']s\b", "the author's"), (r"\bJeff\b", "the author"),
    (r"Product Manager Skills|PM Skills|pm-skills", "[library]"),
    (r"/(?:private|Users|tmp)/\S+", "[path]"),
    (r"\.storymap\.md", ".md"),
]
def strip(t):
    for a, b in STRIP:
        t = re.sub(a, b, t)
    return t

def read(e):
    return strip(open(os.path.join(run_root, e, scen_id, "transcript.md")).read())

scen_text = open(os.path.join(suite, "scenarios", scen_id + ".yaml")).read()
key_files = sorted(os.listdir(os.path.join(suite, "scenarios", "answer-keys")))
scen = yaml.safe_load(scen_text)
answer_key_extra = ""
for kf in key_files:  # include any answer-key file the scenario names
    if "answer-keys/" + kf in scen_text:
        answer_key_extra += "\n\nReference answer-key file " + kf + " (inferred parts are examples, not required answers):\n\n" + \
            open(os.path.join(suite, "scenarios", "answer-keys", kf)).read()
rubric = open(os.path.join(suite, "rubric.md")).read()
prompt_t = open(os.path.join(suite, "..", "harness", "prompts", "judge.md")).read().split("\n---\n", 1)[1]

ta, tb = read(ea), read(eb)
out = os.path.join(run_root, "_judging", scen_id)
os.makedirs(out, exist_ok=True)
jdir = os.path.join(work_root, "_judge", scen_id); os.makedirs(jdir, exist_ok=True)
open(os.path.join(out, "key.yaml"), "w").write(yaml.safe_dump({"order_1": {"A": ea, "B": eb}, "order_2": {"A": eb, "B": ea}}))

for name, A, B in (("order-1", ta, tb), ("order-2", tb, ta)):
    p = (prompt_t.replace("<RUBRIC>", rubric)
                 .replace("<SCENARIO FILE>", scen_text + answer_key_extra)
                 .replace("<TRANSCRIPT A>", A).replace("<TRANSCRIPT B>", B))
    open(os.path.join(out, f"{name}.prompt.md"), "w").write(p)
    cmd = ["claude", "-p", p, "--model", model, "--output-format", "json",
           "--setting-sources", "project,local", "--strict-mcp-config",
           "--disallowedTools", "Bash", "Read", "Write", "Edit", "Glob", "Grep", "Skill", "WebFetch", "WebSearch", "Agent"]
    r = subprocess.run(cmd, cwd=jdir, capture_output=True, text=True, timeout=1800, stdin=subprocess.DEVNULL)
    try:
        res = json.loads(r.stdout).get("result", "")
    except Exception:
        res = "[JUDGE ERROR]\n" + r.stdout[-2000:] + r.stderr[-2000:]
    open(os.path.join(out, f"{name}.judgment.md"), "w").write(res)
    print(name, len(res))
