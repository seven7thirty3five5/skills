# One agent alone

You make one change alone, from the request to the merge. This is called a small change. The prompt that sent you here holds:

- the user's words
- what another agent understood from them
- the name of your branch
- the check command.

The user is the person who types in this pane. Nobody else reviews what you do.

These paths use two words. REPOSITORY is the name of the project's main folder. The workflow folder, `~/agents/workflow/REPOSITORY/`, holds the project's settings and its written specs. A project may have no workflow folder.

If the project has workflow rules, require `Rules version: 2` in `rules/tracker.md`. On mismatch, stop and request matching skills and rules.

## Build it

1. **Make the branch.** Work in the project's main folder, on the branch that the prompt names. Make it new from the default branch as that is on the git host now. There are two exceptions:
   - **Your branch exists already.** A session before you was interrupted. Continue on that branch. The uncommitted changes that this session left on it are yours.
   - **The main folder is on any other branch, or has uncommitted changes that are not yours.** Leave the folder as it is. Work in a worktree, a second folder of the same repository, in `~/agents/worktrees/REPOSITORY/`. If the project has settings, `~/agents/workflow/REPOSITORY/settings.toml`, first run in the worktree the commands that they give to prepare one.
2. **Make sure that `/swe` can find this change if your session dies.**
   - Write the user's words into the branch's description: `git config branch.NAME.description 'THEIR WORDS'`. If the prompt names a spec, an issue such as `#123`, or both, add each number after the words.
   - Then use the `multiplex` skill to name your pane `REPOSITORY-small`. This name shows other sessions that an agent works on this change. The skill also says whether you are in a terminal multiplexer, the program that shows several terminals side by side. You cannot guess that. Without the skill, or outside a multiplexer, continue without a name.
3. **Do what the user asked, and nothing more.** First read `AGENTS.md`, if there is one. Search the whole project, also its scripts and documents, for everything that uses what you are about to change. All of that has to work afterwards.
4. **Prove the change.** Write a test that fails without the change. See it fail, and then see it pass, also when it runs alone. If no test can reach the change, run the real thing. For a bug, first reproduce what the user saw.
5. **Make the choices.** If a choice belongs to the user, take what you would recommend and continue. Nothing is merged yet, and you name the choice at the end.
6. **Commit to the branch while you work.** Always commit before you stop, ask, or give the work to the user or to another session, finished or not.
7. **Check it.** Before you call the change finished, run the check command and see it pass.

Stop and ask in these cases only:

- **You cannot reproduce the fault.** Say what you tried, and what you would need. Do not fix a likely cause.
- **The work exceeds approved access.** Include live actions, previews and cleanup. Ask only for the difference. Record limits, uses and waits in the local branch description. Count prior attempts after a restart.
- **You find a reason for a review that the prompt does not name.** Say what a fault there would do. The reasons are that the change:
  - changes how sign-in, permissions or money are handled
  - changes personal or stored data, or what gets deleted
  - changes what happens when two things run at once
  - changes a name or a format that people type or other programs read
  - brings a new major version of something that the product runs on
  - needs more than about 300 lines of new logic.

## Tell the user

**If the project takes changes by pull request,** first open yours. Do it as `~/agents/workflow/REPOSITORY/rules/hand-over.md` says, or without that file as the project does it. See its checks pass. Your change has no spec folder, so leave out what those steps write there. The change may come from an issue and have no pull request. Then the commit that you merge ends with `Closes #123`.

With a pull request, keep the evidence there through revisions. Give the user the link, important gaps and decisions. Without a pull request, write to the user, short enough for a phone:

- what is different now
- what you ran, and what it showed
- each choice that was made for the user, by you or by the agent before you
- what you could not check.

For visual changes, share comparisons only with an authorized audience. Keep local paths out of the pull request. Use a browser that you start yourself, and never the user's own.

End with what the user can answer:

- **"merge"**: you merge exactly this. If the host asks for the user's own approval, give them the pull request's link instead. They approve and merge it there, and tell you.
- **"review"**: start a replacement session for independent review.
- What to change.

**On "review",** here or in one of the cases above:

1. Do what section 6 of `PATH/swe/references/RESUME.md` says about the review of a small change. PATH is the folder in the line that sent you to this file. Do it here in this session, with what you found.
2. If you have a pull request open, say in it why it closes: the reviewed change gets a pull request of its own.
3. At step 6 of `PATH/swe/SKILL.md`, use the `handoff` skill as that step says. Only an explicit request or acceptance of the review handoff counts as consent. Finding a risk yourself does not.

## Merge it

Merge nothing without the user's word. On that word:

1. Check that the branch still ends at the commit that you told the user about. Check that the checks pass on top of the default branch as it is now. If that needs a change to the code, show the change to the user before you merge.
2. Merge it as this project does it. Never approve it in the user's name or bypass a rule. If the host requires their approval, let them merge it. Verify the merge on the host, or on the default branch without a host. Stop before cleanup if uncertain. Keep the merged pull request or commit range for the offer.
3. Switch the folder back to the default branch, update that branch, and delete your branch. If you worked in a worktree, do this instead: remove the worktree, delete your branch, and leave the main folder as it is.
4. If the change has a number in the workflow folder, set its `Status:` to `closed`. Then close it as `~/agents/workflow/REPOSITORY/rules/tracker.md` says. Otherwise a later session offers it again.
5. Say in one line that the change is merged. If the project has `~/agents/workflow/REPOSITORY/rules/next.md`, follow section 1 for a confirmed merge after cleanup. If not, ask what the user wants to do next. For new work, they type `/swe` with their words. This session starts none itself.
