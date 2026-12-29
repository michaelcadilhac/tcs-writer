"""Offline checks on the coordinator's assignments, independent of client discovery."""
from pathlib import Path
import re
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
ROUTING = SKILLS / "tcs-writing/references/ROUTING.md"
PROFILES = {p.stem: tomllib.loads(p.read_text())
            for p in (ROOT / "profiles/codex").glob("*.toml")}


def rows(path):
    table = [line.strip("|").split("|") for line in path.read_text().splitlines()
             if line.startswith("|")]
    for row in table[2:]:
        yield [cell.strip().replace("`", "") for cell in row]


class Routing(unittest.TestCase):
    def test_prompt_expectations_match_assignments(self):
        assignments = {}
        used = set()
        for assignment, skill, profiles, conditions in rows(ROUTING):
            self.assertNotIn(assignment, assignments)
            assignments[assignment] = skill, profiles
            if skill == "none":
                self.assertEqual(profiles, "none")
                continue
            entry = (SKILLS / skill / "SKILL.md").read_text()
            for profile in profiles.split(", "):
                self.assertIn(profile, PROFILES)
                self.assertIn(profile, entry)
                used.add(profile)
            for profile in re.findall(r"tcs_\w+", conditions):
                self.assertIn(profile, PROFILES)
        self.assertEqual(used, set(PROFILES))

        exercised = set()
        for prompt, assignment, skill, profiles, conditions in rows(ROOT / "tests/routing.md"):
            with self.subTest(prompt=prompt):
                self.assertEqual(assignments[assignment], (skill, profiles))
                self.assertTrue(conditions)
                exercised.add(assignment)
        self.assertEqual(exercised, set(assignments))

    def test_coordinator_and_agent_boundaries(self):
        for name, profile in PROFILES.items():
            with self.subTest(profile=name):
                task = profile["developer_instructions"]
                self.assertNotIn("SKILL.md", task)
                briefs = re.findall(r"([a-z-]+/references/[A-Z_]+\.md)", task)
                self.assertTrue(briefs)
                for brief in briefs:
                    self.assertTrue((SKILLS / brief).is_file(), brief)
                self.assertIn("Do not delegate", task)
        for path in SKILLS.rglob("*.md"):
            for name in re.findall(r"\btcs_\w+", path.read_text()):
                self.assertIn(name, PROFILES, path)

    def test_modes_and_conditional_readers(self):
        routes = {name: scope.lower() for name, _, _, scope in rows(ROUTING)}
        self.assertIn("architecture mode", routes["Reconstruct from statements"])
        self.assertIn("progression mode", routes["Assess motivation and order"])
        for name in ("tcs_argument", "tcs_student"):
            self.assertIn(name, routes["Find a simpler proof"])
        self.assertIn("simplification", PROFILES["tcs_searcher"]["developer_instructions"])
        self.assertIn("tcs_typesetter", PROFILES)
        self.assertTrue({"tcs_architect", "tcs_simplifier", "tcs_copy_editor"}.isdisjoint(PROFILES))

    def test_architecture_handoff(self):
        routes = {name: scope.lower() for name, _, _, scope in rows(ROUTING)}
        self.assertIn("stop", routes["Reconstruct from statements"])
        self.assertIn("same reader", routes["Review mathematical structure"])
        self.assertIn("both passes", routes["Structure a note"])
        # The two entry points and the profile must all preserve the first
        # reading and ask for the second one before consulting writer records.
        entries = {skill: (SKILLS / skill / "SKILL.md").read_text()
                   for skill in ("mathematical-structure", "tcs-writing")}
        entries["tcs_argument"] = PROFILES["tcs_argument"]["developer_instructions"]
        for name, text in entries.items():
            with self.subTest(entry=name):
                self.assertIn("ARCHITECT.md", text)
                section = text.split("ARCHITECT.md", 1)[1].partition("\n\n")[0]
                assignment = " ".join(section.lower().split())
                self.assertRegex(assignment, r"reconstruct.*full (text|draft).*paragraph.*environment")
                if name != "tcs_argument":
                    self.assertRegex(assignment, r"environment.*before sharing.*inventory")

    def test_coordinator_assignments_reach_role_briefs(self):
        # A standalone skill may refer to a sibling brief only as an optional
        # resource. Check those paths in the complete distribution too.
        for path in SKILLS.rglob("*.md"):
            for ref in re.findall(r"`([a-z-]+/references/[A-Z_]+\.md)`", path.read_text()):
                self.assertTrue((SKILLS / ref).is_file(), (path, ref))
        student = (SKILLS / "tcs-writing/references/STUDENT.md").read_text()
        self.assertIn("independent comparison", student)
        self.assertIn("independent comparison", PROFILES["tcs_student"]["developer_instructions"])

    def test_notation_inventory_handoff(self):
        writing = SKILLS / "tcs-writing"
        workflow = (writing / "SKILL.md").read_text().partition("## Coordinate a revision")[2]
        steps = workflow.partition("\n## ")[0]
        inventory = "PROJECT-BRIEF.md#notation-inventory"
        check = "WRITER.md#make-mathematical-types-recognizable"
        # The coordinator and writer must reach the same project conventions.
        writer = (writing / "references/WRITER.md").read_text()
        self.assertIn(inventory, writer)
        # Check the order of the handoffs without fixing the step numbers.
        before_check, _, after_check = steps.partition(check)
        self.assertIn(inventory, before_check)
        self.assertIn("tcs_writer", before_check.partition(inventory)[2])
        check_scope, freeze, _ = after_check.partition("Freeze the revised source")
        self.assertTrue(freeze)
        self.assertIn("local edits", check_scope)
        self.assertIn("stage transitions", check_scope)

    def test_revision_records_reach_the_writer(self):
        writing = SKILLS / "tcs-writing"
        workflow = (writing / "SKILL.md").read_text().partition("## Coordinate a revision")[2]
        prepare, check, _ = workflow.partition("Freeze the revised source")
        self.assertTrue(check)
        before_edit, _, before_freeze = prepare.partition("edit only the authorized source")
        # Each record has a single owner. Both the coordinator and its users
        # must link to the owner's instructions before the source is frozen.
        for record, readers in (
            ("PROJECT-BRIEF.md#terminology", ("WRITER.md", "LANGUAGE_EDITOR.md")),
            ("WRITER.md#working-definition-inventory", ("PROJECT-BRIEF.md", "SCIENTIST.md")),
            ("SCIENTIST.md#algorithmic-status", ("WRITER.md",)),
        ):
            with self.subTest(record=record):
                self.assertIn(record, before_edit)
                for reader in readers:
                    self.assertIn(record, (writing / "references" / reader).read_text())
        self.assertIn("terminology", before_freeze)
        self.assertIn("definition", before_freeze)
        self.assertIn("WRITER.md#algorithms-before-correctness-proofs", before_freeze)

    def test_local_edits_trigger_all_applicable_consistency_checks(self):
        writing = SKILLS / "tcs-writing"
        workflow = (writing / "SKILL.md").read_text().partition("## Coordinate a revision")[2]
        # A reference supplied for initial drafting alone cannot trigger a
        # recheck of unchanged passages after the writer edits the source.
        checks = workflow.partition("edit only the authorized source")[2].partition(
            "Freeze the revised source")[0]
        for brief, heading, coverage in (
            ("WRITER.md", "Make mathematical types recognizable", "type or role"),
            ("PROJECT-BRIEF.md", "Terminology", "superseded synonyms"),
            ("WRITER.md", "Working definition inventory", "direct and indirect uses"),
            ("SCIENTIST.md", "Algorithmic status", "indirect callers"),
        ):
            with self.subTest(rule=heading):
                anchor = heading.lower().replace(" ", "-")
                self.assertIn(f"](references/{brief}#{anchor})", checks)
                text = (writing / "references" / brief).read_text()
                section = text.partition(f"### {heading}\n")[2].partition("\n#")[0]
                self.assertIn("throughout the manuscript", section)
                self.assertIn(coverage, section)
        local, transition, full = checks.partition("stage transitions")
        self.assertTrue(transition)
        self.assertIn("local edits", local)
        self.assertIn("unchanged passages", local)
        self.assertIn("all four", full)

    def test_discovery_boundaries(self):
        neighbors = {
            "proof-search": ["mathematical-structure"],
            "mathematical-structure": ["proof-search", "mathematical-exposition"],
            "mathematical-exposition": ["mathematical-structure", "tcs-writing"],
            "tcs-writing": ["mathematical-exposition", "mathematical-typesetting"],
            "mathematical-typesetting": ["tcs-writing"],
        }
        for skill, others in neighbors.items():
            entry = (SKILLS / skill / "SKILL.md").read_text()
            self.assertIn("ROUTING.md", entry)
            description = next(line for line in entry.splitlines() if line.startswith("description:"))
            for other in others:
                self.assertIn(other, description, skill)

    def test_reading_cases_have_answers(self):
        def numbers(name):
            text = (ROOT / "tests" / name).read_text()
            return [int(n) for n in re.findall(r"^(\d+)\. ", text, re.M)]

        cases = numbers("cases.md")
        self.assertEqual(cases, list(range(1, len(cases) + 1)))
        self.assertEqual(cases, numbers("outcomes.md"))
