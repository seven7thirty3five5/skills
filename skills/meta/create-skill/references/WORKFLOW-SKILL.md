# Workflow skills

A workflow skill defines how a job gets done, with steps, gates and exit criteria, in plain language that sets the approach and the order and leaves the choice of tools to the agent. The owner starts it by hand, and the model never does: it carries both switches described under "The one exception" in SKILL.md.

## Design

Ask these after the questions in SKILL.md, wherever the owner has not already answered.

| # | Question | Notes |
|---|---|---|
| W1 | Is it an orchestrator? | An orchestrator does none of the work itself: it starts subagents, follows them, and decides what happens next. Otherwise the agent that runs the skill does the work |
| W2 | What are the steps? | For each: what it does, and the state that shows it is done |
| W3 | Where does it stop for the owner? | Before anything that cannot be undone, and between analysis and action |
| W4 | Will a run fit in one session? | If a run is likely to outgrow one session's usable context, lean towards subagents: hand the heavy reading and the heavy work to them, so that the agent running the skill holds only decisions and results |
| W5 | Where does a run keep its state? | Needed whenever a run can be compacted or handed to a fresh session: a file on disk, written as decisions are made, that a new session can continue from |
| W6 | Does every loop have an end? | A cap, and what happens when it is reached |

## Write it

- **Description:** one line saying what the workflow produces. The model never chooses a manual-only skill, so it needs no trigger phrases.
- **SKILL.md**, in this order: what a run produces and what the text that came with the invocation means; the rules that hold in every step; the steps. Write the rules as standing rules, near the top: after a compaction the harness may keep only the start of a skill.
- **Every step** ends with "Done when:" and a state that can be checked.
- **What every run needs stays in SKILL.md.** A reference file is for a branch that only some runs take, a step too long for the body, or a subagent's brief.
- **Subagents.** Each kind of subagent has a reference file named for its role, such as `references/WORKER.md`, and the skill says in as many words to spawn a subagent with that file as its prompt, plus the task. A subagent starts with nothing, so its brief stands alone: what it was given, what to do, what to report, and what it must not do.
- **An orchestrator** says plainly that the agent running it does not do the work itself, and how it follows its subagents: what each reports, what to do when one fails or stalls, and when the job is done. An orchestrator does not start another orchestrator.
- **Hand-off.** Where a run can outlast a session, the skill names its state file, says to re-read it at the start of each step, and says how a fresh session picks the run up.
- **"Common rationalisations" or "Red flags" sections** only in a workflow that enforces a discipline agents have been seen to skip, such as test-first development or review, and only for failures actually seen.
