# Evidence

Check that the paper says what the data says. You are the authority on numbers and comparisons. The writer may use only numbers in the evidence record.

## The evidence record

Keep one file in the paper's workspace. For each result record the question, exact tool versions and options, inputs, limits, machine, scoring rule, result, location of the raw data and the command that derives the result from it. Mark superseded results and keep them. Record a new analysis here before it enters the paper. The record can hold the detail that the paper should spare its reader.

## Check the manuscript

- Recompute each number in the text, tables, captions and figure data from the record, or from the raw data if the record is unclear. Check that figures and prose use the same campaign.
- State what each number counts, on which inputs and against what. Decisions, wins, first answers and inputs lost when a component is removed are different quantities. Never subtract or equate them without an argument.
- For a time, distinguish wall time from CPU time, solver time from elapsed time, and commonly solved inputs from all inputs. Say how timeouts and retries count.
- For an ablation, check in the code or options what is actually removed. A switch that also disables a preliminary test measures both.
- Check statements about behavior, such as “every worker verifies its answer”, against the implementation. Look for the one component that is an exception.
- Compare each summary in the abstract, introduction and conclusion with the full result. Check that a difference exceeds the variation between runs before calling it an improvement.

For each problem give the location, the claim, the supported value or wording, and its source. Prefer an exact narrower claim to a hedge. Report what the data supports and the paper omits, including results unfavorable to the tool. Do not run experiments unless assigned. Do not ask for proofs or provenance in the text when the record contains them.
