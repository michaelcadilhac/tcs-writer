# tcs-writer

Writing and independent review of theoretical computer science papers. Start with a specialist's note, expose the logical structure, complete the proofs and develop the exposition at the pace you choose. Each pass can also run on its own. The default full-paper reader is a first-year TCS doctoral student oriented toward ICALP Track B. These are working preferences, independent of venue rules.

A **skill** is a procedure for a task. A **role** describes the responsibility of a reader or writer. An **agent** is a model instance assigned that responsibility. The **harness** coordinates their inputs, revision order and acceptance checks. This repository supplies instructions and optional agent settings. The client performs delegation.

## Choose a workflow

| Skill | Use |
| --- | --- |
| [proof-search](skills/proof-search/SKILL.md) | Find a new argument, construction or counterexample. |
| [mathematical-structure](skills/mathematical-structure/SKILL.md) | Reconstruct from statements, verify a claim or compare supplied arguments. |
| [mathematical-exposition](skills/mathematical-exposition/SKILL.md) | Assess progression, motivation and precision in a written argument. |
| [tcs-writing](skills/tcs-writing/SKILL.md) | Write in [stages](skills/tcs-writing/references/STAGES.md), coordinate manuscript review or request a specific student, referee or language reading. |
| [tool-papers](skills/tool-papers/SKILL.md) | Plan, draft or review a paper about an implemented tool and its measurements, in [rounds](skills/tool-papers/references/ROUNDS.md) of independent readings. |
| [mathematical-typesetting](skills/mathematical-typesetting/SKILL.md) | Build an artifact or inspect source and rendered pages together. |

