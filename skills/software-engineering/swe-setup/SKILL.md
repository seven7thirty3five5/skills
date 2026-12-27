---
name: swe-setup
description: "Produces a project set up for the software-engineering workflow: a folder outside it for its settings, specs and tickets, the merge rules on its git host, one settings file for this machine's agents, each of them tried, and a report of what is enforced and what is not. Use for /swe-setup."
compatibility: "Requires git, python3, the workflow's other commands, a terminal multiplexer whose panes agents can open, the handoff and multiplex skills, a remote on a git host such as GitHub or GitLab, and the host's command line tool signed in with admin rights on the repository."
disable-model-invocation: true
---

# Prepare a repository

A run produces the two things that every other command of this workflow reads.

**The machine's settings** are one file for every project here, `~/.config/swe/settings.md`: which agent does which job and how each is started, where their sessions are found, and where this workflow's skills come from. The first setup on a machine writes it. A later one reads it back, so a change of agent or model is one edit.

**The record's folder** is `~/agents/workflow/REPOSITORY/`, outside the project. REPOSITORY is the name of the project's main folder, as in the path of a worktree. It is a small git repository of its own, and holds:

- `settings.md`, the settings file: the one command that checks a change, where issues come from, and the git host;
- `tracker.md`, the tracker notes: where each spec, ticket, review and note is kept, what each state means, and how finished work is handed over;
- `for-agents.md`, the part of that which an agent in a worktree reads;
- `record.py` and `templates/`, which make each piece of work with its own number and the same files, and find what doesn't belong.

Finished work reaches the user as one pull request on the project's git host. So a run also sets up an account for the agents there, and rules under which only the user merges, as far as the host can hold them. It ends with a report of what holds each promise. Run it as the user.

The text that came with the invocation names a step to redo, gives the user's answers ahead of time, or is empty. With no step named, go through every step: one whose "Done when" already holds is reported and skipped, so running this again is safe. It also brings every file in the record's folder that comes from `assets/workflow/` up to date. An answer given ahead of time counts as the user's answer to that step's question. Below the words `Next, once the setup is done:` stands the command that the user was on the way to, with its text. Keep it word for word for step 6, and do nothing of it here. What stands below a line `To keep as a draft:` is no part of that command: step 6 writes it down.

**Prerequisites.** Check these first, and stop and say which is missing:

- You are in the main folder of a git repository, not in a worktree of it, and it has at least one commit: a worktree can't be made without one. If the repository or its first commit is missing, offer to make it, the commit with a README, on the user's yes.
- The folder of `swe-apply` beside this skill's own, and `python3`, 3.9 or later: this command uses its script.
- This session runs in a pane of a terminal multiplexer, because every agent of this workflow works in one. `python3 PATH/swe-apply/scripts/panes.py check` says which it is, and `PATH` is the folder that this skill's own folder is in. Never say there is none from a guess.
- You have the `handoff` and `multiplex` skills, with which each step opens the next one and reads what an agent shows. They come from where this skill does.
- The repository's remote is on a git host, and the host's command line tool, such as `gh` or `glab`, is installed and signed in as the user with admin rights on it. Without a remote, give the user the whole command that makes the repository on their host, private unless they want it public, and pushes to it, and go on when they say that it is there.

**Done.** The record's folder holds these files and is committed in its own repository, `record.py check` finds nothing wrong there, git ignores `.workflow/` in the project's worktrees, the pull request from step 4 is merged, the user has the report from step 6, and the next command is started or in their hands.

**Progress.** Keep this list in your replies, and tick an item only when it holds:

- [ ] Prerequisites met
- [ ] 1. Look: the user has the report of what is there and what you propose, and has answered
- [ ] 2. Check command: agreed, with what prepares a worktree, and it passes in a fresh one
- [ ] 3. Agents: the machine's settings agreed and written, and every agent in them has answered here
- [ ] 4. Git host: the account, the files and the rules are done and read back, and the pull request is merged
- [ ] 5. The record's folder: its files are written and committed in its own repository
- [ ] 6. Report: the user has the table and the list of what to do before the first build, and has said yes or no to the next command

## Rules

