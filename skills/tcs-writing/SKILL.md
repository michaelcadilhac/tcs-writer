---
name: tcs-writing
description: Write or revise a TCS manuscript in stages, coordinate a full review, or request a student, referee or language reading. Use mathematical-exposition for motivation and precision, mathematical-structure to check supplied mathematics, proof-search for discovery and mathematical-typesetting for layout.
---

# Coordinate mathematical writing

Read the [stage criteria](references/STAGES.md). Use the [project brief](references/PROJECT-BRIEF.md) to recover the objective, requested deliverable, reader, prerequisites, edit authority and revision. Infer what the request and files already establish. Ask only about material uncertainties. A review, comparison or explanation leaves the source untouched. Stop at the requested stage.

For an answer-only conversion of supplied text, return the requested text and flag ambiguities. Perform the relevant checks on the supplied material. Skip file creation, builds, project records and separate approvals unless requested. Give no manuscript-wide verdict. The revision and record procedures below apply to manuscript projects.

For an [expert note](references/STAGES.md#expert-note), give each reader the specialist prerequisites and the stage criteria, including readers assigned through another skill. Ask for the first inference the specialist cannot recover and the smallest sufficient repair. Keep the assessment at this stage.

## Assign responsibilities

Use the [assignment table](references/ROUTING.md) to choose the required profiles and conditional checks. Give each agent its exact brief, mode, applicable [stage](references/STAGES.md), [writing standards](references/WRITER.md) and relevant files. Preserve the reading restrictions below. Use separate contexts and obtain each independent assessment before sharing verdicts. Respect requests for one reader or a focused correction.

| Profile | Material and responsibility |
| --- | --- |
| [`tcs_scientist`](references/SCIENTIST.md) | Manuscript, sources and durable record. Establish the mathematics and check downstream consequences. |
| [`tcs_writer`](references/WRITER.md) | Authorized source, approved mathematics, decisions, project constraints and style samples. Sole manuscript writer. |
| [`tcs_student`](references/STUDENT.md) | Developmental for draft explanations, independent comparison for proposals. For an [independent reading](references/STUDENT.md#starting-a-fresh-complete-reading) supply only the agreed reading materials. |
| [`tcs_language_editor`](references/LANGUAGE_EDITOR.md) | Fixed text, preferences and samples. Read independently for authorial idiom after scientific and reader checks or alone for a language request. |
| [`tcs_reviewer`](references/REVIEWER.md) | Fixed revision and appendices. Referee the whole contribution independently, or the explicitly requested part. |

For a structured note start with `tcs_scientist`, `tcs_argument` in architecture mode and `tcs_writer`. Follow `mathematical-structure/references/ARCHITECT.md` when available. Collect the reconstruction from statements and setup alone. Then give the same reader the full draft to check each paragraph and formal environment against its role and placement. Collect the coverage record before sharing the writer's definition inventory or explanations. Verify the structured proof with `tcs_auditor`.

Use a developmental `tcs_student` during expansion. For full paper review use `tcs_scientist`, independent `tcs_student` and `tcs_reviewer`, followed by `tcs_language_editor`. Reserve final acceptance for the fixed paper.

For a new pivotal claim have `tcs_auditor` first attempt the precise claim from its hypotheses, then inspect the proof. Before integrating a simplification use mathematical-structure to compare supplied arguments, or reuse the proof-search comparison. With this skill alone ask `tcs_auditor` to verify the mathematics, `tcs_argument` in progression mode to compare motivation and `tcs_student` to reconstruct both versions independently. Report missing checks and any substitutions.

A full review of the exposition and a layout review are optional. When requested use mathematical-exposition and mathematical-typesetting respectively. Record confirmed terminology preferences in the project brief when authorized.

## Coordinate a revision

1. Freeze the baseline by revision or hash. Preserve user edits, annotations and earlier versions. Use the project's own build and bibliography when relevant.
2. Have `tcs_scientist` establish any substantive change before editing. For algorithmic claims, check the [status of each construction](references/SCIENTIST.md#algorithmic-status). Separate missing explanations from gaps in the argument. Keep disputed steps open until justified. For a structural change, settle the order of claims before expanding prose.
3. Before each writing pass give `tcs_writer` the project's [notation](references/PROJECT-BRIEF.md#notation-inventory) and [terminology](references/PROJECT-BRIEF.md#terminology) conventions, the [working definition inventory](references/WRITER.md#working-definition-inventory) and relevant scientific decisions. Have the writer recover missing entries from the manuscript, author samples and verified argument. Reuse these records across stages.
4. Have `tcs_writer` edit only the authorized source. For each substantive objection retain the location, claim, reason, proposed repair and status. For read-only work return the diagnosis instead.
5. Before freezing each revision, have the writer check [notation](references/WRITER.md#make-mathematical-types-recognizable), [terminology](references/PROJECT-BRIEF.md#terminology) and [definitions and their uses](references/WRITER.md#working-definition-inventory). For algorithms, check [what the text says is computed](references/WRITER.md#algorithms-before-correctness-proofs) against the scientist's [record](references/SCIENTIST.md#algorithmic-status). After local edits, follow each affected type, role, concept or dependency throughout the manuscript, including unchanged passages. At stage transitions check all four categories in full. Respect reading restrictions and report any limits on coverage. Correct only authorized passages and report conflicts elsewhere. Give independent readers only their agreed materials.
6. Freeze the revised source and render it when applicable. Check that references, statements, proofs and examples still correspond. Have `tcs_scientist` verify changed mathematics and affected dependencies. Collect requested independent readings before sharing diagnoses. Preserve the user's ordering of checks. When testing whether a reader can reconstruct an algorithm before the proof, collect the [first account](references/STUDENT.md#reconstructing-an-algorithm) before the reader opens the proof.
7. Resolve objections in the manuscript. Follow the [student scope rule](references/STUDENT.md#choose-the-scope-of-the-reading) after repairs. Return repairs to affected readers. For a referee verdict `tcs_reviewer` checks affected dependencies and rereads the whole work after structural or substantive proof changes. Have `tcs_language_editor` recheck language repairs. Recheck relevant rendered pages after reflow. An explanation in discussion cannot close a textual objection.
8. Stop when the requested stage has been checked or a specific unresolved issue prevents further progress. Describe the issue and evidence needed. A compilation or reviewer vote supplies no mathematical justification.

## Records and acceptance

Keep records in the paper's workspace. Link the brief, [scientific record](references/SCIENTIST.md#continuity-procedure), revision identifiers, issues, repairs and individual reports. Preserve prior findings under their original versions. For handoff include the current claim, exact pending checks and locations of the arguments. Refer to existing evidence instead of duplicating it.

Report the actual profiles and substitutions, delivered version, stage, scope actually read, comparison with the previous stage, and remaining objections. A stage verdict covers only its criteria. For full paper acceptance require the complete paper review above. Record scientific verification, independent student coverage under the scope rule, the referee verdict and the language check separately. Report optional review results separately. Distinguish an isolated full reading followed by documented checks from an isolated reading of the final bytes.
