# One agent alone

You make one change by yourself, from the request to the merge. The prompt that sent you here has the user's words, what another agent made of them, the name of your branch and the check command. The user is the person who types in this pane, and nobody else reviews what you do.

## Build it

1. Work in the project's main folder, on the branch that the prompt names, made anew from the default branch as it is on the git host now. If your branch is there already, a session before you was cut off: go on with it, and what that left uncommitted on it is yours. If the folder is on any other branch, or holds changes that aren't committed and aren't yours, leave it as it is, and work in a worktree under `~/agents/worktrees/REPOSITORY/` instead. Where the project has settings, `~/agents/workflow/REPOSITORY/settings.md`, first run in the worktree what they give for preparing one. REPOSITORY is the name of the main folder, in both paths.
2. Make sure that `/swe` can find this change when your session dies. Save the user's words with your branch, and behind them the number in the record and the issue, such as `#123`, if the prompt names one: `git config branch.NAME.description 'THEIR WORDS'`. After that, use the `multiplex` skill to name your pane `REPOSITORY-small`: by that name another session sees that this change has somebody at work on it. The skill also says whether you are in a multiplexer at all, which nobody can guess. Without the skill, or outside one, go on without a name.
3. Do what they asked and nothing more. Read `AGENTS.md` first, if there is one, and search the whole project, its scripts and documents too, for whatever uses what you are about to change: that has to go on working.
4. Prove it: write a test that fails without the change, see it fail, and then see it pass, also when it runs by itself. Where no test reaches it, run the real thing. For a bug, first bring about what the user saw.
5. Where a choice is theirs to make, take what you would recommend and go on: nothing is merged yet, and you name it at the end.
6. Commit to the branch as you go, and always before you stop, ask or hand over, finished or not. Before you call it finished, run the check command and see it pass, and then the whole check, where the project's settings name another one.

Stop and ask in these cases only:

- **You can't bring the fault about.** Say what you tried and what you would need. Don't fix a likely cause.
- **Something live would be touched,** such as a server, a mailbox or somebody's data.
- **You find a reason for a review that the prompt doesn't name:** it would change how sign-in, permissions or money are handled, personal or stored data, what gets deleted, what happens when two things run at once, or a name or a format that people type or other programs read, or it brings a new major version of something the product runs on, or it takes more than about 300 lines of new logic. Say what a fault there would do.

## Tell the user

Where the project takes changes by pull request, open yours first, as `~/agents/workflow/REPOSITORY/hand-over.md` says, or without that file as the project does it, and see its checks pass. A change like yours has no folder in the record, so leave out what those steps write there. If it came from an issue and there is no pull request, the commit that is merged ends with `Closes #123`.

Then write to them, short enough for a phone: what is different now, what you ran and what it showed, each choice that was made for them, by you or by the agent before you, and what you couldn't check. If it is something to look at, make pictures of it, before and after, in a browser that you start yourself and never in the user's own, and give their paths. End with what they can answer:

- **"merge"**, and you merge exactly this. Where the host asks for their own approval, give them the pull request's link instead: they approve and merge it there, and tell you.
- **"review"**, and another agent looks at it first.
- What to change.

On "review", here or in one of the cases above, do what `PATH/swe/references/RESUME.md` says in item 7 to have a small change reviewed, here in this session, with what you found. Say in the pull request, if you have one open, why it closes: what gets reviewed has one of its own. When that comes to step 6 of `PATH/swe/SKILL.md`, use the `handoff` skill as it says there, and tell it that their word was the yes: it then sends without another question.

## Merge it

Merge nothing without their word. On it:

1. See that the branch still ends at the commit that you told them about, and that the checks pass on top of the default branch as it is now. If that takes a change to the code, show it to them before you merge.
2. Merge it the way this project does it. Never approve it in the user's name, and never use a right of theirs to get past a rule: where the host asks for their own approval, they merge it there, and you go on once they have.
3. Switch the folder back to the default branch, bring that up to date, and delete your branch. If you worked in a worktree, remove it and your branch, and leave the folder as it is.
4. If the change has a number in the record, set its `Status:` to `closed` and close it as `~/agents/workflow/REPOSITORY/tracker.md` says, or it is offered again.
5. Say in a line that it is in. Where the project has that `tracker.md`, go on as it says under "The next command" for a finished piece of work. Without one, ask what they want to do next. Whatever they answer, also something small, is a request: follow `PATH/swe/SKILL.md` with it here, in this session. It opens a new session for the work, and this one changes nothing itself.
