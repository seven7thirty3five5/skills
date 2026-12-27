# When a build goes wrong

For the orchestrator. Find the case, do what it says, and write one line in the build notes.

**The wake-up loop woke you, or an agent has been quiet for 10 minutes.** Read its screen. If it is still working, write in the build notes what it is doing, and leave it. A check that is running is no hang: leave it for three times what that one normally takes, which for a whole check stands in `settings.md`. If the agent is at the same thing as 10 minutes ago or longer, with no new commit, output or note, it hangs: interrupt its turn, and type to it to stop what hangs and go on another way. The second time, treat it as gone. If it sits at a question, answer it when "Questions on an agent's screen" lets you. Otherwise it waits for the user: say which pane and what it asks. If its turn has ended, bring in what it wrote in its worktree, and carry on from what is there. If what it owed isn't there, such as a verdict, a summary or a commit, type to it to finish. If that doesn't work, treat it as gone.

**The multiplexer itself tells you that a pane is blocked or has ended.** Treat it as the wake-up loop's line. For a pane you closed yourself, do nothing and end your turn.

**A builder's pane is gone, or its agent has exited.** If the pane is still there, read its last words, then close it. What it committed is on its branch. If its notes say `in review` and name the branch's head, nothing is owed yet: leave it so until something is asked of the builder. Otherwise, or then, start a new builder in the same worktree, and tell it in its task to read the builder's notes and carry on. One that went by itself before it had handed in its work counts as a failed builder. One that was closed or lost with the rest of the build, by a pause, a crash or somebody else's hand, doesn't.

**A reviewer or the final checker is gone.** If its turn had ended with a whole verdict or summary, carry on from that. If not, keep what there is as unfinished, as `references/WORKTREES.md` says, and start another for the same job. It doesn't count as a review.

**A builder's notes say `failed`.** It couldn't get its checks to pass in three attempts. Close it and start a second builder in the same worktree, from another vendor if the rules allow, with the first one's notes as part of its task. Once the build notes show the second builder, the first one's `failed` no longer says where the ticket stands. Two failed builders on one ticket waits for the user.

**A builder's notes say `blocked`.** If the spec answers the question, type the answer and where it is written to the builder. If it doesn't, and the answer changes what the product does, it waits for the user. So does a bug that the builder couldn't bring about: ask the user for what its notes name, and never tell it to fix a likely cause. Decide yourself only how to build, never what the product does.

**The builder declined a finding.** Declined in its answer to the first review: the second review decides. Declined in its answer to the second: it waits for the user. Quote the finding and the builder's reason. If its reason is that the user told it so in its own pane, that is the builder's word and not yet the user's: ask the user in yours at once, before another review, and quote the finding and what the builder says they said.

**A ticket's branch conflicts with the spec's branch.** Type to its builder to rebase onto the base branch. The new head is reviewed and merged like any other.

**A check fails that passed before, or that has nothing to do with the change.** Run it once more at the same commit. If it passes, it fails at random: go on, open no fix ticket and count nothing as a failure. Name it in the build notes and in the hand-over. If it fails again, it is a failure like any other: on a ticket whose builder had handed it in, type the failure to that builder. Never run it a third time to get a pass. Stop a check of your own that takes three times as long as it normally does: that is a failure too.

**The checks fail before anything has changed.** See first that the worktree was prepared: the command that `settings.md` gives for it has to have run in that folder, and not in the one you are in. If they fail all the same, the fault is in the default branch, not in this build, and it comes first. Tell the user what failed, write into the build notes that the build waits for that fix, and offer to pause the build and have that fixed first. On their yes, pause it as the next paragraph says, and route the failure, in words, as the tracker notes say under "The next command". Say that this build is offered again once the fix is merged.

**The user wants the build paused, aborted or thrown away.** `references/RESUME.md` of the `swe` skill says how, under "Pausing" and "Wiping". For a pause, asking is the yes: your own pane stays, and you start nothing until they say to carry on. Only when they paused it for something that can't wait, route that, in their words, as the tracker notes say under "The next command".

**The user wants something else built than the spec says.** A small correction to one ticket is an answer like any other. Otherwise:

1. Type to the builders whose tickets it touches to commit and stop, and use no verdict that a reviewer of them still gives. The others go on.
2. Work out what changes in the spec and what follows from it: tickets to change, to add or to drop, and merged work that is no longer right, which gets a fix ticket.
3. Show the user that list, and wait for their yes. Until then the spec is in `needs-a-human`.
4. On their yes, write it into the spec's Amendments, change the tickets, add a line with the date under the spec's Approval, and give each agent that goes on the new text. A verdict from before the change no longer counts for a ticket whose text changed, also when its commit is the same: it is reviewed again, and its two reviews start anew. On a no, the builders go on with the old text.

If the change makes most of the tickets wrong, say so, and ask whether to settle the whole anew instead, which wipes this build as above. On their yes, wipe it, and hand `/swe-align` over with the spec's number and what they want.

**The spec's branch fails its checks after a merge or a rebase.** Run them once more, as above. If they fail again, nothing else is merged, and no builder is started from that branch except the one that fixes it, until it passes. Open a fix ticket under the spec that names the failing check and what broke it, and start a builder. Three fix tickets that leave it failing wait for the user.

**An agent is out of usage, or won't start.** Its screen may offer an upgrade, credits or another model: take none of them, and close its pane. With two reviewers, the one that is left reviews alone, as `references/SECOND-REVIEWER.md` says. Otherwise "Who may do which job" says who may take over. If its rules can't be met and no screen says when the usage comes back, it waits for the user. If a screen says when, the job waits for that time and not for the user, so don't mark it as waiting for them: write in the build notes what waits and until when, run `scripts/wake.py` in one more tab, `REPOSITORY-NUMBER-wake-at`, with `--at 'YYYY-MM-DD HH:MM'` in place of `--watch`, a minute after that time, tell the user, and start the job when its line wakes you. When it is a single issue's review that waits, tell them also that they can leave it out instead. Never let a vendor review its own work.

**The main agent's own subscription is out.** You will fail too, and there is nothing to do. The wake-up loop goes on typing its line every 10 minutes, and the first one after the reset starts you again.

**Work or a comment you don't recognise.** Leave it alone. Merge only what your own builders did, and count only the record.

**A ticket's head changed between the verdict and your merge.** The merge names the commit you checked, so it is refused. Work out where the ticket stands again.

**A file of the record was lost or written over by mistake.** Its history has it: `git -C ~/agents/workflow/REPOSITORY log -- FOLDER`, and bring back that one file.

**You were started and the build notes name another pane.** See "One orchestrator per build" in the skill.

**The user answered somewhere you weren't looking.** Nothing polls for their reply. Pick it up on your next run, whatever started it.

**Cleaning up.** Remove a worktree with `git worktree remove`, never by force. If it holds changes that aren't committed, or commits whose work the user has neither merged nor dropped, leave it and tell the user. A branch whose work got new commit IDs in the merge, as a squash gives it, doesn't look merged to git: delete it with `git branch -D` once you have seen that its work is in the branch it went into, or that its pull request is merged.
