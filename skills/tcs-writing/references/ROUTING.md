# Choosing a workflow and readers

Use the requested outcome to choose the skill. Keep the author's scope, stage, source restrictions and edit permissions. An explicit request for one reader gets that reader alone. When several readings are requested, combine only the relevant assignments. A question about the existing argument generally needs just an answer. If two requests are combined, follow the relevant rows in order and reuse completed checks on unchanged material.

## Assignments

The profiles in the third column are required for the stated assignment when delegation is available and permitted. The final column gives the scope and any conditional work. A comparison or review alone leaves the manuscript unchanged. For older prompts, an architect means `tcs_argument` in architecture mode, a proof simplifier means `tcs_searcher` on a simplification route and a typographical copy editor means `tcs_typesetter`.

| Assignment | Skill | Required profiles | Scope and conditions |
| --- | --- | --- | --- |
| Explain an existing choice | none | none | Answer from the text. Ask only if unresolved ambiguity would change the task. |
| Discover a proof or counterexample | `proof-search` | `tcs_searcher`, `tcs_auditor` | Full round by default. Resume unfinished routes on follow-up. |
| Find a simpler proof | `proof-search` | `tcs_searcher`, `tcs_auditor` | For each serious candidate add `tcs_argument` in progression mode and `tcs_student` before recommending adoption. |
| Compare supplied proofs | `mathematical-structure` | `tcs_auditor`, `tcs_argument`, `tcs_student` | Check the mathematics, progression and reconstruction separately. |
| Reconstruct from statements | `mathematical-structure` | `tcs_argument` | Architecture mode. Obtain the reconstruction before disclosing proofs. |
| Verify a supplied lemma | `mathematical-structure` | `tcs_auditor` | Give the statement and dependencies first. |
| Assess motivation and order | `mathematical-exposition` | `tcs_argument` | Progression mode. Read in order, including the proof. |
| Check precision or redundant concepts | `mathematical-exposition` | `tcs_precision` | Check meanings, witnesses and uses in the existing text. |
| Review the full mathematical exposition | `mathematical-exposition` | `tcs_argument`, `tcs_precision` | Independent progression and precision readings. |
| Ask for a student reading | `tcs-writing` | `tcs_student` | Specify developmental reading, independent comparison or independent manuscript reading. |
| Review language and authorial idiom | `tcs-writing` | `tcs_language_editor` | Use agreed samples. Give recommendations only. |
| Write an expert note | `tcs-writing` | `tcs_scientist`, `tcs_writer` | Apply the [expert note criteria](STAGES.md#expert-note). For a review of the argument and readability use `tcs_argument` in progression mode and `tcs_student` with the agreed specialist background. Respect narrower review requests. |
| Structure a note | `tcs-writing` | `tcs_scientist`, `tcs_argument`, `tcs_writer`, `tcs_auditor` | Architecture mode, then verify the structured proof. Stop at the agreed stage. |
| Expand a verified proof | `tcs-writing` | `tcs_scientist`, `tcs_writer`, `tcs_student` | Developmental reading during expansion. For final full-paper acceptance also run the complete paper review. |
| Integrate an approved argument | `tcs-writing` | `tcs_scientist`, `tcs_writer` | Recheck affected passages with relevant readers. Audit new pivotal claims with `tcs_auditor`. |
| Referee a fixed manuscript | `tcs-writing` | `tcs_reviewer` | Independent assessment of the fixed text and any appendices. |
| Review a complete paper | `tcs-writing` | `tcs_scientist`, `tcs_student`, `tcs_reviewer`, `tcs_language_editor` | Independent student and referee first readings. Review idiom after scientific and reader checks. |
| Plan a tool paper | `tool-papers` | `tcs_evidence`, `tcs_story` | Settle the outline with the authors before drafting. Check which claims the data supports. |
| Draft or revise a tool paper | `tool-papers` | `tcs_writer`, `tcs_evidence` | Work from the agreed outline or editor's note. Check changed claims. Add `tcs_graphics` when figures are in scope. |
| Review a tool paper | `tool-papers` | `tcs_outsider`, `tcs_tool_reviewer`, `tcs_evidence`, `tcs_story`, `tcs_graphics`, `tcs_language_editor` | Independent readings of one revision, condensed into an editor's note. Add `tcs_typesetter` for the final layout. |
| Ask for an outsider reading | `tool-papers` | `tcs_outsider` | Supply only the rendered paper, background and brief. |
| Referee a tool paper | `tool-papers` | `tcs_tool_reviewer` | Apply the venue's call for tool papers to the fixed text and appendices. |
| Assess the story of a tool paper | `tool-papers` | `tcs_story` | Read the outline or the complete paper in order. |
| Check measurements | `tool-papers` | `tcs_evidence` | Compare the text and figures with the record and data. No new experiments unless assigned. |
| Design data figures | `tool-papers` | `tcs_graphics` | Draft in a separate directory. Integrate only when authorized. |
| Inspect rendered mathematics | `mathematical-typesetting` | `tcs_typesetter` | Inspect source and pages. Repair only when authorized. |
| Build an artifact | `mathematical-typesetting` | `tcs_build` | Compile the requested output. Visual review requires a separate request. |

## Resolve overlaps

- **Can we dispense with this definition?** A name that duplicates a formula calls for precision review. A proposed replacement with a proof calls for comparison. Finding a way to remove a mathematical dependency calls for search.
- **Is the structure clear?** Use architecture for what follows from statements alone, progression for why the written argument takes this route, and a student for what the intended reader understands on first encounter.
- **Is this a tool paper?** Use `tool-papers` when the main claims concern an implementation and its measured behavior. A theory paper with a supporting experiment stays with `tcs-writing`. Ask `tcs_evidence` to check the experiment if needed.
- **Use our usual framework.** Recover the task and active scope from the request and prior work. Resume the same open question unless directed otherwise. A standalone question about a symbol triggers no search.
- For an authorized manuscript edit assign one `tcs_writer`. A local wording correction need only involve the affected reader. A build or layout request has its own scope.

## Delegation

Use the exact installed identifiers. Give each agent its individual brief, mode, materials, revision, scope and return criteria. Each installed profile names its own brief. Keep workflow instructions with the coordinator. The coordinator owns orchestration. Keep the continuing scientist's record separate from initial independent readings. Collect reports before sharing other verdicts. State the profiles actually used, any substitutions and any missing checks. If the user forbids delegation or a profile is unavailable, respect that limit, disclose it and label local checks as self-checks. Never claim independence for a simulated role.

Give `tcs_argument` architecture and progression assignments in fresh contexts if both assessments must be independent. A complete comparison can be reused for the same arguments, dependencies, scope and audience. Recheck changed parts. Comparison of proposals cannot substitute for checking the actual revision.
