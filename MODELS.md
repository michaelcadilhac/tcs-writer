# Choosing agents

These are suggested starting points for demanding mathematical work. They express a resource preference. Apply the same intellectual and evidence standards regardless of model. Check which models and efforts the current client supports. Report material substitutions, especially when independence is unavailable.

| Assignment | Research profile | Routine profile |
| --- | --- | --- |
| Coordinator (main session) | GPT-6.3 Astra, Extra High | GPT-6.3 Astra, High |
| `tcs_searcher` (including simplification), `tcs_auditor` | GPT-6.3 Astra, Max | GPT-6.3 Astra, Extra High |
| `tcs_scientist`, `tcs_reviewer` | GPT-6.3 Astra, Max | GPT-6.3 Astra, Extra High |
| `tcs_argument` (both modes), `tcs_precision`, `tcs_student`, `tcs_writer`, `tcs_language_editor` | GPT-6.3 Astra, Extra High | GPT-6.3 Astra, High |
| `tcs_typesetter` | GPT-6.3 Astra, High | GPT-6.2 Sol, High |
| `tcs_graphics` | GPT-6.3 Astra, High | GPT-6.3 Astra, High |
| `tcs_outsider`, `tcs_tool_reviewer`, `tcs_evidence`, `tcs_story` | GPT-6.2 Sol, High | GPT-6.2 Sol, High |
| `tcs_build` | GPT-6.2 Sol, Medium | GPT-6.2 Sol, Medium |

Choose readers from the [assignment table](skills/tcs-writing/references/ROUTING.md). A mode changes the brief and permitted inputs. All modes of a profile share its effort setting.

Use standard speed where available. Reserve Ultra for a hard mathematical dispute or an unusually difficult proof search. For a local correction the best economy is usually to involve fewer roles. The student's limited background is a reading contract. Even a highly capable reader must say which preceding words justify a step.

For [proof search](skills/proof-search/SKILL.md) the research defaults apply to each instance of [tcs_searcher](profiles/codex/tcs_searcher.toml) and [tcs_auditor](profiles/codex/tcs_auditor.toml). The coordinator assigns the routes and keeps the two auditor contexts independent. To spend less on exploration while retaining Max checks, request Extra High for searchers only. If the client takes settings at launch, pass the selected model and effort explicitly. Report the settings actually used.

## How the settings take effect

Select the coordinator in the main session. The optional [agent files](profiles/codex) contain the research settings for delegated work. The [installer](README.md#install) can apply the routine settings instead. Neither option changes the main session. These files are templates for clients that support [custom agents](https://developers.openai.com/codex/subagents/). A Markdown recommendation alone does not select a model.

Use only relevant roles. Specify the exact revision, reading files, scope and requested return in each assignment. Give isolated readers a new context without the drafting conversation. Send concise findings back to the coordinator. Stage independent reviews when capacity is limited, collecting each verdict before sharing other reports. Keep a single `tcs_writer` for the manuscript. Never infer independence from the number of role names in a report.
