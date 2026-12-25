# Procedures

A skill may fix a procedure: steps, gates and exit criteria that run the same way every time, in plain language that sets the approach and the order and leaves the choice of tools to the agent. A skill the owner starts always does. One the model loads does when a plain request or another skill calls on it to get a job done.

## Design

Ask these after the questions in SKILL.md, wherever the owner has not already answered.

| # | Question | Notes |
|---|---|---|
| P1 | Is it an orchestrator? | An orchestrator does none of the work itself: it starts subagents, follows them, and decides what happens next. Otherwise the agent that runs the skill does the work |
| P2 | What are the steps? | For each: what it does, what it depends on, and the state that shows it is done |
| P3 | Where does it stop for the owner, and what if nobody answers? | Before anything that cannot be undone, and between analysis and action. Without an answer it waits, or goes on with what does not depend on it. Silence is never a yes |
| P4 | Will a run fit in one session? | If a run is likely to outgrow one session's usable context, lean towards subagents: hand the heavy reading and the heavy work to them, so that the agent running the skill holds only decisions and results. A skill that is started when a session is nearly full must itself be short and cheap to follow |
| P5 | Where does a run keep its state? | Needed whenever a run can be compacted or handed to a fresh session: a file on disk, written as decisions are made, that a new session can continue from |
| P6 | Does every loop have an end? | A cap, and what happens when it is reached |
| P7 | Is there something written down to check the result against? | A format, a standard, a checklist. If so, it is the skill's validator |

## Write it

- **SKILL.md**, in this order: what a run produces; what it works on, however it is started, said here once so that no step goes by the argument alone; the prerequisites and what done is; the rules that hold in every step; the steps. Keep all of that near the top: after a compaction the harness may keep only the start of a skill.
- **Prerequisites are checked first**, before any step. If one is missing, the run stops and says which. The steps then work from whatever state the workspace is in; none of them assumes how the owner got there.
- **It validates its own work** before moving on, written the way the standard's best practices page describes that pattern. Where the answer to P7 is yes, that document is what the work is validated against.
- **A short procedure** states done once, and its steps carry no more than what to do.
- **A long procedure** can lose its place: one that stops for the owner more than once, or that may outlast a session. It also keeps a progress checklist after its prerequisites, written the way the standard's best practices page describes, and every step ends with "Done when:" and a state that can be checked. Where that does not hold, the agent stays in the step or stops and says so.
- **Started by the model.** A procedure in a skill the model loads runs without the owner having chosen to start it. Before anything that cannot be undone, it says what it is about to do and waits for their yes.
- **Subagents.** Each kind of subagent has a brief, its own file in `agents/` as the house rules in SKILL.md say, and the skill says in as many words to spawn a subagent with a fresh context, so that it carries none of the conversation, with that file's text as its prompt, plus the task. The brief therefore stands alone: what the subagent was given, what to do, what to report, and what it must not do. It is plain instructions with no frontmatter: a prompt the skill hands over, not an agent definition for a harness to load. The skill also says what the agent does where it cannot spawn subagents: the work itself, following the brief, or stop and say so.
- **An orchestrator** says plainly that the agent running it does not do the work itself, and how it follows its subagents: what each reports, what to do when one fails or stalls, and when the job is done. An orchestrator does not start another orchestrator.
- **Hand-off.** Where a run can outlast a session, the skill names its state file, says to re-read it at the start of each step, and says how a fresh session picks the run up.
- **"Common rationalisations" or "Red flags" sections** only in a procedure that enforces a discipline agents have been seen to skip, such as test-first development or review, and only for failures actually seen.
