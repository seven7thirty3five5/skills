# Workflow skills

A workflow skill is the entry point to a complete workflow. It defines how a job gets done, with steps, gates and exit criteria, in plain language that sets the approach and the order and leaves the choice of tools to the agent. It is always the owner's own, and a run usually starts and ends in a fresh session. `create-skill` is one: its own files are the worked example.

Steps 1 to 4 of `create-skill` each use one section below. `references/STANDARD.md` holds the rules that apply to every skill.

## Direction (step 1)

- **Invocation.** The owner starts it; the model never does. That takes both switches described under "The one exception" in `references/STANDARD.md`.
- **Place.** A domain folder: `software-engineering`, `deep-research` or `meta`. A workflow that only makes sense inside one project can instead live in that project's `.agents/skills/<name>/`, with a `.claude/skills/<name>` symlink to it for Claude Code, if the owner agrees; it is drafted in place, gets no `internal` flag and no README entry, and is committed in the project.
- **Search.** A quick pass is enough: the answer is nearly always to write it. Borrow structure, not text.

## Settle in the plan (step 2)

- **Start:** what the text that comes with the invocation means, and what the run does when there is none.
- **Steps:** what each one does, the state that shows it is done, and whether the owner approves it.
- **State:** where the run keeps its state between steps.
- **Shape:**
  - Router, the default: SKILL.md holds the rules and a step table, and each step has its own reference file.
  - Single file: the whole workflow in SKILL.md, when the agent must know every step before it starts, or the workflow is short.
  - More than one skill: decided in step 1, not here. If the plan now shows a part that needs its own session, different side effects or different permissions, go back to the owner with it.

## Write it (step 3)

- **Description:** one line for the owner's menu, saying what the workflow produces. The model never chooses a manual-only skill, so it needs no trigger phrases.
- **SKILL.md**, in this order: what a run produces and how to treat the text that came with the invocation; the rules that hold in every step; the step table; where the state lives. Write the rules as standing rules: after a compaction Claude Code keeps only the start of a skill, and Codex and Pi document no guarantee at all.

  ```markdown
  # <What the workflow does>

  <What a run produces. What the text that came with the invocation means, and what to do with none.>

  Paths in this skill are relative to its folder.

  ## Rules

  These hold in every step.

  1. **<The rule>.** <One clause of reason.>

  ## Steps

  | # | Step | Read | Done when | Owner |
  |---|---|---|---|---|
  | 1 | <Name> | `references/<NAME>.md` | <A state that can be checked> | <approves, or blank> |
  ```

- **Step files** are named in capitals after the step or the role, like `PLAN.md` or `WORKER.md`. Each one stands alone, because it may be read after a compaction with nothing else in view: it states its goal, names the state file to re-read by path, lists the actions, and ends with "Done when:", a state that can be checked, and the Status to set next.
- **Gates.** Put the owner's approvals between analysis and action, and before anything that cannot be undone. Give every loop a cap and say what happens when it is reached.
- **State on disk** for any workflow that runs across many turns: a plan or progress file, written as decisions are made.
- **Subagents.** To hand part of the work to a subagent, make a reference file its brief and say so in as many words ("spawn a subagent whose prompt is `references/WORKER.md` plus the ticket path"); Codex otherwise discourages delegating skill instructions.
- **"Common rationalisations" or "Red flags" sections** only in a workflow that enforces a discipline agents have been seen to skip, such as test-first development or review, and only for failures actually seen.

## Try it (step 4)

A workflow with questions or approvals for the owner cannot be tried by a subagent: its real run is the owner's own first use in a fresh session. Only a workflow that asks nothing mid-run can be tried unattended.
