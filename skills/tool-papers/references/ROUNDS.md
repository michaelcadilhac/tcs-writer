# Working in rounds

## The outline

The outline is the contract between the authors, the editor and the writer. Settle it with the authors before drafting. It contains:

- the contributions, one sentence each, in words the [intended reader](STANDARDS.md#the-reader) knows,
- the message of each section and the question it leaves for the next,
- the questions of the evaluation and the measurement answering each,
- the figures and tables, with what each lets the reader compare,
- the points of each paragraph and a page budget.

Before drafting ask `tcs_evidence` which claims the available data supports and `tcs_story` to read the outline alone. A missing experiment is cheapest to discover here.

A finding that contradicts the outline goes to the editor. Change the outline first if the finding is right, and tell the authors when a contribution or the order of sections changes.

## Independent readings

1. Commit and build the candidate. Give every reader the same source and rendering.
2. Start each reader in a fresh context. Give `tcs_outsider` the rendered paper and its brief in a separate directory. Withhold the outline, notes and earlier reports.
3. State the assignment in a few lines: the revision, reading files, scope, where to report and what is new since the last round. List what the authors have already settled, such as declarations, the artifact and submission formalities. Readers otherwise spend their findings on them.
4. Say which files are read-only. If measurements run on the same machine, forbid builds and solver runs.
5. Collect every report before sharing any.

Ask for the location, the consequence for the reader and the smallest concrete repair. Rank findings as must fix, should fix or optional.

`scripts/run_round.py` in this skill can run a round through the Codex command line when the client has no custom agents. Each reader gets its own directory with only the files listed. This separates the materials. It does not stop a reader from opening other files on the machine.

## Compare the stories

Before writing the note, compare the outsider's three restatements with the contributions and section messages of the outline. A contribution the outsider omits, distorts or finds in the wrong section becomes a top item. Phrase it as the message the reader should have taken away.

## The editor's note

Write at most ten items, in order of importance. For each give the location, the agreed change and, where a number is involved, the entry in the evidence record. Resolve contradictions between readers against the outline and the data. End with what must stay, including fixed wording and passages the readers liked, and with requests declined.

If more than ten items seem necessary, look for a common cause. Ten local repairs of one section usually mean that its message is wrong.

Bring a question to the authors when it changes a claim, an experiment or the story. Make it self-contained, with concrete options.

## Revise

The writer sees the note, outline, standards and evidence record, plus files the note points to, such as a drafted figure. Withhold the raw reports. A writer who answers each reader in turn produces a text that argues with its reviewers. The writer may decline an item that breaks the story, with a reason.

Return changed claims to `tcs_evidence`. Return repairs to the reader who raised them. Use a new outsider for each full reading, since one who knows the paper can no longer stall on it.

## Stop

Plan two or three rounds, then a polishing pass for language, rendered pages, figures and numbers. Stop earlier when the outsider can restate the contributions and the remaining findings are preferences. Later rounds tend to add qualifications and lose the thread. The authors then read, correct and approve the text themselves.
