---
name: tool-papers
description: Plan, write or review a tool or system paper whose claims rest on an implementation and measurements. Covers outsider, referee, evidence, story and data-graphics readings. Use tcs-writing for a theory manuscript or a language reading alone, and mathematical-typesetting for layout.
---

# Coordinate a tool paper

A tool paper asks a reader to learn what a system does, why anyone needs it, what is new and whether it works. Few readers in the room have used such a tool. Write for them. The [standards](references/STANDARDS.md) state the reader, the order of explanation and the use of measurements.

Recover the venue call, page limit, edit authority, current source and author decisions from the project. Ask only about material uncertainties. A review leaves the source untouched. Stop at the requested step. If the assignment is ambiguous, consult `tcs-writing/references/ROUTING.md` when installed.

## Assign responsibilities

| Profile | Material and responsibility |
| --- | --- |
| [`tcs_outsider`](references/OUTSIDER.md) | The rendered paper alone. Restate it at three points and report where understanding stalls. Takes the place of the first-year student reading. |
| [`tcs_tool_reviewer`](references/TOOL_REVIEWER.md) | Fixed revision, appendices and venue call. Referee it as a tool paper. |
| [`tcs_evidence`](references/EVIDENCE.md) | Manuscript, figure data and evidence record. Check each number, comparison and statement about the tool's behavior. |
| [`tcs_story`](references/STORY.md) | The outline, or the outline and complete paper. Check the shape of the story, precision and flow. |
| [`tcs_graphics`](references/GRAPHICS.md) | Manuscript and data. Propose and draft figures that carry the comparisons. |
| `tcs_writer` | Outline, standards, evidence record and editor's note. Sole manuscript writer. |
| `tcs_language_editor` | Final wording, in one sitting. Uses the authors' samples, preferably tool papers. |

The last two profiles belong to tcs-writing. Tell them that the standards here fix the audience and the structure, while the language rules of `tcs-writing/references/WRITER.md` still apply. For a theorem or proof that the paper relies on, use mathematical-structure as well.

The coordinator is also the editor. The editor reads every report and decides what the paper needs. Readers report to the editor. The writer works from the editor's note.

## Work in rounds

Follow the [round procedure](references/ROUNDS.md). In short:

1. **Plan.** Agree on the [outline](references/ROUNDS.md#the-outline) with the authors before any prose. Collect the measurements in the [evidence record](references/EVIDENCE.md#the-evidence-record).
2. **Draft.** Have `tcs_writer` write from the outline while `tcs_graphics` drafts the figures. Treat an older manuscript as a source of facts and wording. Write new prose.
3. **Review.** Run independent readings of one fixed revision. Condense them into an [editor's note](references/ROUNDS.md#the-editors-note) of at most ten items. Revise. Two or three rounds usually suffice.
4. **Polish.** Check the language, the rendered pages, the figures and the numbers once more. Then hand the draft to the authors.

Use only the readers a request needs. A question about one figure needs no panel.

## Report

Name the profiles used, substitutions, revision, scope, unresolved issues and author decisions still needed. Local checks cannot supply independent verdicts. Leave the choice of algorithms, experiments and claims with the authors. Reviewers of the text have no authority over the code.
