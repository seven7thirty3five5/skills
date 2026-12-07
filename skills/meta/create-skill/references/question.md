# Step 4: Question

Goal: no open questions remain, and the owner has approved a written plan. You find the facts; the owner makes the decisions.

Re-read the plan file, `skills/in-progress/<name>.plan.md` in the skills repository, first, including the unknowns from step 1.

## Clear enough means the plan can state

- **Outcome:** the result or decision the skill produces, who or what uses it next, and how a run knows it is done.
- **Non-obvious intent:** what a capable agent would get wrong without the skill.
- **Start:** how a run begins and what text comes with the invocation. For a model-invoked skill, the requests that should load it and the near misses that should not.
- **Steps:** what each one does, its done condition, and whether the owner approves it.
- **State:** inputs, outputs, and where the run keeps its state between steps.
- **Side effects:** what it writes, sends, publishes or deletes, what needs confirmation first, and a safe target for the trial in step 7: a dry run, a sandbox or a scratch copy.
- **Failure:** what happens when a step fails or a loop does not converge.
- **Files:** SKILL.md, step files, scripts and assets, each with a one-line purpose.
- **Borrowed:** what comes from where, with source, commit and licence.

## How to ask

1. Look up facts first: the repository, the tools, their documentation, earlier answers. Ask only for decisions and for what only the owner knows.
2. Ask in rounds. A round holds every question that can be answered now, meaning none of its answers depends on another open question. Number the questions and give your recommended answer to each, worded so that a yes accepts it:

   **Q1. Invocation.** Should it be manual-only? Recommended: yes, because it writes files and you will start it yourself.

   Wait for the answers before the next round.
3. Ask about substance, not only for a choice between options: what the skill must achieve, and the owner's own way of doing it. Invite the owner to add anything they have in mind.
4. Push back where the idea is thin: a step with no done condition, a rule with no reason, a branch nobody would take.

## Write the plan

Write it into the plan file: name, description, invocation, shape, the file list, the steps with their done conditions and approvals, what is borrowed from where, the safe target for trials, and two or three realistic requests that step 7 will use to try the skill, each with what a good result looks like.

**Approval 3.** Show the plan. No skill file is written before the owner approves it.

Done when: the plan covers every item above, the owner has approved it, and its Status reads `5 Draft`.
