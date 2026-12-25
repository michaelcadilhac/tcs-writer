"""Offline checks for the public checkout and isolated installations."""
from pathlib import Path
import os
import re
import subprocess
import sys
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
NAMES = {"mathematical-structure", "mathematical-typesetting",
         "mathematical-exposition", "proof-search", "tcs-writing", "tool-papers"}


def links(path):
    return re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8"))


def contents(base):
    return {p.relative_to(base): p.read_bytes() for p in base.rglob("*") if p.is_file()}


class Distribution(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name) / "paper project"
        self.project.mkdir()
        (self.project / "AGENTS.md").write_text("Author instructions")

    def install(self, *args, success=True, target=None):
        run = subprocess.run([sys.executable, str(ROOT / "install.py"),
                              "--project", str(target or self.project), *args],
                             cwd=self.project, capture_output=True, text=True)
        self.assertEqual(run.returncode == 0, success, run.stderr)
        self.assertEqual((self.project / "AGENTS.md").read_text(), "Author instructions")

    def test_skills(self):
        paths = list((ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual({p.parent.name for p in paths}, NAMES)
        for path in paths:
            header = path.read_text().split("---", 2)[1].strip()
            fields = dict(line.split(": ", 1) for line in header.splitlines())
            self.assertEqual(fields["name"], path.parent.name)
            self.assertTrue(fields["description"].strip())
            seen, todo = set(), [path]
            while todo:
                target = todo.pop()
                if target in seen:
                    continue
                seen.add(target)
                for link in links(target):
                    if "://" in link or link.startswith("#"):
                        continue
                    child = (target.parent / link.split("#")[0]).resolve()
                    self.assertTrue(child.is_relative_to(path.parent), child)
                    todo.append(child)
            self.assertEqual(seen, set(path.parent.rglob("*.md")))

    def test_links_and_fragments(self):
        for path in ROOT.rglob("*.md"):
            for link in links(path):
                if "://" in link:
                    continue
                filename, _, fragment = link.partition("#")
                target = (path.parent / filename).resolve() if filename else path
                self.assertTrue(target.exists(), (path, link))
                if fragment:
                    headings = re.findall(r"^#+ (.*)$", target.read_text(), re.M)
                    anchors = [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                               for h in headings]
                    self.assertIn(fragment, anchors, (path, link))

    def test_user_install_in_temporary_home(self):
        subprocess.run([sys.executable, str(ROOT / "install.py"), "--user"],
                       cwd=self.project, env={**os.environ, "HOME": str(self.project)},
                       capture_output=True, check=True)
        self.assertEqual(contents(self.project / ".agents" / "skills"),
                         contents(ROOT / "skills"))
        self.assertFalse((self.project / ".codex").exists())

    def test_standalone(self):
        for name in NAMES:
            self.install(name)
            dest = self.project / ".agents" / "skills" / name
            self.assertEqual(contents(dest), contents(ROOT / "skills" / name))
        self.assertFalse((self.project / ".codex").exists())

    def test_exposition_skill_and_reader_profiles(self):
        self.install("mathematical-exposition")
        skills = self.project / ".agents" / "skills"
        self.assertEqual([p.name for p in skills.iterdir()], ["mathematical-exposition"])
        for reader, brief in (("tcs_argument", "ARGUMENT.md"),
                              ("tcs_precision", "PRECISION.md")):
            path = ROOT / "profiles" / "codex" / (reader + ".toml")
            task = tomllib.loads(path.read_text())["developer_instructions"]
            target = "mathematical-exposition/references/" + brief
            self.assertIn(target, task)
            self.assertTrue((skills / target).is_file())

    def test_preview_and_invalid_input(self):
        baseline = contents(self.project)
        self.install("--dry-run", "--profile", "research")
        self.install("../escape", success=False)
        self.install("--profile", "routine", "tcs-writing", success=False)
        self.assertEqual(contents(self.project), baseline)

    def test_existing_skill_preserved(self):
        self.install("tcs-writing")
        baseline = contents(self.project)
        self.install("--profile", "research", success=False)
        self.assertEqual(contents(self.project), baseline)

    def test_existing_agent_preserved(self):
        path = self.project / ".codex" / "agents" / "tcs_writer.toml"
        path.parent.mkdir(parents=True)
        path.write_text("local settings")
        baseline = contents(self.project)
        self.install("--profile", "routine", success=False)
        self.assertEqual(contents(self.project), baseline)

    def check_profile(self, profile):
        self.install("--profile", profile)
        agents = self.project / ".codex" / "agents"
        skills = self.project / ".agents" / "skills"
        self.assertEqual(contents(skills), contents(ROOT / "skills"))
        files = list(agents.glob("*.toml"))
        self.assertEqual(len(files), 16)
        for path in files:
            data = tomllib.loads(path.read_text())
            self.assertEqual(data["name"], path.stem)
            self.assertTrue(data["description"])
            for ref in re.findall(r"([a-z-]+/(?:references/)?[A-Z_]+\.md)",
                                  data["developer_instructions"]):
                self.assertTrue((skills / ref).is_file(), ref)
            if profile == "research":
                self.assertEqual((ROOT / "profiles" / "codex" / path.name).read_bytes(),
                                 path.read_bytes())
            else:
                self.assertIn(data["model_reasoning_effort"], {"xhigh", "high", "medium"})
                if path.stem == "tcs_typesetter":
                    self.assertEqual(data["model"], "gpt-6.2-sol")

    def test_proof_search_profiles(self):
        for profile, effort in (("research", "max"), ("routine", "xhigh")):
            with self.subTest(profile=profile):
                directory = self.project / profile
                directory.mkdir()
                self.install("--profile", profile, target=directory)
                reader_effort = "xhigh" if profile == "research" else "high"
                for role, brief, expected_effort in (
                    ("tcs_searcher", "proof-search/references/SEARCH.md", effort),
                    ("tcs_auditor", "mathematical-structure/references/AUDITOR.md", effort),
                    ("tcs_argument", "mathematical-exposition/references/ARGUMENT.md", reader_effort),
                    ("tcs_argument", "mathematical-structure/references/ARCHITECT.md", reader_effort),
                    ("tcs_student", "tcs-writing/references/STUDENT.md", reader_effort),
                ):
                    path = directory / ".codex" / "agents" / (role + ".toml")
                    agent = tomllib.loads(path.read_text())
                    self.assertEqual(agent["model"], "gpt-6.3-astra")
                    self.assertEqual(agent["model_reasoning_effort"], expected_effort)
                    self.assertEqual(agent["sandbox_mode"], "read-only")
                    self.assertIn(brief, agent["developer_instructions"])
                    self.assertTrue((directory / ".agents" / "skills" / brief).is_file())

    def test_add_proof_search_to_customized_project(self):
        self.install(*sorted(NAMES - {"proof-search"}))
        skills = self.project / ".agents" / "skills"
        (skills / "tcs-writing" / "SKILL.md").write_text("local convention")
        agents = self.project / ".codex" / "agents"
        agents.mkdir(parents=True)
        (agents / "tcs_auditor.toml").write_text('name = "local"')
        baseline = contents(self.project)
        self.install("proof-search")
        expected = dict(baseline)
        for path, data in contents(ROOT / "skills" / "proof-search").items():
            expected[Path(".agents/skills/proof-search") / path] = data
        self.assertEqual(contents(self.project), expected)

    def test_language_editor(self):
        for profile, effort in (("research", "xhigh"), ("routine", "high")):
            with self.subTest(profile=profile):
                directory = self.project / profile
                directory.mkdir()
                self.install("--profile", profile, target=directory)
                path = directory / ".codex" / "agents" / "tcs_language_editor.toml"
                editor = tomllib.loads(path.read_text())
                self.assertEqual(editor["model"], "gpt-6.3-astra")
                self.assertEqual(editor["model_reasoning_effort"], effort)
                self.assertEqual(editor["sandbox_mode"], "read-only")
                brief = "tcs-writing/references/LANGUAGE_EDITOR.md"
                self.assertIn(brief, editor["developer_instructions"])
                self.assertTrue((directory / ".agents" / "skills" / brief).is_file())

    def test_research_profile(self):
        self.check_profile("research")

    def test_routine_profile(self):
        self.check_profile("routine")