1. **Show each change before you make it, and wait for a yes.** Settings outlast this session. When the user asked for the update itself, a file from `assets/workflow/` that nobody has edited, by the history and `git status` of the record's folder, needs no second yes: replace it, and say what changed in it.
2. **Read back what you changed.** A step is finished when the change shows, not when the command returned.
3. **Nothing of the workflow goes into the project.** All of it lives in the record's folder, where no tool that packs, publishes or deletes the project takes it along. What an agent needs of it is copied into a `.workflow/` in its worktree, which git is told to ignore. The project gets only what serves everyone who works on it: a check script where step 2 needs one, a CI workflow, the file that names who approves changes, and a few lines in `AGENTS.md` that name nothing of this workflow, because others may work here another way. They go in by step 4's one pull request, which the user merges.

## Step 1: Look, then ask once

Find all of this out yourself. Ask the user nothing that a command can tell you.

- **The project:** the default branch, the remote and its git host, an existing `~/agents/workflow/REPOSITORY/` and what is in it, the commands the project already has for formatting, lint, types and tests, and how long they take, the form of its commit messages, from its guide, its hooks and its history, and what it tells people and agents about itself: `AGENTS.md` or another file with instructions for agents, a glossary, records of decisions. If the project has a `.workflow/` of its own, stop and ask: agents get their copies under that name.
- **The machine:** the multiplexer, and the machine's settings, or another file that the user named for them. If the file is there, see that what it names still is. If it isn't, find out what belongs in it. `assets/machine/settings.md` is its template, and the one place in the workflow that names an agent, its command or its model. Which coding agents are installed, the template's and any other? Does one tool keep every agent's sessions, as the template's last section says? Where did the main agent install this workflow's skills from, may the user push there, and where on this machine is a clone of it?

**A record that is there already** names its main folder in its `settings.md`. If that is this one, the project was set up before, perhaps in an earlier clone: go on from what is there. Only if the record is about something else, which had this name before, propose to rename its folder. If it is another folder that still exists, stop: records, worktrees and panes go by the folder's name, so the user has to rename one of the two. With no record under this name, look whether another in `~/agents/workflow/` names this repository on the git host. If its main folder is still there, this is a second clone: ask in which of the two they work, and the record goes with that one. When the main folder was moved or renamed, propose to correct the line and the paths in the notes of open builds, to give the project's folders in `~/agents/workflow/`, `~/agents/worktrees/` and `~/agents/references/` its new name, and then to run `git worktree repair` with the path of each worktree.

**A project keeps the ways it has:** the form of its commit messages, and the name and place of its glossary and its decisions. When its instructions for agents are in a file that only one vendor's agents read, such as `CLAUDE.md`, propose to move what holds for every agent into `AGENTS.md`. What only that vendor's agents can use stays, below one line that points to `AGENTS.md`. Otherwise the other vendors' agents never see the rules, and the one that reads its own file may never see `AGENTS.md`. A number that the host adds to a title when it merges, such as `(#412)`, is no part of the form of commit messages, and no agent writes one. Where each pull request becomes one commit, ask whether a spec's should too, or keep one for each ticket.

Then read steps 2, 3 and 5, and give the user one message with what you found and what you propose from it: the check command, and the whole check if that is another one, what prepares a worktree and what worktrees share, the Agents table, and the line for the repository's exclude file. Under it ask what only they can say, each question with the answer you would give:

- Is what you found right, and may you go on with what you propose? Their yes to this is the yes that those three steps need. Ask again there only for what turns out otherwise.
- Where do this project's issues come from? Specs and tickets stay in the record: this is where an issue is read that somebody else wrote. It is the git host, unless they name another tracker, such as Linear or Jira. Then find the tool that reads it here, and read one issue with it.
- On a new machine: does the retro take the agents' sessions from that one tool, or from each agent's own files? And are the workflow's skills theirs to change, or somebody else's?
- Is there another open-source project that they want to bring something over from? Step 5 clones each one they name. They can add one at any time, by naming it in a talk or with `git clone`.

Done when: the user has the report with what you propose, and has answered.

## Step 2: One check command

One command runs everything a change must pass: formatting, lint, types, tests. Agents and people all run it, so that "it passes" means one thing. If the project has several commands, wrap them in one. If it has none, propose the smallest honest one. In a project with no code yet, that may only check that the files are there: say so, and write `(provisional: the first ticket brings the real checks)` after it in the settings file. If the command is more than one the project already has, make it a script that is committed, such as `scripts/check`, so that agents, people and CI all call the same thing and a ticket can extend it.

