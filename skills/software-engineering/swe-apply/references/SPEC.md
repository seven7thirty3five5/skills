# A spec

Steps 2 to 5 of `SKILL.md`, for a spec and its tickets.

## Step 2: Build the tickets

Make the spec's branch, `spec/NUMBER-SLUG`, from the default branch. What isn't committed there isn't in the build: if the main folder shows uncommitted changes, tell the user once. Before the first builder starts, make sure the checks pass on the spec's branch as it is. If they fail, and the spec isn't there to fix that failure, start nothing and see `TROUBLE.md`.

On every run, work out where each ticket stands from the record: which tickets block which, the branches, the builders' notes, the verdicts and answers, and the build notes. The build notes say what you have already started and whom you have already told, so that no run does the same thing twice.

| Where it stands | How you know | What you do |
| --- | --- | --- |
| Waiting | a ticket that blocks it isn't merged | nothing |
| Free to start | nothing blocks it, and the build notes show no builder | start a builder |
| Being built | the build notes show a builder, and its checks don't pass yet | nothing, unless it has been quiet too long or its notes say blocked or failed |
| Under review | the build notes show a review started, and no verdict since | nothing |
| To review | its checks pass, a review is left, none is running, and one of: no verdict yet; an `ANSWER:` to the last verdict that names the head commit; a head that has moved since a `pass` | start its reviewer, or type to it for its second review |
| To fix | the latest verdict says `changes`, and no `ANSWER:` follows it yet | tell its builder the review is in, once |
| Not verified | the latest verdict says `unverified`, or lists under `Not verified` something that nobody has run since | first what it says to fix. Then it waits for the user, whatever reviews are left: they give what is missing, and the same review is finished, or they say to merge without it |
| To merge | its checks pass, and a `pass` verdict, or the user's word to merge without one, names the head commit | merge it into the spec's branch |
| Merged | its line says `merged`, or a commit with its title is in the spec's branch | nothing, once the build notes say how the checks went after it. Until then, run them first |
| Waiting for the user | the build notes say so, and no answer follows | nothing until the user answers |

A ticket needs the user's OK if the spec's approval lists it, or a verdict on it carries a `STOP:` line. Such a ticket is never merged without the user's answer: when it would otherwise be merged, it waits for them.

When no review is left, an unanswered `changes` verdict is still to fix, and a second answer that declines a finding waits for the user. Anything else whose head has no `pass` verdict and that isn't "Not verified", such as a second answer that fixed everything or a rebase after a pass, is merged once its checks pass at its head commit, and you list that commit in the build notes for the final check to look at first.

**Start a builder.** Name its branch for the ticket's slice: a short slug of what the ticket delivers, from its title without the Conventional Commit prefix, such as `export-button`. If that name is taken, add the ticket's number to the end. Cut it from the head of the spec's branch, in a worktree at `~/agents/worktrees/REPOSITORY/NUMBER/SLICE`: the spec's number, then the branch. Write the builder and its branch into the build notes, then start the builder's agent there with `agents/BUILDER.md`. Run side by side only tickets that don't touch the same code, and none at all where `settings.md` says that worktrees share something, such as a database or a port: there, one agent works at a time.

**Review.** Make a detached worktree of the ticket's head commit at the builder's path with `-review` added, and start the reviewer there with `agents/REVIEWER.md`. A second review is the same reviewer's second turn: move its worktree to the new head, then type to it. A ticket gets two reviews at most.

**Merge.** If the checks failed at the head of the spec's branch, only a fix ticket may be merged. Then merge the ticket into the spec's branch as one commit, in a way that is refused if the ticket's head is no longer the commit you just found fit. Tell the user, once, the choices its builder's notes list as left open by the ticket, and keep them in the build notes: that holds nothing up, and one they overrule becomes a fix ticket. Then close the ticket, its panes, its worktrees and its branch, and check the spec's branch at its new commit. If that fails twice, open a fix ticket under the spec that names what failed, and start a builder on it. If the default branch has moved and no agent is working, rebase as step 3 says before the next builder starts.

**A fresh session.** When you have merged three or more tickets since you took the build, no agent of it is open and nothing waits for the user, hand the build over before you start anything else, the final check included. Write that in the build notes, and open the main agent on this command with the spec's number, as the tracker notes say under "Open the main agent".

Done when: every ticket is merged or dropped, and the checks pass at the head of the spec's branch.

## Step 3: Final check

When every ticket is merged or dropped and the spec's branch passes its checks, work in its worktree at `~/agents/worktrees/REPOSITORY/NUMBER/final`. If the default branch has moved, rebase onto it there and check again. A final check from before a rebase no longer counts, conflict or not. If the rebase conflicts, leave it stopped there, start a builder to resolve it and then a reviewer to check the resolution, and say so in each task: their instructions have a section for it. Treat the pair as a ticket's: `changes` goes back to that builder, a `STOP:` line waits for the user, two reviews at most, and when a ticket in its place would be merged, close both and go on.

Then start the final checker there with `agents/FINAL-CHECKER.md`, the whole check from `settings.md` as its check command, and in its task the commits that were merged without a review of their final form. Read the whole summary: one that shows a criterion failing or not run, or a finding it says must change, is a failure, whatever its first line says. A criterion it couldn't run for want of access waits for the user. Its other failures together become one fix ticket through the same steps, or more than one only where they can be built side by side, and then the final check runs again. Each final check is done by a fresh agent: close the last one and bring the worktree to the head of the spec's branch first. After a second failure, start nothing more, and hand the branch over with the failures shown. A final check repeated only because of a rebase doesn't count toward the two.

Done when: a `FINAL CHECK: pass` summary that shows no failure names the head of the spec's branch, or a second final check has failed and the build notes say so.

## Step 4: Hand over

Hand the spec's branch to the user as the tracker notes say, with what nobody verified, the checks that failed at random, what the builders noted for a later ticket and the reviewers' notes that were left as they are, then end your turn. They tell you when they have reviewed or merged. If they ask for changes, take the hand-over back as the tracker notes say: together they become one fix ticket, or more only where those can be built side by side, the count of final checks starts again, and the branch comes back. If their merge is refused because the default branch has moved, take the hand-over back too, and go back to step 3.

Done when: the user has merged the spec's branch.

## Step 5: After the merge

Remove every worktree and branch of this build and the folder `~/agents/worktrees/REPOSITORY/NUMBER`, and close every pane of it but yours, with `panes.py close --all REPOSITORY-NUMBER`. Then open the main agent on `/swe-retro NUMBER`, as the tracker notes say.

Done when: `git worktree list` and `panes.py list` show nothing of this build but your own pane, and the retro is at work.
