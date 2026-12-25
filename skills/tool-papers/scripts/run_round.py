"""Run independent readers in parallel through the Codex command line.

The assignment is a TOML file. Paths are relative to it.

    common = "Revision 3. The declarations are settled. Report findings only."
    [[reader]]
    profile = "tcs_outsider"
    files = ["paper.pdf"]
    task = "Your background is software model checking."

Each reader starts in a new directory under OUTPUT holding copies of its brief
and files. Reports go to OUTPUT/<profile>.md after every reader has finished.
"""
import argparse
from pathlib import Path
import re
import shutil
import subprocess
import tomllib

SKILLS = Path(__file__).resolve().parents[2]


def agents_directory():
    for path in (SKILLS.parent / "profiles" / "codex", SKILLS.parents[1] / ".codex" / "agents"):
        if path.is_dir():
            return path


def copy_briefs(task, dest):
    for ref in re.findall(r"[a-z-]+/references/[A-Z_]+\.md", task):
        brief = SKILLS / ref
        links = re.findall(r"\]\(([A-Z_-]+\.md)", brief.read_text(encoding="utf-8"))
        for src in [brief, *(brief.parent / name for name in links)]:
            target = dest / src.relative_to(SKILLS)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, target)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("assignment", type=Path)
    parser.add_argument("output", type=Path, help="new directory for this round")
    parser.add_argument("--agents", type=Path, default=agents_directory(),
                        help="directory of the profile TOML files")
    parser.add_argument("--dry-run", action="store_true", help="prepare directories only")
    args = parser.parse_args()
    if args.agents is None:
        parser.error("no profiles found, pass --agents")
    base = args.assignment.resolve().parent
    plan = tomllib.loads(args.assignment.read_text(encoding="utf-8"))
    names = [reader["profile"] for reader in plan["reader"]]
    if len(set(names)) != len(names):
        parser.error("each profile may appear once per round")
    jobs = []
    for reader in plan["reader"]:
        name = reader["profile"]
        sources = [base / path for path in reader["files"]]
        profile = args.agents / (name + ".toml")
        for path in (profile, *sources):
            if not path.is_file():
                parser.error(f"not a file: {path}")
        if len({path.name for path in sources}) != len(sources):
            parser.error(f"file names must differ: {name}")
        jobs.append((name, tomllib.loads(profile.read_text(encoding="utf-8")), sources,
                     reader.get("task", "")))
    output = args.output.resolve()
    output.mkdir(parents=True)

    running = []
    for name, agent, sources, task in jobs:
        room = output / "readers" / name
        room.mkdir(parents=True)
        copy_briefs(agent["developer_instructions"], room / "skills")
        for src in sources:
            shutil.copyfile(src, room / src.name)
        prompt = "\n\n".join([
            agent["developer_instructions"].strip(),
            "Your briefs are under ./skills. Your reading files are "
            + ", ".join("./" + src.name for src in sources)
            + ". Open these files and briefs, and nothing outside the current directory.",
            plan.get("common", "").strip(), task.strip()])
        (room / "ASSIGNMENT.md").write_text(prompt, encoding="utf-8")
        if args.dry_run:
            continue
        command = ["codex", "exec", "--skip-git-repo-check", "--ephemeral", "--no-read-memories",
                   "-m", agent["model"],
                   "-c", f'model_reasoning_effort="{agent["model_reasoning_effort"]}"',
                   "-s", agent.get("sandbox_mode", "workspace-write"),
                   "-C", str(room), "-o", str(room / "final-message.md"), "-"]
        with (room / "ASSIGNMENT.md").open() as stdin, (room / "run.log").open("w") as log:
            running.append((name, room, subprocess.Popen(command, stdin=stdin, stdout=log,
                                                         stderr=subprocess.STDOUT)))
    failed = []
    for name, room, process in running:
        report = room / "final-message.md"
        if process.wait() or not report.is_file() or not report.stat().st_size:
            failed.append(name)
    for name, room, _ in running:
        if name not in failed:
            shutil.copyfile(room / "final-message.md", output / (name + ".md"))
    if failed:
        raise SystemExit("no report from " + ", ".join(failed) + f", see run.log under {output}")


if __name__ == "__main__":
    main()
