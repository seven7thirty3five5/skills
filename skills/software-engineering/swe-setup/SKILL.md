---
name: swe-setup
description: "Produces a project set up for the software-engineering workflow, and a report of what is enforced and what is not. The project gets a folder outside it for its settings, specs and tickets, and merge rules on its git host. The machine gets one settings file for its agents, each of them tried. Use for /swe-setup."
compatibility: "Requires git, the workflow's other commands, a terminal multiplexer whose panes agents can open, the handoff and multiplex skills, a remote on a git host such as GitHub or GitLab, and the host's command line tool signed in with admin rights on the repository."
disable-model-invocation: true
---

# Prepare a repository

A run produces the two things that every other command of this workflow reads:

- **The machine settings,** `~/.config/swe/settings.md`: one file for every project on this machine. It says which agent does which job, how each agent is started, and where their sessions are found. It also says where this workflow's skills come from. The first setup on a machine writes the file. A later setup reads it, so a change of agent or model is one edit.
- **The workflow folder,** `~/agents/workflow/REPOSITORY/`, outside the project. REPOSITORY is the name of the project's main folder, its own checkout, as in the path of a worktree. The workflow folder is a small git repository of its own. It holds the project's settings, specs, tickets and reviews, and the rules and templates that every command follows.

The user gets finished work as one pull request on the project's git host. So a run also sets up an account for the agents there. It sets rules under which only the user merges, as far as the host can enforce them. It ends with a report of what enforces each promise. Run it as the user.

The words used here:

- **Worktree:** a second folder of the same repository, with its own branch.
- **Main agent:** the agent that the user talks to. During a build it also starts the other agents.
- **Pane:** one terminal in a terminal multiplexer, the program that shows several terminals side by side.

**Input.** The text after the command names a step to do again, gives the user's answers in advance, or is empty.

- **No step is named:** go through every step. If a step's "Done when" is true already, report that and skip the step. So it is safe to run the setup again. A new run also updates the files that step 5 copies, and proposes what is new in the machine settings' template.
- **An answer given in advance** counts as the user's answer to that step's question.
- **The words `Next, once the setup is done:`** stand above what the user wanted to do: a command with its text, or a request in their words. What stands below a line `To keep as a draft:` is not part of that. Both are for step 6. Do nothing of them before.

**Prerequisites.** Check these first. If one is missing, say which, and stop:

- You are in the main folder of a git repository, not in a worktree of it. The repository has at least one commit, because git cannot make a worktree without one. If the repository or its first commit is missing, offer to make it, the commit with a README. Do it on the user's yes.
- This session runs in a pane of a terminal multiplexer, because every agent of this workflow works in one. Load the `multiplex` skill now to check this. Never guess that there is no multiplexer.
- You have the `handoff` and `multiplex` skills. With them, each step starts the next session and reads what an agent shows. They come from the same place as this skill.
- The repository's remote is on a git host. The host's command line tool, such as `gh` or `glab`, is installed, and signed in as the user with admin rights on the repository. If there is no remote, give the user the whole command that makes the repository on their host and pushes to it. Make it private, unless the user wants it public. Continue when the user says that it is there.

**Done.** All of this is true:

- The workflow folder holds the files of step 5, committed in its own repository.
- Git ignores `.task/` in the project's worktrees.
- The pull request from step 4 is merged.
- The user has the report from step 6.
- The next command is started, or the user has it.

**Progress.** Keep this list in `setup.md`, as rule 4 says. Tick an item only when it is true. At the end of each reply, show the user one line: the current step, and what it waits for.

- [ ] Prerequisites met
- [ ] 1. Look: the user has the report of what is there and what you propose, and answered
- [ ] 2. Check command: agreed, with what prepares a worktree, and it passes in a new worktree
- [ ] 3. Agents: the machine settings are agreed and written, and every agent in them answered here
- [ ] 4. Git host: the account, the files and the rules are done and read back, and the pull request is merged
- [ ] 5. The workflow folder: its files are written and committed in its repository
- [ ] 6. Report: the user has the table and the list for before the first build, and said yes or no to the next command

## Rules

