"""Small safety helpers for the existing lab scripts; no model calls on import."""
import datetime
import json
from pathlib import Path
import re
import subprocess


# External Claude CLI comparisons remain paused. Dean authorized the Chapter 5 worked
# applications in the current ChatGPT conversation, not a return to external model runs.
RUNS_PAUSED_FOR_REVIEW = True


def require_review():
    if RUNS_PAUSED_FOR_REVIEW:
        raise SystemExit("Lab model calls are paused pending Dean's review of the fixes. No run started.")


def check_id(value):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", value):
        raise ValueError(f"Unsafe run identifier: {value!r}. Use letters, numbers, underscores or hyphens.")
    return value


def reserve_directories(paths):
    """Refuse collisions, including symlinks. Never delete or reuse a run folder."""
    paths = [Path(p) for p in paths]
    for p in paths:
        if p.exists() or p.is_symlink():
            raise FileExistsError(f"Preserving existing evidence: {p}. Choose a new run/work directory.")
    for p in paths:
        p.mkdir(parents=True, exist_ok=False)


def check_work_directory(path):
    """The CLI flags alone do not prove isolation; at least reject known repo paths."""
    path = Path(path).resolve()
    repo = Path(__file__).resolve().parents[3]
    if path == repo or repo in path.parents or any((p / ".git").exists() for p in (path, *path.parents)):
        raise ValueError(f"Work directory must be outside repositories: {path}")


def write_new(path, text):
    with open(path, "x") as f:
        f.write(text)


def checked_claude(cmd, cwd, env, evidence_dir, timeout):
    """Save each attempt before interpreting it. Do not retry a possibly billable call."""
    require_review()
    evidence_dir = Path(evidence_dir)
    evidence_dir.mkdir(parents=True, exist_ok=False)
    write_new(evidence_dir / "request.json", json.dumps({
        "command": cmd, "cwd": str(cwd),
        "started_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    }, indent=2))
    # Stream into exclusive evidence files so interruption cannot discard buffered output.
    with open(evidence_dir / "stdout.txt", "x") as stdout_file, open(evidence_dir / "stderr.txt", "x") as stderr_file:
        try:
            p = subprocess.run(cmd, cwd=cwd, env=env, stdout=stdout_file, stderr=stderr_file,
                               text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired as exc:
            # Some callers/mocks return partial output on the exception rather than writing it.
            for handle, value in ((stdout_file, exc.stdout), (stderr_file, exc.stderr)):
                if handle.tell() == 0 and value:
                    handle.write(value.decode(errors="replace") if isinstance(value, bytes) else value)
                    handle.flush()
            write_new(evidence_dir / "failure.txt", "Process timed out. No automatic retry.\n")
            raise RuntimeError(f"Claude timed out; partial evidence saved in {evidence_dir}") from exc
        except KeyboardInterrupt:
            write_new(evidence_dir / "failure.txt", "Interrupted; partial output retained. No automatic retry.\n")
            raise
        except OSError as exc:
            write_new(evidence_dir / "failure.txt", str(exc))
            raise RuntimeError(f"Claude could not start; evidence saved in {evidence_dir}") from exc
    write_new(evidence_dir / "process.json", json.dumps({"returncode": p.returncode}))
    stdout = (evidence_dir / "stdout.txt").read_text()
    if p.returncode != 0:
        raise RuntimeError(f"Claude exited {p.returncode}; evidence saved in {evidence_dir}")
    try:
        data = json.loads(stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Invalid Claude JSON; evidence saved in {evidence_dir}") from exc
    if (not isinstance(data, dict) or data.get("is_error") or
            (data.get("subtype") and data["subtype"] != "success") or
            not isinstance(data.get("result"), str) or not data["result"].strip() or
            not isinstance(data.get("session_id"), str) or not data["session_id"].strip()):
        raise RuntimeError(f"Claude reported an error or incomplete response; see {evidence_dir}")
    return data


def simulated_user_context(scenario):
    """The simulated user gets its role, never the answer key or grading criteria."""
    context = {key: scenario[key] for key in
               ("persona", "opening", "hidden_facts", "stop_when", "turn_budget")
               if key in scenario}
    if "traps" in scenario:
        context["traps"] = [{key: trap[key] for key in ("line", "say_when", "truth_if_pressed")
                             if key in trap} for trap in scenario["traps"]]
    return context


def teach_back_questions(card):
    marker = "## After the session: teach-back"
    if marker not in card:
        raise ValueError("Learner card is missing its teach-back section; no session should start")
    questions = card.split(marker, 1)[1].split("## For AI rehearsals only", 1)[0].strip()
    if not questions:
        raise ValueError("Learner card has an empty teach-back section; no session should start")
    return questions


def skill_evidence(session_id, work, expected):
    """Report invocation evidence only. This does not validate a comparison or learning."""
    encoded = re.sub(r"[^A-Za-z0-9]", "-", str(Path(work).resolve()))
    log = Path.home() / ".claude/projects" / encoded / f"{session_id}.jsonl"
    calls = {}
    models = set()
    if log.is_file():
        for line in log.read_text().splitlines():
            try:
                message = json.loads(line).get("message") or {}
                content = message.get("content")
                if message.get("model"):
                    models.add(message["model"])
            except (json.JSONDecodeError, AttributeError):
                continue
            for block in content if isinstance(content, list) else []:
                if isinstance(block, dict) and block.get("type") == "tool_use":
                    name = block.get("name", "")
                    if name == "Skill":
                        name += ":" + block.get("input", {}).get("skill", "")
                    calls[name] = calls.get(name, 0) + 1
    used = sorted(k.split(":", 1)[1] for k in calls if k.startswith("Skill:"))
    # Plugin invocations can be namespaced. Match the skill's final name.
    missing = sorted(set(expected) - {s.rsplit(":", 1)[-1] for s in used})
    return {"session_id": session_id, "session_log": str(log), "session_log_found": log.is_file(),
            "skills_used": used, "expected_skills": sorted(expected),
            "missing_expected_skills": missing, "tool_calls": calls,
            "models_in_session_log": sorted(models),
            "comparison_review": "not reviewed; invocation evidence is not validity"}
