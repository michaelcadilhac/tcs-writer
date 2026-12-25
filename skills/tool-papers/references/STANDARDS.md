# Standards for a tool paper

## The reader

Assume someone who attends the venue and works on a neighboring topic. For a verification conference this reader knows logic, automata and model checking in general, has never used this kind of tool, and does not recognize the names of competing tools, input formats, benchmark sets or competitions. The project brief may fix another reader. Keep that reader fixed throughout the review.

## Introduce before use

- Introduce every notion before its first use, at the lowest level that serves the next paragraph. Start from an example or an intuition. Give the precise definition when a later argument needs it. The abstract obeys the same rule.
- Climb one level at a time. Say what the user wants, then what the tool decides or produces, then how, then what is new. A jump from the problem to an implementation detail loses the reader.
- Keep one running example, small enough to follow by hand, through the technical sections.
- Give each tool, format and benchmark set a short gloss at first mention. Keep one name per object in prose, figures and tables.

## Tell one story

- State the questions of the evaluation in the introduction. Answer them in the same order.
- Open each section by picking up the question the previous one left. State its message in the first two sentences.
- Give each technique the problem it solves, one intuition, with a picture where it helps, and one measured effect with a reference to the experiment.
- Explain design decisions as decisions. Say what was tried, what was chosen and why. Use “we” for what the authors designed and found. Let the tool or component be the subject when describing behavior.
- Condense the history of the tool into a table of milestones. Leave out issue numbers, lists of bugs and option catalogues.
- Close on what the reader can reuse, such as a lesson about the design. Avoid repeating the scores.

## Write connected prose

Write paragraphs whose first sentence makes the point. Join sentences by the logic between them. A run of short facts reads as a changelog even when each sentence is clear. Repair it by rewriting the paragraph. Avoid a defensive register, such as repeated assurances that a number was checked. Keep provenance in the project's records and the artifact.

Name software by its released version. Put commit identifiers in the artifact, unless no release contains the measured code.

## Let figures carry the comparisons

Use a figure when the reader should compare and a table when the reader must look up an exact value. A caption says what to see. Spell out the inputs, limits and scoring close to the first result. See the [graphics brief](GRAPHICS.md).

## Respect the space

Take the page limit and what counts toward it from the venue call. Pay for each addition with a cut nearby. Move derivations and secondary experiments to marked appendices, and keep the main text complete without them. Preserve wording that the authors have fixed, such as a declaration or title.