1. **Show each change before you make it, and wait for a yes.** Settings stay after this session ends. One exception: the user asked for the update itself, and the file is one that step 5 copied and nobody edited since. The history and `git status` of the workflow folder show that. Then replace the file without a second yes, and say what changed in it.
2. **Read back what you changed.** A step is finished when you can see the change, not when the command returned.
3. **Put nothing of the workflow into the project.** All of it is in the workflow folder, where no tool that packs, publishes or deletes the project can reach it. The project gets only what helps everyone who works on it:
   - a check script, if step 2 needs one
   - a CI workflow
   - the file that names who approves changes
   - a few lines in `AGENTS.md`. They name nothing of this workflow, because others may work here in another way.

   These go in with the one pull request of step 4, which the user merges.
4. **`setup.md` in the workflow folder holds the state of this run,** because a setup waits for the user more than once and can outlast this session. Make the folder and the file when step 1 has shown that no other project's workflow folder has this name. This needs no yes. Never commit `setup.md`. Write into it the main folder's path, the list above, and the text after the command, word for word. Then add each answer of the user. Read it at the start of each step. If there is a `setup.md` already, an earlier run stopped: add the text of this run, and continue from there.

## Step 1: Look, then ask once

Find all of this yourself. Ask the user nothing that a command can tell you.

**The project:**

- the default branch, the remote and its git host
- an existing `~/agents/workflow/REPOSITORY/`, and what is in it
- the commands that the project has for formatting, lint, types and tests, and how long they take
- the form of its commit messages, from its guide, its hooks and its history
- what it tells people and agents about itself: `AGENTS.md` or another file of instructions for agents, a glossary, its decisions
- a `.task/` of its own. If there is one, stop and ask, because agents get their copies in a folder with that name.

**The machine:** find the multiplexer, and the machine settings or another file that the user named for them. Only this file names an agent, its command or its model. Its template is `assets/machine-settings.md`.

- **The file is there:** check that what it names still exists. Propose each section or line that a newer template has and the file does not, and say what it is for. Keep what the user chose or added.
- **The file is not there:** read `references/FIND-THE-AGENTS.md`, and find out what it asks about each coding agent here. Also find out from where the main agent installed this workflow's skills, and whether the user may push there. Find where a clone of it is on this machine.

**A workflow folder can exist already.** It has this project's name, or another name in `~/agents/workflow/` and a `settings.md` that names this repository on the git host. If there is one, read `references/EXISTING-FOLDER.md` before you propose anything. Then make `setup.md`.

**A project keeps its own ways:** the form of its commit messages, and the name and place of its glossary and its decisions.

- **Only some agents read its file of instructions for agents:** propose to move what applies to every agent into `AGENTS.md`. What only those agents can use stays in their file, below one line that points to `AGENTS.md`. Otherwise the other agents never see the rules, and the agents that read their own file may never see `AGENTS.md`.
- **The host adds a number to a title when it merges,** such as `(#412)`: that is not part of the form. No agent writes one.
- **Each pull request becomes one commit here:** ask whether a spec's pull request must do that too, or keep one commit for each ticket.

Then read steps 2, 3 and 5. Send the user one message with what you found and what you propose from it:

- the check command, and the full check if that is a different command
- what prepares a worktree, and what worktrees share
- the Agents table, and what the machine settings lack
- the line for the repository's exclude file.

Below that, ask what only the user can say. Add the answer that you would give to each question:

- Is what you found right, and may you continue with what you propose? A yes to this is the yes that those three steps need. Ask again there only about what turns out to be different.
- Where do this project's issues come from? Specs and tickets stay in the workflow folder. This question is about where to read an issue that somebody else wrote. It is the git host, unless the user names another tracker, such as Linear or Jira. Then find the tool that reads it here, and read one issue with it.
- On a new machine: which of the coding agents that you found may be used here? Which others are there, each by its command? Does a tool of the user's record the sessions of every agent? May the user change the workflow's skills, or do the skills belong to somebody else?
- Does the user want something from another open-source project in this one? Step 5 clones each project that they name. They can add one at any time: they name it in a talk, or use `git clone`.

Done when: the user has the report with what you propose, and answered.

## Step 2: One check command

The check command is one command that runs everything that a change must pass: formatting, lint, types, tests. Agents and people all run it, so "it passes" means one thing.

- **The project has several commands:** put them into one.
- **It has none:** propose the smallest honest one. In a project with no code yet, it may only check that the files are there. Say so, and write `(provisional: the first ticket brings the real checks)` after it in the settings file.
- **The command is more than one that the project has already:** make it a script and commit it, such as `scripts/check`. Then agents, people and CI all call the same thing, and a ticket can extend it.

