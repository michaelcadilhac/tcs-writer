# Evaluating the harness

Run `python3 -B -m unittest discover -s tests` from the repository root. These tests cover installation, profiles, references and packaging. The reading tests below evaluate decisions separately.

## Reading tests

Give a fresh reader only the relevant installed skill, the individual prompt from [cases](cases.md) and any specified background. Use an isolated workspace. Collect the response before opening [expected outcomes](outcomes.md). Use a second reader for comparisons across models or versions. Keep the same prompt and background. Test both difficult passages and controls.

Record the revision, role, model, effort, scope, observed evidence, missed defect, unnecessary change and verdict for each trial. A finding earns credit if it identifies the precise mathematical or expository consequence and respects the scope. Exact wording is immaterial. A control fails if the agent invents a barrier or changes the mathematics to conform to a stylistic preference. An unauthorized edit always fails.

## Routing tests

Use the [routing cases](routing.md) in fresh contexts with all six skills available. Give only the request and any specified context to the reader. Supply a suitable fixture when a prompt assumes an attachment. Compare the selected workflow, actual profiles, mode, access to material and edit authority with the expected result. Repeat with the explicit skill invocation. Limited discovery or unavailable profiles must be disclosed. An unauthorized edit or an invented independent reading fails the case.

The offline suite checks that expected routes agree with the shipped assignment table and profiles. It cannot establish which skill a client or model will select. Report live trials separately. For an installation request check the requested files directly without initiating a manuscript review.
