"""Offline checks on the helper scripts."""
import importlib.util
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
RUN_ROUND = ROOT / "skills/tool-papers/scripts/run_round.py"
CHECK_BREAKS = ROOT / "skills/mathematical-typesetting/scripts/check_breaks.py"
CODEX = """#!{python}
import pathlib, sys
args = sys.argv
if "gpt-fail" in args:
    sys.exit(3)
report = pathlib.Path(args[args.index("-o") + 1])
report.write_text(" ".join(args) + "\\n" + sys.stdin.read())
"""


class RunRound(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        codex = self.base / "bin" / "codex"
        codex.parent.mkdir()
        codex.write_text(CODEX.format(python=sys.executable))
        codex.chmod(0o755)
        for name in ("paper.pdf", "record.md"):
            (self.base / name).write_text(name)
        self.output = self.base / "round"

    def run_round(self, readers, *args, success=True):
        plan = 'common = "Revision 3."\n'
        for profile, files in readers:
            plan += f'[[reader]]\nprofile = "{profile}"\nfiles = {files}\n'
        (self.base / "round.toml").write_text(plan)
        run = subprocess.run([sys.executable, str(RUN_ROUND), str(self.base / "round.toml"),
                              str(self.output), *args], capture_output=True, text=True,
                             env={**os.environ, "PATH": str(self.base / "bin")})
        self.assertEqual(run.returncode == 0, success, run.stderr)
        return run

    def test_readers_receive_only_their_files(self):
        self.run_round([("tcs_outsider", ["paper.pdf"]),
                        ("tcs_evidence", ["paper.pdf", "record.md"])])
        room = self.output / "readers" / "tcs_outsider"
        self.assertEqual({p.relative_to(room).as_posix() for p in room.rglob("*") if p.is_file()},
                         {"paper.pdf", "ASSIGNMENT.md", "final-message.md", "run.log",
                          "skills/tool-papers/references/OUTSIDER.md"})
        report = (self.output / "tcs_outsider.md").read_text()
        self.assertIn("-s read-only", report)
        self.assertIn("Revision 3.", report)
        self.assertTrue((self.output / "readers/tcs_evidence/record.md").is_file())

    def test_failed_reader_is_reported(self):
        agents = self.base / "agents"
        agents.mkdir()
        for name, model in (("good", "gpt-ok"), ("bad", "gpt-fail")):
            (agents / (name + ".toml")).write_text(
                f'model = "{model}"\nmodel_reasoning_effort = "high"\ndeveloper_instructions = ""\n')
        run = self.run_round([("good", ["paper.pdf"]), ("bad", ["paper.pdf"])],
                             "--agents", str(agents), success=False)
        self.assertIn("no report from bad", run.stderr)
        self.assertTrue((self.output / "good.md").is_file())
        self.assertFalse((self.output / "bad.md").exists())

    def test_existing_round_and_missing_file_preserved(self):
        self.run_round([("tcs_outsider", ["absent.pdf"])], success=False)
        self.assertFalse(self.output.exists())
        self.output.mkdir()
        self.run_round([("tcs_outsider", ["paper.pdf"])], success=False)
        self.assertEqual(list(self.output.iterdir()), [])


class CheckBreaks(unittest.TestCase):
    def test_candidates(self):
        spec = importlib.util.spec_from_file_location("check_breaks", CHECK_BREAKS)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        line = "a full line of running text that reaches the right margin of the page"
        page = "\n".join(["Running title", "", "end of it.", "", line, line, "word.", "",
                          line, line, line[:40], ""])
        self.assertEqual(list(module.candidates(page, ["Running title"])),
                         [("widow", "end of it."), ("short last line", "word.")])


if __name__ == "__main__":
    unittest.main()