**If all of it takes more than about two minutes,** propose two commands, because each ticket runs the check command about four times. The check command is then the quick one. It runs the formatting, the lint, the types, and the tests that finish within that time. The **full check** runs everything. It runs once on finished work, before the user gets it, and in CI. Say what the quick one leaves out.

Agents run these commands in worktrees. A new worktree holds only what is committed, without installed dependencies, a virtual environment or an `.env` file. An agent may also have no network there, and no way to read outside its worktree. So agree on two more things:

- **What prepares a new worktree:** one command, such as an install, or a copy of a file with test values. The main agent runs it in each worktree before anything else, and again when the worktree's commit changes. After it, the checks need nothing from outside the worktree. Never put real secrets into what it copies. Write `none` if a new worktree needs nothing.
- **What worktrees would share:** a database, a port, a service with one account. Give each worktree its own where the project allows it, such as a name taken from the folder. If something is still shared, write it down. Builds then let one agent work at a time.

None of these commands may name a path of this machine, because CI runs them too.

The checks must pass on the default branch as it is. A builder cannot make a branch pass that failed before the builder started. If a check fails there, decide with the user before you continue. Fix the cause, or make the command narrower and write down what it leaves out. If the checks need uncommitted files, the user has to commit them. Say which, and wait.

**Try them** in a temporary worktree of the default branch's last commit. Remove it afterwards.

1. Agents get their copies in a folder `.task/` in their worktree. Make git ignore it without a change to a file of the project: add the line `/.task/` to the repository's exclude file, unless it is there. That file is `info/exclude` in the common git folder, which every worktree shares.
2. Put a `.task/` with an untidy Markdown file and an untidy source file into the worktree. Every agent's `.task/` will hold such files, and some formatters and linters do not know that git ignores them.
3. Run the preparation, then the checks.
   - If a check fails because of that folder, the project's own settings for that tool have to leave the folder out. Propose that change. Like a new script, it goes into step 4's pull request. Until the user merges that, try the change and the new script in the temporary worktree, uncommitted.
   - If the checks leave files that `git status` shows, such as a cache folder, say so. The project should ignore them before a build starts.

Done when: the check command, the full check, what prepares a worktree and what worktrees share are agreed. The preparation ran and the checks passed in that worktree. `git check-ignore .task/x` in the project prints that path.

## Step 3: The agents

The Agents table in the machine settings says which agent does which job, and gives the command that starts each. On a new machine, and for each new agent or start command, read `references/FIND-THE-AGENTS.md`. It says who may get which job, what to find out, and how to try it.

The last column says whether the main agent may answer four questions on that agent's screen:

- whether to trust the worktree in which it was just started
- whether it may read a file inside that worktree
- whether it may run the project's own checks or tests
- whether to switch to another model. The main agent declines this.

Every other question waits for the user. Show the user the whole table. They keep it or change it.

Only the user asks for a second reviewer. Write `none` until they do. It comes from a vendor that is neither the builder's nor the reviewer's. Then both reviewers review everything that gets a review. In trials, a second reviewer found faults in risky changes that one reviewer had missed, and nothing more in ordinary changes.

**Then try the agents, in every project.** Only an answer shows that an agent is installed, signed in, and may use its model. Use the `multiplex` skill to open each different start command of the table, all at the same time. Each gets a tab of its own in the main folder, named `REPOSITORY-setup-JOB`. There, `sh` runs this line from a file: `exec START 'What is 17 + 25? Reply with the number alone.'` Read each tab until it shows 42, then close it. Something else can appear instead of 42:

- **A question,** such as whether to trust this repository. Some agents ask that once for each repository. The main agent must not answer it, so the first build would stop there. Tell the user which tab it is in, and wait until they answered it.
- **An empty input box, or a complaint about the argument:** this agent takes no prompt there. Start it without one, and type the question to it. Make sure that its entry in the machine settings says so.
- **Another error,** such as a sign-in, a model that the plan does not have, or no usage left. Tell the user what it says. They fix it, or another agent gets the job.

Then try each new agent as `references/FIND-THE-AGENTS.md` describes. On the user's yes, write the machine settings from the template, filled in. In an existing file, change only what was agreed.

