# Workflow skills

A workflow skill fixes how a job is done: steps, gates and exit criteria that run the same way every time, in plain language that sets the approach and the order and leaves the choice of tools to the agent. Like every skill, it also carries what the owner knows about doing the job well. The owner starts it by hand, and the model never does.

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

- **Frontmatter:** `disable-model-invocation: true`, one of the two exceptions to the standard that the house rules in SKILL.md name, so that only the owner can start it.
- **Description:** one line saying what the workflow produces, ending with "Use for /<skill-name>." The model never chooses a manual-only skill, so the description needs no trigger phrases and no optimising.
- **SKILL.md**, in this order: what a run produces and what the text that came with the invocation means; the prerequisites and what done is; the progress checklist; the rules that hold in every step; the steps. Keep all of that near the top: after a compaction the harness may keep only the start of a skill.
- **Prerequisites are checked first**, before any step. If one is missing, the run stops and says which. The steps then work from whatever state the workspace is in; none of them assumes how the owner got there.
- **Two patterns, always.** The standard's best practices page describes patterns for instructions and leaves each one optional. A workflow skill always uses two of them, written the way that page says: the checklist for its steps and gates, and validation of its own work before moving on. Where the answer to W7 is yes, that document is what the work is validated against.
- **Every step** ends with "Done when:" and a state that can be checked. Where it does not hold, the agent stays in the step or stops and says so.
- **Subagents.** Each kind of subagent has a brief, its own file in `agents/` as the house rules in SKILL.md say, and the skill says in as many words to spawn a subagent with a fresh context, so that it carries none of the conversation, with that file's text as its prompt, plus the task. The brief therefore stands alone: what the subagent was given, what to do, what to report, and what it must not do. It is plain instructions with no frontmatter: a prompt the skill hands over, not an agent definition for a harness to load. The skill also says what the agent does where it cannot spawn subagents: the work itself, following the brief, or stop and say so.
- **An orchestrator** says plainly that the agent running it does not do the work itself, and how it follows its subagents: what each reports, what to do when one fails or stalls, and when the job is done. An orchestrator does not start another orchestrator.
- **Hand-off.** Where a run can outlast a session, the skill names its state file, says to re-read it at the start of each step, and says how a fresh session picks the run up.
- **"Common rationalisations" or "Red flags" sections** only in a workflow that enforces a discipline agents have been seen to skip, such as test-first development or review, and only for failures actually seen.
