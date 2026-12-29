# From a specialist note to a paper

Suppose the author has a short note proving a decision theorem. Keep each request separate. Stop after each deliverable. Supply the approved source, its prerequisites, protected files and scientific record when resuming. Use the recipient's actual tools and file names.

## Writing the expert note

If the argument is supplied in working notes, begin here.

> Use $tcs-writing to write note.tex from the supplied argument. Assume a specialist who knows the problem and the listed background. Show what is constructed, how and why it suffices. Have the argument and readability checked at the expert note stage. Flag unresolved steps. Stop before formal restructuring.

## 1. Expose the logical structure

> Use $tcs-writing and $mathematical-structure. Preserve note.tex and write structured.tex for a specialist new to this proof. Keep the order unless a dependency requires a move. Identify the independent statements, proof boundaries and remarks. Record gaps. Defer the introduction and background. Collect the reconstruction from `tcs_argument` in architecture mode before sharing the proofs. Have the same reader assess the roles of paragraphs and environments in structured.tex.

A useful report might say that the existence argument needs no change, but the algorithm relies on a stopping test mentioned only in a remark. Promote that argument to a lemma and record any missing implication.

## 2. Verify the structured note

> Review structured.tex without editing. Give `tcs_auditor` the exact stopping claim and assumptions. Obtain a proof attempt or counterexample before sharing the author's proof. Trace downstream uses with `tcs_scientist`. Distinguish missing explanations from unsupported claims.

Keep the auditor's first answer. Resolve disputes with explicit derivations. A clean outline can still contain an open claim.

## 3. Complete the mathematics

> Use $tcs-writing to write proof.tex for a researcher in the field. Fill the justified gaps, retain explicit outstanding issues and check the examples and cited results. Have a developmental `tcs_student` compare the proposed explanations. Report changes to the proof, vocabulary and length separately.

A gap that remains open prevents calling the result a complete proof.

## 4. Write for the final reader

> Use $tcs-writing to expand the verified proof into paper.tex for a first-year doctoral student. Check that the introduction stands on its own and that the formal development can be read starting at the preliminaries. Preserve the mathematical vocabulary where possible.

> After scientific and reader checks, have `tcs_language_editor` read paper.tex independently with the project preferences and two representative writing samples. Have `tcs_writer` apply accepted changes before typesetting. Recheck the affected passages.

## 5. Assess the fixed revision

> Use $tcs-writing for a complete review with `tcs_scientist`, an independent `tcs_student` and `tcs_reviewer`, followed by `tcs_language_editor`. Give the student only the reading instructions, prerequisites and actual manuscript. Recheck minor repairs in context. Report actual coverage.

For a paper whose contribution includes a recursive algorithm, the review request could add the following.

> Ask the independent student to stop after the pseudocode and send their reconstruction and a small worked example before reading the proof. Then have the same student finish the reading and report any changes to the reconstruction. Report before editing.

Request $mathematical-typesetting separately for `tcs_build` or `tcs_typesetter` if desired.
