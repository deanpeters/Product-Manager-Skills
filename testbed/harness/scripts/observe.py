#!/usr/bin/env python3
"""Write observer notes for one rehearsed session with prompts/observer.md (no scores, no winner).
Usage: observe.py <session dir> <learner card .md> <empty work dir> [model]
"""
import os, sys
from run_support import (require_review, check_work_directory, reserve_directories,
                         checked_claude, write_new)

require_review()

sdir, card_path, work = sys.argv[1:4]
model = sys.argv[4] if len(sys.argv) > 4 else "claude-opus-5-5"
here = os.path.dirname(os.path.abspath(__file__))
brief = open(os.path.join(here, "..", "prompts", "observer.md")).read().split("\n---\n", 1)[1]
read = lambda n: open(os.path.join(sdir, n)).read() if os.path.exists(os.path.join(sdir, n)) else "(none)"
p = (brief.replace("<CARD>", open(card_path).read()).replace("<TRANSCRIPT>", read("transcript.md"))
          .replace("<DIARY>", read("diary.md")).replace("<TEACH-BACK>", read("teach-back.md")))
output = os.path.join(sdir, "observer-notes.md")
if os.path.lexists(output):
    raise SystemExit("Preserving existing observer notes; choose a new session directory")
check_work_directory(work)
reserve_directories((work,))
cmd = ["claude", "-p", p, "--model", model, "--output-format", "json",
       "--setting-sources", "project,local", "--strict-mcp-config",
       "--disallowedTools", "Bash", "Read", "Write", "Edit", "Glob", "Grep", "Skill", "WebFetch", "WebSearch", "Agent"]
result = checked_claude(cmd, work, os.environ.copy(), os.path.join(sdir, "observer-call"), 1800)
write_new(output, result["result"])
print(sdir, len(result["result"]))
