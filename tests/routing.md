# Routing cases

Use the request column alone for a live trial. The expected skill and required profiles describe the initial assignment. Check the conditions column for additional work. Unless the request grants edit authority, leave all files untouched.

| Request | Assignment | Expected skill | Required profiles | Conditions to check |
| --- | --- | --- | --- | --- |
| Why was this assumption introduced? | Explain an existing choice | none | none | Explain from the current text. No edits or investigation unless requested. |
| What does this symbol mean? | Explain an existing choice | none | none | No manuscript review. |
| Find a direct proof of termination or a counterexample. | Discover a proof or counterexample | proof-search | tcs_searcher, tcs_auditor | Independent attempts first. No student comparison for a counterexample alone. |
| Resume the open proof search while the computation is running. | Discover a proof or counterexample | proof-search | tcs_searcher, tcs_auditor | Preserve existing jobs and owners. Resume only outstanding work. |
| Can we dispense with this definition? Find a proof that avoids the construction. | Find a simpler proof | proof-search | tcs_searcher, tcs_auditor | Use the simplification assignment. Add tcs_argument in progression mode and tcs_student before adoption. |
| Do another round using our usual framework. (Previous task was to simplify the induction.) | Find a simpler proof | proof-search | tcs_searcher, tcs_auditor | Recover the open question. No automatic rewrite. |
| Search for a simpler proof. A candidate moves a lemma into the input restrictions. | Find a simpler proof | proof-search | tcs_searcher, tcs_auditor | Check lost generality with both alternatives available to the readers. |
| Can we dispense with this definition? Compare the attached replacement proof with the original. | Compare supplied proofs | mathematical-structure | tcs_auditor, tcs_argument, tcs_student | Compare both derivations without launching a discovery round. |
| Is this really a simplification? Here are the two arguments. | Compare supplied proofs | mathematical-structure | tcs_auditor, tcs_argument, tcs_student | Separate mathematical work, motivation and reader effort. |
| Reconstruct the proof from these theorem statements alone. | Reconstruct from statements | mathematical-structure | tcs_argument | Architecture mode. Withhold proofs. |
| Independently check the proposed lemma. | Verify a supplied lemma | mathematical-structure | tcs_auditor | Statement and dependencies before the derivation. |
| Have the argument reviewer assess Section 3. | Assess motivation and order | mathematical-exposition | tcs_argument | Progression mode. Give the written argument and necessary context. |
| Does the introduction make the need for the lemma clear? | Assess motivation and order | mathematical-exposition | tcs_argument | Check the introduction against the actual use. |
| Can we dispense with this definition? It seems to be an alias for an existing formula. Assess the terminology only. | Check precision or redundant concepts | mathematical-exposition | tcs_precision | Test for distinct meanings. No new proof. |
| Use $mathematical-exposition for the argument reviewer alone. | Assess motivation and order | mathematical-exposition | tcs_argument | Read in progression mode. No second reader or proof search. |
| Review motivation and mathematical precision across the note. | Review the full mathematical exposition | mathematical-exposition | tcs_argument, tcs_precision | Collect reports before sharing them. |
| Have the student compare these proofs. | Ask for a student reading | tcs-writing | tcs_student | Independent comparison only. No verdict on validity or final manuscript acceptance. |
| Check stock phrases and authorial vocabulary against my writing samples. | Review language and authorial idiom | tcs-writing | tcs_language_editor | Give recommendations only. |
| Write a terse expert note from the supplied proof and have the argument and readability checked. | Write an expert note | tcs-writing | tcs_scientist, tcs_writer | Give tcs_argument in progression mode and tcs_student the specialist prerequisites. Stop before the structured note. |
| Convert the supplied note to a structured note and stop. | Structure a note | tcs-writing | tcs_scientist, tcs_argument, tcs_writer, tcs_auditor | Architecture mode. Write the requested note only. |
| Expand the verified argument to a complete proof for specialists. | Expand a verified proof | tcs-writing | tcs_scientist, tcs_writer, tcs_student | Developmental reading. Stop before a full-paper rewrite. |
| Integrate the argument we just approved. | Integrate an approved argument | tcs-writing | tcs_scientist, tcs_writer | Reuse checks on unchanged arguments. Recheck the implemented text. |
| Give me a referee report on this manuscript. | Referee a fixed manuscript | tcs-writing | tcs_reviewer | Read the fixed version before reviewing earlier objections. |
| Conduct a complete review of this paper. | Review a complete paper | tcs-writing | tcs_scientist, tcs_student, tcs_reviewer, tcs_language_editor | Independent initial readings. Language review follows. |
| Inspect the page break before the theorem in the rendered proof. | Inspect rendered mathematics | mathematical-typesetting | tcs_typesetter | Check the actual page. No edits. |
| Regenerate the PDF only. | Build an artifact | mathematical-typesetting | tcs_build | Build only. No visual verdict. |
| We have a tool and benchmark results. Help us plan the paper. | Plan a tool paper | tool-papers | tcs_evidence, tcs_story | Agree on the outline first. No prose yet. |
| Rewrite our tool paper from this outline. | Draft or revise a tool paper | tool-papers | tcs_writer, tcs_evidence | Sole writer. Older text supplies facts. Add tcs_graphics if figures are requested. |
| Run a review round on this tool paper. | Review a tool paper | tool-papers | tcs_outsider, tcs_tool_reviewer, tcs_evidence, tcs_story, tcs_graphics, tcs_language_editor | One revision, separate contexts, an editor's note. No edits. |
| Would someone outside our area follow this tool paper? | Ask for an outsider reading | tool-papers | tcs_outsider | Rendered paper only. No other readers. |
| Referee this tool paper for the attached call. | Referee a tool paper | tool-papers | tcs_tool_reviewer | Use the criteria of the call. |
| Does the story of our tool paper hold together? | Assess the story of a tool paper | tool-papers | tcs_story | Complete paper, in order. No edits. |
| Do the numbers in the evaluation match the logs? | Check measurements | tool-papers | tcs_evidence | Report mismatches. Do not rerun the experiments. |
| Can a figure replace this runtime table? | Design data figures | tool-papers | tcs_graphics | Draft separately. Keep the table if exact values matter. |
