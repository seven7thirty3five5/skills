# Step 2: Plan

Goal: no open questions remain, and the owner has approved a written plan. You find the facts; the owner makes the decisions.

Re-read the plan file, `skills/in-progress/<name>.plan.md` in the skills repository, first, including the unknowns from step 1. Re-read the type file chosen in step 1, `references/WORKFLOW-SKILL.md` or `references/ABILITY-SKILL.md`: its "Settle in the plan" section lists what this type needs.

## Clear enough means the plan can state

- **Outcome:** what the skill produces, who or what uses it next, and how a run knows it is done.
- **Non-obvious intent:** what a capable agent would get wrong without the skill.
- **Side effects:** what it writes, sends, publishes or deletes, what needs confirmation first, and a safe target for trying it in step 4: a dry run, a sandbox or a scratch copy.
- **Failure:** what happens when a step fails or a loop does not converge.
- **Files:** each file with a one-line purpose. A script only if it passes the test in `references/STANDARD.md`.
- **Borrowed:** what comes from where, with source, commit and licence.
- Everything under "Settle in the plan" in the type file.

## How to ask

1. Look up facts first: the repository, the tools, their documentation, earlier answers. Ask only for decisions and for what only the owner knows.
2. Ask in rounds. A round holds every question that can be answered now, meaning none of its answers depends on another open question. Number the questions and give your recommended answer to each, worded so that a yes accepts it:

   **Q1. Approval.** Should the skill stop for you before it pushes? Recommended: yes, because a push cannot be taken back.

   Wait for the answers before the next round.
3. Ask about substance, not only for a choice between options: what the skill must achieve, and the owner's own way of doing it. Invite the owner to add anything they have in mind.
4. Push back where the idea is thin: a step with no done condition, a rule with no reason, a branch nobody would take.

## Write the plan

Write it into the plan file: every item above, and two or three realistic requests that step 4 will use to try the skill, each with what a good result looks like.

**Approval 2.** Show the plan. No skill file is written before the owner approves it.

Done when: the plan covers every item above, the owner has approved it, and its Status reads `3 Draft`.
