# Workflow skills

A workflow skill turns a multi-step task into a consistent, auditable procedure: steps, gates and exit criteria, in plain language that sets the approach and the order and leaves the choice of tools to the agent. Like every skill it also carries domain expertise: what the owner knows about doing this job well. The owner starts it by hand, and the model never does: it carries both switches described under "The one exception" in SKILL.md.

## Design

Ask these after the questions in SKILL.md, wherever the owner has not already answered.

| # | Question | Notes |
|---|---|---|
| W1 | Is it an orchestrator? | An orchestrator does none of the work itself: it starts subagents, follows them, and decides what happens next. Otherwise the agent that runs the skill does the work |
| W2 | What are the steps? | For each: what it does, what it depends on, and the state that shows it is done |
| W3 | Where does it stop for the owner? | Before anything that cannot be undone, and between analysis and action |
| W4 | Will a run fit in one session? | If a run is likely to outgrow one session's usable context, lean towards subagents: hand the heavy reading and the heavy work to them, so that the agent running the skill holds only decisions and results |
| W5 | Where does a run keep its state? | Needed whenever a run can be compacted or handed to a fresh session: a file on disk, written as decisions are made, that a new session can continue from |
| W6 | Does every loop have an end? | A cap, and what happens when it is reached |
| W7 | Is there something written down to check the result against? | A format, a standard, a checklist. If so, it is the skill's validator |

## Write it

- **Description:** one line saying what the workflow produces, ending with "Use for /<skill-name>." The model never chooses a manual-only skill, so the description needs no trigger phrases and no optimising.
- **SKILL.md**, in this order: what a run produces and what the text that came with the invocation means; the prerequisites and what done is; the progress checklist; the rules that hold in every step; the steps. Keep all of that near the top: after a compaction the harness may keep only the start of a skill.
- **Prerequisites are checked first**, before any step. If one is missing, the run stops and says which. The steps then work from whatever state the workspace is in; none of them assumes how the owner got there.
- **A progress checklist**, one line per step and per gate, which the agent keeps and ticks off as it goes. It is what stops a step from being skipped when steps depend on each other or have a gate between them.
- **Every step** ends with "Done when:" and a state that can be checked. The skill tells the agent to check its own work against that state before moving on and, where it does not hold, to stay in the step or stop and say so.
- **A reference as the validator.** Where the answer to W7 is yes, have the agent check its work against that document before it finishes, instead of repeating the document's rules in the steps. It may be a section of SKILL.md, a reference file, or a page the skill links to.
- **Subagents.** Each kind of subagent has a brief under a heading named for its role, and the skill says in as many words to spawn a subagent with that brief as its prompt, plus the task. A subagent starts with nothing, so its brief stands alone: what it was given, what to do, what to report, and what it must not do. The brief is a section of SKILL.md if every run uses it, and a reference file such as `references/WORKER.md` if only some paths do.
- **An orchestrator** says plainly that the agent running it does not do the work itself, and how it follows its subagents: what each reports, what to do when one fails or stalls, and when the job is done. An orchestrator does not start another orchestrator.
- **Hand-off.** Where a run can outlast a session, the skill names its state file, says to re-read it at the start of each step, and says how a fresh session picks the run up.
- **"Common rationalisations" or "Red flags" sections** only in a workflow that enforces a discipline agents have been seen to skip, such as test-first development or review, and only for failures actually seen.