**When all of it takes more than about two minutes,** propose two commands, because each ticket runs the check command about four times. The check command is then the quick one: the formatting, the lint, the types and the tests that are done within that time. The whole check runs everything. It runs once on finished work, before the user gets it, and in CI. Say what the quick one leaves out.

Agents run them in worktrees: fresh checkouts that hold only what is committed, without installed dependencies, a virtual environment or an `.env` file. An agent may also have no network there and no way to read outside its worktree. So two more things belong to it:

- **What prepares a new worktree:** one command, which the orchestrator runs in each one before anything else and again when its commit changes, such as an install, or a copy of a file with test values. The checks then need nothing from outside the worktree. Never put real secrets in what it copies. `none` if a fresh checkout is enough.
- **What worktrees would share:** a database, a port, a service with one account. Give each worktree its own where the project allows it, such as a name taken from the folder. What is left is written down, and builds then let one agent work at a time.

None of these commands may name a path of this machine: CI runs them too.

The checks have to pass on the default branch as it is, because a builder can't make a branch pass that failed before it started. If one fails there, settle that with the user before going on: fix the cause, or narrow the command and write down what it leaves out. Files they need that aren't committed yet are the user's to commit: say which, and wait.

Done when: the check command, the whole check, what prepares a worktree and what worktrees share are agreed, and in a throwaway worktree of the default branch's last commit, which you then removed, the preparation ran and the checks passed. Do item 1 of step 5 now, and put a `.workflow/` folder with an untidy Markdown file and an untidy source file into that worktree first, because every agent's worktree will hold such files, and some formatters and linters don't know that git ignores them. If the check trips over it, the project's own settings for that tool have to leave the folder out: propose that change. Such a change and a new script go into step 4's pull request. Until that is merged, try them in the throwaway worktree, uncommitted. If running it leaves files that `git status` shows, such as a cache folder, say so: the project should ignore them before a build starts.

## Step 3: The agents

The Agents table comes from the machine's settings, or on a new machine from the template: which agent does which job, and the command that starts each. The last column says whether the orchestrator may answer four questions on that agent's screen by pressing Enter: whether to trust the worktree it was just started in, whether it may read a file inside that worktree, whether it may run the project's own checks or tests, and whether to switch to another model, which it declines. Every other question waits for the user. Show them the whole table: they keep it or change it. For a job whose agent isn't installed here, propose one that is. Its own help gives the start command: one that names the model, stays open as a live session, and lets it work in its worktree without asking for each step. If it can drive the user's own browser or screen, that is switched off there.

The table has to give the reviewer and the final checker a different vendor than the builder. A build checks this and starts nothing when it can't hold, because an agent that reviews its own vendor's work misses the same things. Give the reviewer a model at least as strong as the builder's. With only two vendors, the reviewer is the final checker too and nobody can stand in: write `none` for the stand-in, and tell the user that a build waits when either one is out of usage.

A second reviewer is the user's to ask for, and `none` until they do. It comes from a vendor that is neither the builder's nor the reviewer's, and then both review everything that gets a review. In trials it found faults in risky changes that one reviewer had missed, and nothing more in ordinary ones.

Then try them, in every project: only an answer shows that an agent is installed, signed in, and may use its model. Open each different start command of the table, all at the same time, with `panes.py open MAIN_FOLDER --tab REPOSITORY-setup-JOB --run FILE`, where FILE holds the line `exec START 'What is 17 + 25? Reply with the number alone.'`. With the `multiplex` skill loaded, read each until it shows 42, then close it with `panes.py close`. What can come instead:

- **A question,** such as whether to trust this repository, which some agents ask once for each. No orchestrator may answer it, so the first build would stop there. Tell the user which tab it is in, and wait until they have answered it.
- **An error,** such as a sign-in, a model that the plan doesn't have, or usage that has run out. Tell the user what it says. They put it right, or the job goes to another agent.

On a yes, write the machine's settings from the template, filled in, unless they are there and nothing changed.

Done when: the user has agreed the table, each agent in it has answered in this project or they said to leave that one, and the machine's settings hold what was agreed.

## Step 4: The git host

On GitHub, read `references/GITHUB.md` now and do its parts: the agent account, the files in one pull request, the merge rules, the user's merge of that pull request, and a trial of the agent account. On any other host, read `references/OTHER-HOSTS.md`, which says what to do in place of each part.

