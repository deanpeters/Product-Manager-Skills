#!/usr/bin/env python3
"""Local regression checks only: standard-library fixtures, no CLI/model requests."""
import json
from pathlib import Path
import runpy
import subprocess
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import run_support as support


class SafeguardChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="testbed-safeguards-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def response(self, **updates):
        data = {"result": "Fixture response", "session_id": "fixture-session", "subtype": "success"}
        data.update(updates)
        return json.dumps(data)

    def call(self, stdout=None, returncode=0, side_effect=None):
        process = SimpleNamespace(returncode=returncode, stdout=self.response() if stdout is None else stdout, stderr="fixture stderr")
        def fake_run(*args, **kwargs):
            if side_effect:
                raise side_effect
            kwargs["stdout"].write(process.stdout)
            kwargs["stderr"].write(process.stderr)
            return process
        with patch.object(support, "RUNS_PAUSED_FOR_REVIEW", False), patch.object(
                support.subprocess, "run", side_effect=fake_run) as runner:
            try:
                return support.checked_claude(["claude", "fixture-only"], self.root, {}, self.root / "call", 1)
            finally:
                self.assertEqual(runner.call_count, 1, "No automatic retries")

    def test_review_hold_precedes_process_and_file_creation(self):
        with patch.object(support.subprocess, "run") as runner:
            with self.assertRaises(SystemExit):
                support.checked_claude(["claude"], self.root, {}, self.root / "call", 1)
            runner.assert_not_called()
        self.assertFalse((self.root / "call").exists())

    def test_all_model_entry_points_are_paused(self):
        scripts = Path(__file__).parent
        for name in ("run_scenario.py", "run_session.py", "judge.py", "observe.py"):
            with self.subTest(script=name), patch.object(support.subprocess, "run") as runner:
                with self.assertRaisesRegex(SystemExit, "paused"):
                    runpy.run_path(str(scripts / name), run_name="__main__")
                runner.assert_not_called()

    def test_historical_generator_is_retired(self):
        with self.assertRaisesRegex(SystemExit, "Retired"):
            runpy.run_path(str(Path(__file__).parent / "make_readouts_2026-12-06.py"), run_name="__main__")

    def test_success_saves_raw_attempt(self):
        self.assertEqual(self.call()["session_id"], "fixture-session")
        self.assertEqual((self.root / "call/stderr.txt").read_text(), "fixture stderr")
        self.assertEqual(json.loads((self.root / "call/process.json").read_text())["returncode"], 0)
        self.assertTrue((self.root / "call/request.json").is_file())

    def test_nonzero_exit_is_not_dialogue(self):
        with self.assertRaisesRegex(RuntimeError, "exited 1"):
            self.call(returncode=1)
        self.assertTrue((self.root / "call/stdout.txt").is_file())

    def test_error_json_and_incomplete_results_stop(self):
        cases = ["", "not JSON", "[]", self.response(is_error=True), self.response(subtype="error_max_turns"),
                 self.response(result=" "), self.response(session_id=None), self.response(session_id=42)]
        for i, stdout in enumerate(cases):
            with self.subTest(response=i), tempfile.TemporaryDirectory() as tmp:
                old_root = self.root
                self.root = Path(tmp)
                try:
                    with self.assertRaises(RuntimeError):
                        self.call(stdout=stdout)
                    self.assertEqual((self.root / "call/stdout.txt").read_text(), stdout)
                finally:
                    self.root = old_root

    def test_timeout_keeps_partial_output_without_retry(self):
        timeout = subprocess.TimeoutExpired("fixture", 1, output=b"partial", stderr=b"timeout")
        with self.assertRaisesRegex(RuntimeError, "timed out"):
            self.call(side_effect=timeout)
        self.assertEqual((self.root / "call/stdout.txt").read_text(), "partial")
        self.assertTrue((self.root / "call/failure.txt").is_file())

    def test_failed_launch_keeps_failure(self):
        with self.assertRaisesRegex(RuntimeError, "could not start"):
            self.call(side_effect=FileNotFoundError("fixture CLI missing"))
        self.assertTrue((self.root / "call/failure.txt").is_file())

    def test_existing_call_is_not_replaced_or_launched(self):
        existing = self.root / "call"
        existing.mkdir()
        (existing / "stdout.txt").write_text("old evidence")
        with patch.object(support, "RUNS_PAUSED_FOR_REVIEW", False), patch.object(support.subprocess, "run") as runner:
            with self.assertRaises(FileExistsError):
                support.checked_claude(["claude"], self.root, {}, existing, 1)
            runner.assert_not_called()
        self.assertEqual((existing / "stdout.txt").read_text(), "old evidence")

    def test_directory_collision_and_symlink_preserve_evidence(self):
        existing = self.root / "old"
        existing.mkdir()
        (existing / "evidence").write_text("keep")
        for candidate in (existing, self.root / "link"):
            if candidate != existing:
                candidate.symlink_to(self.root / "missing")
            with self.assertRaises(FileExistsError):
                support.reserve_directories((self.root / "new", candidate))
            self.assertFalse((self.root / "new").exists())
        self.assertEqual((existing / "evidence").read_text(), "keep")

    def test_exclusive_file_write_preserves_old_content(self):
        path = self.root / "evidence"
        support.write_new(path, "original")
        with self.assertRaises(FileExistsError):
            support.write_new(path, "replacement")
        self.assertEqual(path.read_text(), "original")

    def test_renderer_refuses_existing_output_before_running_tools(self):
        output = self.root / "old.pdf"
        output.write_bytes(b"original evidence")
        script = Path(__file__).parent / "render_readout.sh"
        # No renderer is launched: the collision check precedes pandoc/weasyprint.
        result = subprocess.run(["bash", str(script), str(self.root / "unused.md"), str(output)],
                                capture_output=True, text=True, timeout=5)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Preserving existing readout", result.stderr)
        self.assertEqual(output.read_bytes(), b"original evidence")

    def test_rejects_path_identifiers_and_repository_work_directory(self):
        for value in ("../old", "/tmp/old", "", ".", "a/b"):
            with self.assertRaises(ValueError):
                support.check_id(value)
        support.check_id("canon-2_get-out")
        with self.assertRaises(ValueError):
            support.check_work_directory(Path(__file__).parent)

    def test_simulated_user_does_not_get_answer_keys(self):
        scenario = {"persona": "Source situation", "opening": "Input", "hidden_facts": ["fact"],
                    "answer_key": "secret answer", "tests": ["criterion"], "sources": ["answer-key path"]}
        self.assertEqual(support.simulated_user_context(scenario),
                         {"persona": "Source situation", "opening": "Input", "hidden_facts": ["fact"]})

    def test_nested_trap_grading_fields_are_removed(self):
        context = support.simulated_user_context({"persona": "Source", "traps": [{
            "line": "A supplied request", "say_when": "when asked", "truth_if_pressed": "not known",
            "caught_if": "secret grading rule", "source": "rubric criterion", "kind": "grading label"}]})
        self.assertEqual(context["traps"], [{"line": "A supplied request", "say_when": "when asked",
                                            "truth_if_pressed": "not known"}])

    def test_missing_or_empty_teach_back_is_rejected_before_session(self):
        for card in ("A card without the heading", "## After the session: teach-back\n"):
            with self.assertRaises(ValueError):
                support.teach_back_questions(card)
        self.assertEqual(support.teach_back_questions("## After the session: teach-back\nExplain it.\n## For AI rehearsals only\nprivate"), "Explain it.")

    def test_interruption_keeps_streamed_output_without_retry(self):
        def interrupt(*args, **kwargs):
            kwargs["stdout"].write("response before interruption")
            kwargs["stdout"].flush()
            raise KeyboardInterrupt()
        with patch.object(support, "RUNS_PAUSED_FOR_REVIEW", False), patch.object(
                support.subprocess, "run", side_effect=interrupt) as runner:
            with self.assertRaises(KeyboardInterrupt):
                support.checked_claude(["claude"], self.root, {}, self.root / "call", 1)
            self.assertEqual(runner.call_count, 1)
        self.assertEqual((self.root / "call/stdout.txt").read_text(), "response before interruption")
        self.assertTrue((self.root / "call/failure.txt").is_file())

    def test_skill_evidence_requires_expected_skill_and_records_observed_model(self):
        work = self.root / "work"
        encoded = support.re.sub(r"[^A-Za-z0-9]", "-", str(work.resolve()))
        log = self.root / ".claude/projects" / encoded / "fixture.jsonl"
        log.parent.mkdir(parents=True)
        log.write_text(json.dumps({"message": {"model": "observed-model", "content": [
            {"type": "tool_use", "name": "Skill", "input": {"skill": "plugin:other-skill"}}]}}) + "\n")
        with patch.object(support.Path, "home", return_value=self.root):
            data = support.skill_evidence("fixture", work, ["intended-skill"])
            self.assertEqual(data["missing_expected_skills"], ["intended-skill"])
            self.assertEqual(data["models_in_session_log"], ["observed-model"])
            self.assertNotIn("valid", data)
            self.assertEqual(support.skill_evidence("fixture", work, ["other-skill"])["missing_expected_skills"], [])
            self.assertFalse(support.skill_evidence("missing", work, ["other-skill"])["session_log_found"])


if __name__ == "__main__":
    unittest.main()
