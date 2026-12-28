# Procedures

A procedure has steps that run the same way every time. It says where a run stops for the owner, and what is true when a step is done. It is in plain words that give the method and the order. The agent chooses the tools.

## Design

Ask these after the questions in SKILL.md. Leave out what the owner already answered.

| # | Question | Notes |
|---|---|---|
| P1 | Is it an orchestrator? | An orchestrator does none of the work itself. It starts subagents, follows them, and decides what happens next. In every other procedure, the agent that runs the skill also does work itself |
| P2 | What are the steps? | For each: what it does, what it depends on, and the state that shows that it is done |
| P3 | Where does it stop for the owner? What if nobody answers? | Before anything that nobody can undo, and between analysis and action. Without an answer, it waits, or it continues with what does not depend on the answer. Silence is never a yes |
| P4 | Will a run fit in one session? | If a run will probably need more context than one session can use, prefer subagents. Give them the heavy reading and the heavy work. Then the agent that runs the skill holds only decisions and results. If the skill can start when a session is almost full, it must be short and need few tokens |
| P5 | Where does a run keep its state? | Every run that can be compacted, or continued by a fresh session, needs a file on disk. The agent writes each decision into it immediately, so that a new session can continue from it |
| P6 | Does every loop have an end? | A limit, and what happens at the limit |
| P7 | Is there something in writing to check the result against? | A format, a standard, a checklist. If there is, it is the skill's validator |

## Write it

- **The order of SKILL.md:**
  1. what a run produces
  2. what it works on, for each way to start it. Say this only here, so that no step looks only at the argument
  3. the prerequisites, and what done is
  4. the rules that apply in every step
  5. the steps.

  Keep all of this near the top. After a compaction, the harness may keep only the start of a skill.
- **Prerequisites first.** The run checks them before any step. If one is missing, it stops and says which. The steps then work from any state of the workspace. No step assumes how the owner got there.
- **A check of its own work.** The procedure checks its work before it continues. Write this check as the standard's best practices page describes. If question P7 named a document, the check compares the work with it.
- **A short procedure** says once what done is. Its steps say only what to do.
- **A long procedure** is one that stops for the owner more than once, or that may last longer than one session. The agent can lose its place in it.
  - After the prerequisites, it has a progress checklist, written as the standard's best practices page describes.
  - Every step ends with "Done when:" and a state that can be checked. If that state is not true, the agent stays in the step, or it stops and says so.
- **Started by the model.** If the model loads the skill, the owner did not choose to start the procedure. Before anything that nobody can undo, it says what it is about to do, and waits for the owner's yes.
- **Subagents.** Each kind of subagent has a brief, its own file in `agents/`, as the house rules in SKILL.md say.
  - The skill says explicitly to start a subagent with a fresh context, which holds nothing of the conversation. It also says what to give as the prompt: the text of that file, then the task.
  - So the brief is complete by itself. It says what the subagent got, what to do, what to report, and what it must not do.
  - The brief is plain instructions without frontmatter. It is a prompt that the skill gives, not an agent definition that a harness loads.
  - The skill also says what the agent does if it cannot start subagents. It does the work itself, as the brief says, or it stops and says so.
- **An orchestrator** says clearly that the agent that runs it does not do the work itself. It also says what each subagent reports, what to do when one fails or makes no progress, and when the job is done. An orchestrator does not start another orchestrator.
- **Hand-off.** If a run can last longer than one session, the skill names its state file. It says to read that file again at the start of each step. It also says how a fresh session continues the run.
- **A section of "Common rationalisations" or "Red flags"** is only for a procedure that enforces a discipline which agents were seen to skip. Examples are test-first development and review. List only failures that somebody really saw.

## Chaining to other skills

If a step calls another skill, write the call in this form. A plain verb, or that skill's description alone, often fails to load it:

> [When], use the `[exact-skill-name]` skill to [goal, and what to pass on].

- **When:** the exact point in the work, such as "Once the analysis is complete" or "Before the final answer".
- **"Use" or "load", with the word "skill":** this sends the agent to its list of skills. After a plain verb, it does the step in its own way.
- **The name:** letter for letter as in that skill's frontmatter, in backticks.
- **The goal:** what that skill must achieve, and what it gets from this one.
- **Any harness:** do not name a harness's own tool or command for this.

Avoid: "Then commit the change." Use: "Once the tests pass, use the `commit` skill to commit the change, with the issue's number."

If the skill cannot work without the other one, it also names that one as a prerequisite, and stops if it is missing. A step can call only a skill that the model loads. For a skill that the owner starts by hand, the step gives the owner the command to type.
