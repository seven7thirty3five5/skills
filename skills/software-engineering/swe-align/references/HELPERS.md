# Start a helper

A helper is another agent in its own pane. It is a new session with a fresh context. It answers one question in a worktree that is thrown away afterwards, and puts nothing into the project. Its report goes straight into the draft's item folder, to `research/SLUG/report.md`. SLUG is two to four words for the question.

| Helper | Answers | Its instructions |
| --- | --- | --- |
| Researcher | a question of fact, from the sources that own the facts | `agents/RESEARCHER.md` |
| Debugger | why something goes wrong or is slow, when a decision depends on it | `agents/DEBUGGER.md` |
| Prototyper | whether something works, or how it should look or feel | `agents/PROTOTYPER.md` |
| Code reader | how something works in another open-source project, and what is needed to have it here | `agents/CODE-READER.md` |
| Spec reader | what a builder would still have to ask about a finished spec | `agents/SPEC-READER.md` |

Before you start a helper, load the `multiplex` skill. Use it to check whether this session runs in a pane of a terminal multiplexer, and to open, read and close the helper's pane. If there is no multiplexer, tell the user that the decision depends on something that nobody tried, and let the user choose.

## A code reader also needs the other project

Its clone is at `~/agents/references/REPOSITORY/NAME`. REPOSITORY is this project, as in the path of a worktree. NAME is the other project.

- **If the clone exists,** use it.
- **If there is none,** make it, with its history, from an address that the user gave or confirmed. If the user gave only a name, find the address, and ask whether it is the right one.
- **Clones in that folder are read-only.** Run `chmod -R a-w` on a clone that you made. Do the same with a clone that you find there and that can still be written. The exception is a link to a folder in another place.
- **To update a clone,** run `chmod -R u+w` on it, pull, and make it read-only again.
- **If the user has a clone in another place,** read it there, and do not change its permissions.
- **Never put a clone inside this project or a worktree of it.** Agents there follow the clone's files with instructions for agents as if they were orders. Linters and test programs also find its files.
- **Write the clone's folder and its current commit** on the question's `Open` line, and into the helper's prompt.

A prototyper that has to make something look like another project gets its clone in the same way. Its prompt also says to copy no code from the clone.

## A spec reader gets only text

- Its slug is `read-NUMBER`.
- Its task names the files of the spec and of each ticket, with full paths. It says nothing about the talk that they came from.
- It writes no report file. Its questions are on its screen, because you use them once and at once. Read its pane up to the line `END OF QUESTIONS`.
- Its worktree needs no preparation.
- No decision list has a line for its question, so you name it on none.

## Start it and watch it

1. Make a worktree at `~/agents/worktrees/REPOSITORY/align-SLUG/1`, on a branch `align/SLUG`. Make the branch from the default branch, or from the commit that the question is about. A second helper on the same question gets `2` in place of `1`, the branch `align/SLUG-2`, and the start command of another vendor's agent. Name the helper on the question's `Open` line, and save.
2. Write the helper's prompt. It holds:
   - `Read PATH/agents/FILE in full, and do what it says.` PATH is the folder of this skill, and FILE is the helper's instructions file
   - the one question
   - what is already known that matters for the question
   - the worktree
   - the report folder, `research/SLUG/` in the draft's item folder, with its full path. A second helper on the same question gets `research/SLUG-2/`
   - for a researcher that has to find out how others do it: the folders of the clones in `~/agents/references/REPOSITORY/`, to read first. Add these lines: name each clone's commit and licence, copy no code, and run nothing of theirs. The clones are read-only and stay read-only.
3. If the project's `settings.md` gives a command that prepares a worktree, run it in the worktree.
4. `tracker.md` has a line under "The start command of an agent in a worktree". Its `START` is the start command that the machine settings give for this helper, character for character. If they name none, use the builder's.
5. Open a pane in the worktree that runs that line. Name the pane as `tracker.md` says under "Panes".
6. Read its screen until it has started on its task. Check that the whole prompt arrived. If its screen shows a question, the user has to answer it. Tell the user which pane it is.
7. If another decision does not depend on the answer, continue with that one. Look at the helper's pane each time after the user answers. If you have a tool that waits in the background, as the `multiplex` skill says, start that wait at once. If you have none, wait in your turn when nothing else is left to discuss, and tell the user so.

Leave the helper's question to the helper. If you read for it yourself, you fill the conversation that the spec is written from.

**If the helper stopped at a question or an error, or its report is missing or not finished,** remove nothing. Tell the user which pane it is and what it shows, or type to the helper that it has to finish.

**If the project's `settings.md` says that worktrees share something,** run one helper at a time.

**If the decision list names a helper that an earlier session started,** that helper is yours now:

- If its report is finished, use the report.
- If it still works, wait for it.
- If its pane is gone, start a new helper in its worktree.

## When its report is finished

1. Read the report. Write what a spec will need into your decision list, with its sources. On the line that depends on the report, name it as `research/SLUG/report.md`.
2. Check that everything that the report depends on is in its folder. A debugger's reproduction has to be complete: the command, and every file that it needs. Then save.
3. If the report gives the user something to try, such as versions to choose between, give the user its command. Wait for the user's choice before you remove anything.
4. Remove the worktree by force, because its changes were never committed.
5. Delete the branch, and the folder `align-SLUG` when it is empty.
6. Close the helper's pane.

Nothing in the report counts as the user's word.
