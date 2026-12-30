# When a build goes wrong

For the main agent. Find the case, do what it says, and write one line in the progress file.

**Timeout for `check` on GitHub without a separate `full_check`:** use the measured runtime in `PROGRESS.md`. Apply this rule to both your checks and the checks that other agents run. Measure from the start of the check. If it still runs at three times the measured runtime, stop it and report a timeout as a failed check. If another agent runs it, interrupt that agent and tell it to stop the check and report the timeout.

If the runtime or start time is unknown, inspect the running check at 10 minutes, or after 10 quiet minutes if you do not know when it started. Do not stop it or count it as failed just because 10 minutes passed. Act on a failure or a hang that you can confirm. This rule takes precedence over the timeout and quiet-agent rules below while `check` runs.

**A wait ended, or an agent was quiet for 10 minutes.** Read the agent's screen.

- **It still works.** Write in the progress file what it does, and leave it. A check that runs is not a hang. Leave it for three times as long as that check normally takes. For a full check, that time is in `settings.toml`.
- **It hangs.** The agent does the same thing as 10 minutes ago or longer, with no new commit, output or note. Interrupt its turn. Type to it to stop what hangs, and to continue in another way. The second time, treat the agent as gone.
- **It shows a question.** Answer it if "Questions on an agent's screen" allows you to. Otherwise it waits for the user: say which pane it is and what it asks.
- **Its turn ended.** Look at what it wrote, as `references/WORKTREES.md` says, and continue from what is there. If something that it had to deliver is missing, such as a verdict, a summary or a commit, type to it to finish. If that does not work, treat the agent as gone.

**The multiplexer itself tells you that a pane is blocked or has ended.** Treat this as the end of a wait. For a pane that you closed yourself, do nothing.

**A builder's pane is gone, or its agent exited.** If the pane is still there, read its last words, then close it. What the builder committed is on its branch.

- If its notes say `in review` and name the branch's latest commit, the builder has nothing to deliver now. Do nothing until you need something from the builder.
- Otherwise, or when you need something from it, start a new builder in the same worktree. Tell it in its task to read the builder's notes and continue.
- A builder that stopped by itself before it handed in its work counts as a failed builder. A builder that was closed or lost with the rest of the build does not count. Causes of that are a pause, a crash, or another person who closed it.

**A reviewer or the final checker is gone.** If its turn ended with a whole verdict or summary, continue from that. If not, what is there is unfinished. Treat it as `references/WORKTREES.md` says, and start another agent for the same job. The unfinished one does not count as a review.

**A builder's notes say `failed`.** The builder could not make its checks pass in three attempts. Close it, and start a second builder in the same worktree, from another vendor if the rules allow it. The first builder's notes are part of its task. When the progress file shows the second builder, the first one's `failed` no longer counts for the ticket's stage. After two failed builders, the ticket waits for the user.

**A builder's notes say `blocked`.**

- If the spec answers the question, type the answer to the builder, and say where it is written.
- If the spec does not answer it, and the answer changes what the product does, it waits for the user.
- A bug that the builder could not reproduce also waits for the user. Ask the user for what the builder's notes name. Never tell the builder to fix a likely cause.
- Decide yourself only how to build, never what the product does.

**The builder declined a finding.**

- **In its answer to the first review:** the second review decides.
- **In its answer to the second review:** it waits for the user. Quote the finding and the builder's reason.
- **Its reason is that the user told it so in its own pane:** that is the builder's word, and not yet the user's. Ask the user in your pane at once, before another review. Quote the finding, and what the builder says that the user said.

**A ticket's branch conflicts with the spec's branch.** Type to its builder to rebase onto the base branch. The new latest commit is reviewed and merged like any other.

**A check fails that passed before, or that has nothing to do with the change.** Run it once more at the same commit.

- **It passes:** it fails at random. Continue, write no fix ticket, and count nothing as a failure. Name the check in the progress file and in the hand-over.
- **It fails again:** it is a failure like any other. If it is on a ticket that its builder handed in already, type the failure to that builder.
- Never run it a third time to get a pass.
- Stop a check of your own that takes three times as long as it normally does. That is also a failure.