Done when: every part is done and read back from the host, or skipped for a reason that the file gives, the pull request is merged, and the main folder has it. For that, fetch, and bring in the host's default branch with `git merge --ff-only`, which keeps what isn't committed and refuses when it would touch any of it. If it refuses, or the folder is on another branch, tell the user and leave it to them.

## Step 5: The record's folder

1. Each agent gets its copies in a `.workflow/` in its worktree. Tell git to ignore that without changing any file in the repository: add the line `/.workflow/` to the repository's own exclude file, `info/exclude` in its common git folder, which every worktree shares, unless the line is there already. `.gitignore` is a committed file, so it is not the place.
2. Make `~/agents/workflow/REPOSITORY/`, and a git repository in it. Its history is what brings back a file that was overwritten. Turn commit signing off in that repository, because a question for a passphrase would stop a build, and give it the project's `user.name` and `user.email`.
3. Copy everything in `assets/workflow/` into it, as it is, templates included. Leave every word in capitals: whoever acts on that line fills it in then. Rewrite none of it for this project, because a later run brings these files up to date: where the host has something else than a pull request, the `Git host` line of `settings.md` says what stands in its place.
4. Write `settings.md` from the template below, filled in, and show it to the user. An existing one keeps what the user changed in it: show them what would be different.
5. Commit it all with `python3 ~/agents/workflow/REPOSITORY/record.py save setup "written by /swe-setup"`.
6. Clone each project that they named in step 1, with its history, to `~/agents/references/REPOSITORY/NAME`: REPOSITORY is this project, and NAME is the other one. Then make the clone read-only: `chmod -R a-w`. It never goes into this project, because agents there would take its instructions for orders.

```markdown
# Workflow settings

Written by /swe-setup on YYYY-MM-DD. Edit it by hand: every command of the workflow reads it when it starts.

- Main folder: `~/PATH`
- Default branch: main
- Check command: `COMMAND`
- Whole check: the check command
- Prepare a new worktree: none
- Shared by all worktrees: nothing
- Issues come from: GitHub, OWNER/REPO, read with `gh`
- Git host: GitHub, OWNER/REPO, public, with `gh`
- Commit titles: Conventional Commits
- Merge a spec with: "Rebase and merge"
- Merge a single issue with: "Squash and merge"
- Agent account: LOGIN, commits as NAME <EMAIL>
- Agent account's token expires: YYYY-MM-DD
- As the agent account: `COMMAND LINE`
- Push: `COMMAND LINE`
- Agents get: `GH_TOKEN=none`
- Maintainer: LOGIN
- Backup of this folder: none
- This machine's settings: `~/.config/swe/settings.md`
```

Where the whole check is a command of its own, its line gives that command and how long it takes. Where commit messages have another form here, also one that adds something to Conventional Commits, the line on commit titles gives that form with an example, such as `as AGENTS.md says, like "Add a button to the export"`. The lines about the git host and its accounts take their values from step 4, and its file gives the command lines for them. With no agent account, that line reads `none`, and the lines for its token and for acting as it are left out: the push line stays. If issues come from another tracker, "Agents get" also holds what makes its tool's sign-in fail.

Done when: the files are in the last commit of the record's repository, `python3 ~/agents/workflow/REPOSITORY/record.py check` finds nothing wrong, the user has seen `settings.md`, `git check-ignore .workflow/x` in the project prints that path, and each project they named is cloned, read-only.

## Step 6: Report, and go on

End with a table of what holds each promise, filled in for this repository, from the file you used in step 4. Be direct about what "only instructions" means: nothing on this machine stops an agent that ignores them, and the user has to read the work before they merge it.

Say too that the specs, tickets and notes are on this machine alone. A private repository of theirs can be its backup. If they name one, see that it is private, add it as a remote of the record's repository and write the remote's name on the backup line of `settings.md`: every command then pushes there. It must stay private, because the notes hold what a public page shouldn't.

Then say what the user has to do before the first build, so that it doesn't stop a minute after it starts: commit what is uncommitted and belongs in the project, because a build starts from the default branch's last commit, and answer each agent that they left in step 3.

If something came along below `To keep as a draft:`, write it down now as an issue in `draft`, with the user's words in it, and tell them its number. Last, go on, as the tracker notes that you wrote say under "The next command". Hand over the command that came with the invocation, with its text. After a first setup without one, hand `/swe` over alone, which asks the user what they want done. After a step that was only redone, nothing follows.

Done when: the user has the table and that list, and has said yes or no to the next command where there is one.
