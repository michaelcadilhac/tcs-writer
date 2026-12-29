# Stages of a mathematical manuscript

Choose the requested endpoint. An existing manuscript may enter at any stage. A local edit keeps its stage. Use the full-paper audience for a paper unless the author specifies otherwise. Fix the prerequisites before review. Never raise them retroactively to excuse a missing explanation.

## Expert note

Write for a specialist who knows the problem and the agreed background but has never seen this proof. The reader should be able to reconstruct the argument from the note alone.

- Lead with the result, its hypotheses and what it lets us do. Organize the note around the objects constructed, how they are obtained and why they suffice. Let the step that needs an object motivate its definition. A short heading, a formula or a few words can supply the reason.
- Use established vocabulary without reteaching the prerequisites. Define every new object and nonstandard convention before use. Bind the variables and show which choices depend on which inputs. Prefer a short, meaningful expression to an alias. Use the [notation test](WRITER.md#when-to-introduce-notation) to keep names that expose a relationship or simplify the hardest calculation.
- Give the decisive steps once. Preserve the invariant, witness choices or decrease on which the proof turns. For an algorithm, distinguish what is computed from what is used only to prove correctness or termination. Let the reader supply routine deductions. If a step takes a new idea, supply it or mark the precise gap.
- Prefer a direct calculation or a terse proof hint when it carries the argument. Omit routine derivations, repeated summaries and historical discussion. Add an example or overview only if it explains a necessary choice more economically. Formal theorem environments and full sentences throughout are optional.

Stop when a specialist can recover the construction and justify its critical steps. Preserve any explicit limits on what has been proved. Leave formal restructuring, proof completion and teaching the subject to their respective stages.

## Structured note

A specialist new to this proof should be able to reconstruct its architecture by reading the statements in order.

1. Extract the objective, definitions, claims, applications and dependencies from the note. Mark each substantive claim with its proof location or its unresolved status.
2. Preserve mathematical order and notation. Justify any move by a dependency or a documented failure of understanding. State hypotheses, types and quantifiers where their scope begins.
3. Use theorem environments for main results, lemmas for reusable steps, proofs for supplied arguments, and remarks for observations the argument can spare. Distinguish corollaries, definitions and examples where useful. Keep one-off choices in prose. Label sketches and locate missing reasoning explicitly.
4. Run both passes of the [structural assessment](ROUTING.md). From the statements alone, can the reader identify the central claim, explain the purpose of each section and trace how the main result follows? Then check the roles and placement of paragraphs and environments in the full draft. Compare against the source for lost hypotheses, enlarged claims or vanished proof obligations.
5. Stop here. Defer background tutorials, a new introduction, historical context and general stylistic expansion. Only introduce terminology needed to express a real distinction.

An explicitly incomplete structured note may pass structural review. Report its gaps separately. Do not claim that the proof has been verified.

## Complete proof

A researcher in the field should be able to verify each implication from the text and stated prerequisites. Supply the deferred arguments. Check citations where used, witness dependencies, constructions, termination and examples. For consequential changes challenge the statement independently. A critical missing proof blocks completion. Preserve the statement order when possible and check the architecture again after any change to the mathematics.

## Full paper

Default reader is a first-year theoretical computer science doctoral student oriented toward ICALP Track B. Explain specialist background beyond the agreed prerequisites. Develop the motivation, relation to prior work, examples, overview and significance around the established proof. Apply the full writing standards. Require the reader to understand the purpose of each step on first encounter. Verify the actual introduction against the final argument.

## Comparing stages

In the handoff identify changes in three separate dimensions.

- Mathematics. Which claims, hypotheses, objects or proof dependencies appeared or disappeared? Which facts still require proof?
- Exposition. Which names, symbols, viewpoints, reminders and examples were introduced? What difficulty does each material addition resolve?
- Length. Compare pages under comparable formatting, or report source counts and layout changes separately. Explain where expansion occurred and why.

A new mathematical mechanism during an expository pass merits scientific review. A shorter text can still demand more prerequisites.