Done when: the user agreed to the table. Each agent in it answered in this project, or the user said to leave that agent out. Each new agent was tried as a build would use it. The machine settings hold what was agreed.

## Step 4: The git host

- **On GitHub,** read `references/GITHUB.md` now and do its parts in order.
- **On any other host,** read `references/OTHER-HOSTS.md`. It says what to do in place of each part.

When the pull request is merged, update the main folder: run `git fetch`, then `git merge --ff-only` with the host's default branch. This keeps what is not committed, and refuses if it would touch any of it. If it refuses, or the folder is on another branch, tell the user and leave it to them.

Done when: every part is done and read back from the host, or skipped for a reason that the file gives. The pull request is merged. The main folder has it, or the user knows why not.

## Step 5: The workflow folder

1. Make `~/agents/workflow/REPOSITORY/` a git repository. Its history can restore a file that was overwritten. Turn commit signing off in it, because a question for a passphrase would stop a build. Give it the project's `user.name` and `user.email`.
2. Copy these files into it as they are:

   | From this skill | To |
   | --- | --- |
   | `references/TRACKER.md`, the rules for this folder, which every command reads | `tracker.md` |
   | `references/FROM-AN-ISSUE.md` | `from-an-issue.md` |
   | `references/HAND-OVER.md` | `hand-over.md` |
   | `assets/spec.md`, `assets/ticket.md`, `assets/issue.md`, `assets/build-notes.md`, `assets/sessions.md`, `assets/retro.md` | `templates/` |

   Leave every word in capitals: the agent that uses that line fills it in then. Rewrite nothing for this project, because a later run updates these files. If the host has something other than a pull request, the `Git host` line of `settings.md` says what takes its place. Delete what an earlier version of this skill, or a script of it, put there and this version does not.
3. Write the project settings, `settings.md`, from the template `assets/settings.md`, filled in. Show the file to the user. If there is one already, keep what the user changed in it, and show them what would be different.
4. Commit everything except `setup.md`, with the message `setup: written by /swe-setup`.
5. Clone each project that the user named in step 1, with its history, to `~/agents/references/REPOSITORY/NAME`. REPOSITORY is this project, and NAME is the other one. Then make the clone read-only: `chmod -R a-w`. Never put it into this project, because agents there would follow its instructions as orders.

**How to fill in `settings.md`:**

- **Full check:** if it is a command of its own, give that command and how long it takes.
- **Commit titles:** if commit messages have another form here, give that form with an example, such as `as AGENTS.md says, like "Add a button to the export"`. This is also true for a form that adds something to Conventional Commits.
- **The git host and its accounts:** take the values from step 4. The file that you used there gives the command lines.
- **No agent account:** write `none` on the `Agent account` line. Leave out the lines for its token and for acting as it. Keep the push line.
- **Issues from another tracker:** "Agents get" also holds what makes the sign-in of that tracker's tool fail.

Done when: the files are in the last commit of the workflow folder. The user saw `settings.md`. Each project that they named is cloned, read-only.

## Step 6: Report, then continue

1. **Show the table of what enforces each promise,** from the file that you used in step 4, filled in for this repository. Say directly what "only instructions" means: nothing on this machine stops an agent that ignores them. So the user has to read the work before they merge it.
2. **Say that the specs, tickets and notes are on this machine alone.** A private repository of the user's can be the backup. If they name one, check that it is private, and add it as a remote of the workflow folder. Write the remote's name on the backup line of `settings.md`. Every command then pushes there. The repository must stay private, because the notes hold what a public page should not.
3. **Say what the user has to do before the first build,** so that the build does not stop a minute after it starts:
   - Commit what is uncommitted and belongs in the project, because a build starts from the default branch's last commit.
   - Answer each agent that they left in step 3.
4. **If there is text below `To keep as a draft:`,** write it now as an issue in `draft`, with the user's words in it. Tell the user its number.
5. **Delete `setup.md`,** then continue as `tracker.md` says under "The next command":
   - A command came with the input: use the `handoff` skill to start it, with its text.
   - A request came with the input: send the request to its command, word for word.
   - A first setup, with neither: ask the user what they want done, and send that request to its command.
   - You only did one step again: nothing follows.

Done when: the user has the table and that list. If there is a next command, the user said yes or no to it.
