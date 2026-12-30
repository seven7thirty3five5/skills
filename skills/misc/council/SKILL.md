---
name: council
description: "Produces a report from three independent agents. Use for /council."
compatibility: "Requires the multiplex skill and the agy, claude, and codex CLIs. Public research requires network access."
disable-model-invocation: true
---

# Council

Report where three independent agents agree, where they disagree, and what remains open. Use evidence to reach a conclusion. Do not count the lead as a fourth agent.

## Input

- If text came with the invocation, use it as the request. Use the earlier discussion only for relevant context.
- If no text came with the invocation, use the question from the preceding discussion only if it is clear.
- If there is no clear question, ask the user. Do not infer a task from workspace files.
- If the user requests implementation, offer a question for the council instead.

## Prerequisites and completion

Use the `multiplex` skill to identify the current pane, manage worker panes, and wait for the workers. Check that the current pane can hold the requested layout. Check for the three CLIs. If a prerequisite is missing, stop and name it.

Finish when the user has a report and the lead checks that every worker process and pane is gone. If a check fails, report what remains instead of claiming completion.

Progress:

- [ ] The user approves launch with the exact brief and roster.
- [ ] The lead records the result of each worker.
- [ ] The lead checks that each worker process and pane is gone.
- [ ] The user receives the report.

## Rules

Read sources and report findings. Create only the worker panes and private temporary files that the run needs. Select read-only tool permissions where the CLI supports them. Use public sources or evidence that the user approves. Never include secrets. Ask for explicit permission before any non-public material goes to a provider.

Keep a private temporary run record outside the project. Record the brief, approvals, model roster, layout identifiers, process identities, deadline, and results as each becomes known. Give the record path in the progress message before launch. After compaction, read the record before work continues. Do not create a second worker for an existing worker.

## 1. Prepare the brief

Identify the question, scope, criteria, and relevant context. Check factual premises that can change the answer. Mark premises that you cannot check as assumptions. Ask only about choices that can change the answer.

Do not assume that a general question is about the user's setup. If it is unclear whether the user wants a neutral or tailored answer, ask. For a neutral answer, exclude personal setup and preferences from the brief and the report. Use only the neutral question and its criteria to select options or evidence. Do not inspect the user's setup for a neutral answer. For a tailored answer, include only the context the user approves.

Use the complete [researcher instructions](agents/RESEARCHER.md), followed by the question, scope, criteria, and approved evidence.

Done when: the exact shared brief is ready.

## 2. Approve brief and launch

Check the available models with each CLI. Use the following order and defaults:

1. `agy`: Neon.
2. `claude`: Opus.
3. `codex`: Sol.

Select the model and reasoning effort explicitly for each worker. Use High reasoning effort by default. Use a user override instead of the default for that worker. If the requested model or effort is not available, stop and ask before selecting another. If the full panel is not available, do not launch the other workers.

Show the exact shared brief and roster together. Give each worker's exact model ID or official alias and reasoning effort. Ask the user for one approval to launch that roster with that brief. Wait for approval before launch. If the brief or roster changes, show both again and get approval.

Done when: the user approves launch with the exact brief and roster.

## 3. Run and collect

For a neutral brief, use a clean temporary folder outside the project. For a tailored brief, also use an isolated folder by default. Give each worker the same approved evidence. Do not grant access to the checkout by default.

Keep Claude's status line visible. If `--safe-mode` hides it, load only the approved `statusLine` setting and keep the read-only tool restrictions.

Open three panes in one vertical column to the right of the current pane. Use the order from step 2, from top to bottom. Launch a fresh session in each pane. Check the layout, models, and reasoning effort before you send the brief. If a model or effort differs from the approved selection, send nothing. Record the mismatch and which workers did not receive a brief. Go to step 4. Otherwise, give each session the exact approved brief. Check delivery to all three without waiting for the first answer.

Allow nine minutes in total from the first launch. Use the wait method from `multiplex` within the time that remains. Do not send another worker's answer or ask a follow-up question in this round. If a startup error has a known fix, allow one retry within the deadline. Close the failed worker before the retry. Do not change the approved brief or model roster on a retry.

Save the complete final answer from each worker before closing its pane. If a pane shows only part of an answer, read the rest from that worker's transcript for this run. An idle worker or a successful exit does not show that an answer is complete. Record a failure if an answer is missing, incomplete, or late.

Done when: the run record contains a complete answer or a reason for its absence for every worker.

## 4. Close the workers

At completion, cancellation, or the deadline, stop only the workers that this run launched. Close their panes. Check that the recorded processes and panes are gone. If you cannot check this, name the worker and the failed check.

Done when: the lead records the result of each cleanup check.

## 5. Write the report

Check every claim that can change the recommendation against its primary source. Keep claims that you cannot check separate from facts that you checked. If workers cite the same source, count it as one source. A strong minority argument can outweigh agreement.

Give the user a report in chat:

- A recommendation or answer, with the reason it follows from the criteria.
- Each worker's position and the strongest reason for it.
- Agreements and material disagreements, with evidence and its limits.
- Open questions and what evidence can resolve them.
- The result of cleanup. If any answer is missing, label the report partial and name the worker and reason.

Check that the report stays within the approved context. If the evidence does not support a choice, say so. Do not use a vote to decide which claim is true.

Recommend stopping with this report or running the next debate round. Give the reason. Use the conditions in section 6 to decide whether another round can help.

Done when: the user has the report, the cleanup result, and the recommendation on debate.

## 6. Debate on request

Run at most two debate rounds for a council. Run the first only on user request, after three independent answers and successful cleanup. Use saved answers from a completed council if they cover the same question and scope.

Before each round, name one disagreement that can change the recommendation. If a primary source settles it, report the finding and stop. If the workers differ only on a user preference or an unmeasured value, name it and stop.

Use the complete [researcher instructions](agents/RESEARCHER.md) in each brief. Include the question, scope, criteria, and checked evidence with its limits. Omit names, vote counts, and full transcripts.

1. Include the strongest argument for each position. Ask each worker to test the arguments, give a recommendation or decision rule, and name a result that would change it.
2. Offer a second round only if the first leaves a disagreement that can change the recommendation. The first round must also produce a new critique or evidence that the workers can address. Include that material in the brief. Ask each worker to answer it directly and say what it changes.

For each round, record the round number. Use sections 2 through 5 with fresh worker sessions and a separate nine-minute deadline. In each report, compare the new positions with the saved answers. State what changed in the recommendation, evidence, or proposed test. Report any remaining disagreement.