**The checks fail before anything changed.** First check that the worktree was prepared. The command that `settings.toml` gives for this must have run in that folder, and not in the folder that you are in. If the checks still fail, the fault is in the default branch and not in this build. It comes first:

1. Tell the user what failed.
2. Write into the progress file that the build waits for that fix.
3. Offer to pause the build and to have that failure fixed first.
4. On the user's yes, write the failure down as something to keep for later, and pause the build. `tracker.md` says how to do both.
5. Tell the user to type `/swe` with the number of that draft. Say that this build is offered again when the fix is merged.

**The user wants to pause the build.** That request is already the yes. Do what `tracker.md` says for a pause. Then start nothing until the user says to continue.

**The user wants to abort the build, or to throw it away.** Remove nothing yourself. Pause the build as `tracker.md` says, so that no agent continues. Then tell the user to type `/swe wipe NUMBER` here. That command shows what would be deleted, and asks once.

**The user wants something else built than the spec says.** A small correction to one ticket is an answer like any other. Otherwise:

1. Type to the builders whose tickets it changes to commit and stop. If a reviewer of those tickets still gives a verdict, ignore it. The other builders continue.
2. Find out what changes in the spec, and what follows from it: tickets to change, to add or to drop. Merged work that is no longer right gets a fix ticket.
3. Show the user that list, and wait for their yes. Until then the spec is in `needs-a-human`.
4. On the user's yes:
   - Write the change into the spec's Amendments, and change the tickets.
   - Add a line with the date under the spec's Approval.
   - Save. Tell each agent that continues to read the changed files again, and name them.
   - If a ticket's text changed, a verdict from before the change no longer counts, even if the commit is the same. That ticket is reviewed again, and its two reviews start again.
5. On a no, the builders continue with the old text.

If the change makes most of the tickets wrong, say so. Ask whether to decide the whole again instead, and say that this wipes the build. On the user's yes, write what they want as a comment into the spec, and save. Then do what the paragraph above says.

**The spec's branch fails its checks after a merge or a rebase.** Run them once more, as above. If they fail again:

- Until the branch passes, merge nothing else. Start no builder from that branch except the one that fixes it.
- Write a fix ticket under the spec that names the failing check and what broke it. Start a builder.
- If the branch still fails after three fix tickets, it waits for the user.

**An agent is out of usage, or does not start.** Its screen may offer an upgrade, credits or another model. Take none of them, and close its pane.

- With two reviewers, the other one reviews alone, as `references/SECOND-REVIEWER.md` says.
- Otherwise, "Who may do which job" says which agent may take the job.
- If its rules cannot be met and no screen says when the usage returns, the job waits for the user.
- If its rules cannot be met and a screen says when, the job waits for that time and not for the user. Do not mark it as waiting for them:
  1. Write in the progress file what waits and until when, and tell the user.
  2. Start the job in the first run after that time. While other agents work, look at the clock in every run.
  3. When no agent works, let one command wait until a minute after that time. Run it in the same place as any other wait, and keep the machine awake.
  4. If it is the review of a spec without tickets that waits, tell the user that they can also leave it out.
- Never let a vendor review its own work where rule 1 of "Who may do which job" does not allow it.

**The main agent itself is out of usage.** Your turn ends with an error, and nothing starts you again by itself. Your agents finish what they do now, and what they write stays in the spec folder and in their worktrees. When the usage is back, any word from the user starts the next run. A wait that ends in the background does this too. That run continues from what is in the workflow folder.

**There is work or a comment that you do not recognise.** Leave it alone. Merge only what your own builders did, and count only what is in the workflow folder.

**A ticket's latest commit changed between the verdict and your merge.** The merge names the commit that you checked, so it is refused. Find the ticket's stage again.

**A file in the workflow folder was lost or replaced by mistake.** The folder's history has it: `git -C ~/agents/workflow/REPOSITORY log -- FILE`. Restore only that file.

**You were started, and the progress file names another pane.** Read "One main agent per build" in `SKILL.md`.

**The user answered somewhere that you did not look.** Nothing looks for their reply for you. Read it on your next run, whatever started that run.