Use the [assignment table](skills/tcs-writing/references/ROUTING.md) for required profiles, optional checks and ambiguous requests. A question about a passage normally calls for an answer alone. A [comparison before adoption](skills/proof-search/references/AUDIT.md#compare-simplifications-before-adoption) separates proof validity, mathematical motivation and what the reader can reconstruct.

## Install

For a manuscript that uses the full research profile, [pin a Git submodule](#pin-a-git-submodule). This keeps the six skills and sixteen profiles on the same revision. For a single skill, a user-wide installation or the routine profile, use the [copy installer](#install-copies). Choose one method per project to avoid duplicate skills and role names.

### Pin a Git submodule

Use a checkout that supports symbolic links. Run the following once from the manuscript repository root. If you already have copies, follow the migration instructions below first.

```sh
git submodule add https://github.com/michaelcadilhac/tcs-writer.git tools/tcs-writer
mkdir -p .agents/skills .codex/agents
ln -s ../../tools/tcs-writer/skills .agents/skills/tcs-writer
ln -s ../../tools/tcs-writer/profiles/codex .codex/agents/tcs-writer
git add .gitmodules tools/tcs-writer .agents/skills/tcs-writer .codex/agents/tcs-writer
git diff --cached --submodule=short
git commit -m "Pin tcs-writer skills and research profiles"
```

Both links are relative to their containing directories. Leave unrelated skills and agents beside them. Codex discovers the original names recursively, so a prompt can still request `tcs_student`. The links expose the [research settings](MODELS.md) directly.

**Migrating from copies.** Compare the installed skill folders and agent TOMLs with the intended revision. Preserve any local changes and remove only the copies owned by tcs-writer. Check that neither link destination already exists. Update project instructions and Markdown links, for example from `.agents/skills/tcs-writing/SKILL.md` to `.agents/skills/tcs-writer/tcs-writing/SKILL.md` and from `.codex/agents/tcs_student.toml` to `.codex/agents/tcs-writer/tcs_student.toml`. Commit the removal of the old copies with the new links. Fork or start a new conversation after this move.

### Clone and update

Clone the manuscript with `git clone --recurse-submodules`, or run the following from an existing checkout. Repeat after pulling a change to the pin or switching to another manuscript revision.

```sh
git submodule update --init --recursive -- tools/tcs-writer
```

This checks out the commit recorded by the manuscript. Until the submodule is initialized both links are dangling. Review the project and its configuration before marking it trusted in Codex. For remote work, check trust and symlink support on the host running Codex.

To adopt the latest upstream revision deliberately, start from the current pin with a clean submodule. Review the changes, including any new roles, before committing the new pin in the manuscript repository.

```sh
git submodule update --remote --checkout -- tools/tcs-writer
git diff --submodule=log -- tools/tcs-writer
git add tools/tcs-writer
git commit -m "Update tcs-writer"
```

To try a specific release, fetch the submodule and check out the desired commit there instead of using `--remote`. The links stay fixed. Commit only the new pin for a routine update. To return to the recorded revision before staging, run the initialization command again.

### When to fork a conversation

A new conversation or a fork of the current one on the same server picks up the full set of profiles. **Fork to keep the discussion and refresh the profiles** after adding, removing, renaming or moving agent files, changing descriptions, or switching installation methods. A daemon restart is unnecessary for a fork.

| Change | What to do |
| --- | --- |
| Skill instructions or reference files | Ask the reader to reopen the changed files. New skills appeared on the next turn in testing. |
| Model or reasoning effort in an existing profile at the same path | Check the advertised settings on the next turn. Fork if stale. |
| Agent names, descriptions, file paths or membership of the collection | Fork or start a new conversation before delegating. |
| Agent developer instructions | Fork as a precaution. Live reloading of those instructions was not tested. |

To verify discovery, ask Codex to list the currently available skills and the roles, models and efforts exposed by `spawn_agent`, without launching any agents. Check all six skills and sixteen research profiles. If an existing conversation must keep its original ID, restarting the host's Codex app server and resuming that conversation also refreshed the list in testing. Let other work finish first.

These observations come from Codex 0.177.3 with `multi_agent_v2` enabled. Reconnecting to a loaded thread, reloading skills and requesting a configuration reload left the old role list in place. The checks inspected the model-visible tool definitions. They did not exercise running agents.

### Install copies

Clone this repository beside your project. You can simply point an assistant to the relevant `SKILL.md` in this checkout. For [skill discovery](https://developers.openai.com/codex/skills/) use the installer from the checkout with Python 3.11 or later, standard library only. Choose one of these alternatives.

```sh
# Preview a full installation in an existing manuscript directory.
python3 install.py --project ../paper --profile research --dry-run

# Install all six skills and optional research agents.
python3 install.py --project ../paper --profile research

# Install only one skill in another project.
python3 install.py --project ../other-paper mathematical-exposition

# Install all skills for your account, without custom agents.
python3 install.py --user
```

The installer copies skills into `.agents/skills/` under the selected directory or home. Omit `--profile` to keep existing agent settings. With the full collection, `--profile research` or `--profile routine` also copies sixteen role files to `.codex/agents/`. See [models and effort](MODELS.md). Start a new session in the project and check the skills and agents available there. For a single skill, copying its folder manually also works.

The installer refuses existing destinations. Avoid duplicate skill names across scopes. The installer leaves the paper's instructions, model defaults and manuscript untouched. Existing prompts pointing at [AGENTS.md](AGENTS.md) still route manuscript work to the writing skill. The individual role briefs live inside their skills.

### Updating an earlier copy installation

The exposition skill is now `mathematical-exposition`. Update existing prompts and both reader profiles (`tcs_argument` and `tcs_precision`) together with the skills. Retire the previous exposition directory after checking for local changes. Compare a fresh install in a temporary directory with the installed files. Preserve customizations and unrelated agents. After confirming the files belong to the earlier distribution, retire its obsolete profiles and replace the old typesetting brief `COPY_EDITOR.md` with `TYPESETTER.md`.

| Old profile | Current assignment |
| --- | --- |
| `tcs_architect` | `tcs_argument` in architecture mode, with statements only |
| `tcs_simplifier` | `tcs_searcher` with the simplification assignment |
| `tcs_copy_editor` | `tcs_typesetter` for rendered mathematics |

For an ordinary argument reading use `tcs_argument` in progression mode. A missing profile or unavailable delegation must be disclosed. Individual skills can still be installed without profiles.

## First requests

> Use $mathematical-structure to compare these supplied proofs. Ask `tcs_auditor` to verify them, `tcs_argument` to compare their progression and `tcs_student` to reconstruct each. Report before editing.

> Use $mathematical-exposition for `tcs_argument` alone. Identify the first point at which the next choice lacks motivation.

> Use $proof-search for a full round. Find a direct termination argument or a counterexample to the proposed bound. Keep the hypotheses fixed, have the pivotal claims independently checked and leave the manuscript unchanged.

> Use $mathematical-structure to reconstruct the argument from the statements, then compare with the proofs. Report only.

> Use $tcs-writing to turn note.tex into structured.tex. Stop at the structured note. Preserve the order and flag missing arguments. Leave note.tex intact.

> Use $mathematical-exposition to assess the introduction against the proofs. Give me independent readings from `tcs_argument` in progression mode and `tcs_precision`. Do not edit.

> Use $tcs-writing for a complete review of this paper with `tcs_scientist`, independent `tcs_student` and `tcs_reviewer`, followed by `tcs_language_editor`. Use the supplied project brief.

> Use $tcs-writing for a language edit of Section 3. Flag stock phrasing and check vocabulary against the supplied samples. Report suggestions only.

> Use $tool-papers to review this tool paper. Give `tcs_outsider` the PDF alone. Collect all reports, then write an editor's note of at most ten items. Do not edit.

> Use $mathematical-typesetting to inspect the rendered pages around the changed theorem. Report layout problems only.

The [worked sequence](examples/staged-writing.md) shows when to stop and what to provide to each reader. The shared writing standards are in [WRITER.md](skills/tcs-writing/references/WRITER.md). The [profile files](profiles/codex) identify the brief to give each reader. The coordinator uses the skill entry points.

## Maintenance

Run `python3 -B -m unittest discover -s tests` and follow the [behavioral evaluation guide](tests/README.md) when changing a workflow. Keep research records and manuscript-specific instructions in the manuscript's own repository.
