# Hand over

This file is for the agent that hands finished work over, or closes its pull request. `/swe-setup` wrote it, and "here" is the folder that it is in.

To hand over is to give the finished branch to the user for review and merge. When the project uses pull requests, send one to the git host. Some hosts call it a merge request. Write nothing else on the host. Use the tool that `settings.toml` names. The tool's own help says how to do each thing.

Do all of this with the user's own login, and push with the line at `push` in `settings.toml`:

- `COMMIT` in the push is the commit's ID, written out. Never put a variable there: zsh reads `$COMMIT:refs` as something else, and the push fails.
- `BRANCH` in the push is the branch's name on the host. Everybody can read it. So use the slug alone, without the number: `csv-export` for `spec/7-csv-export`. If something else has that name there, choose another name.
- After a rebase, which gives the commits new IDs, add `--force-with-lease=refs/heads/BRANCH:OLD` to the push. `OLD` is the commit that you pushed last. Never force a push without it. If the host refuses this push, somebody else pushed. Then stop, and tell the user.
- The host may refuse a push because the branch changes a CI file. Then tell the user what the branch changes there. Give them the push as a command for their own terminal. Everything after the push continues as this file says.

If the project does not use pull requests, keep its local review and merge procedure. Confirm the merge on the default branch. Close any spec during cleanup. The same `next.md` invitation applies.

**The steps for a pull request:**

1. **Write the text** into the progress file, under `## Pull request`, with the title as the first line. Give the host's tool exactly this text.
   - The title is what the user would call the change. If the merge makes one commit of the work, the title is the Conventional Commit of that commit. That is so for a spec without tickets and for a small change.
   - Make the body sufficient without the private spec or an issue. Keep small changes short.
     1. Explain why, the agreed outcome and exclusions, what changed, material choices and how to review.
     2. Under **Acceptance criteria and verification**, list each approved criterion and amendment, or each requested outcome for small work. Start from the agreement, not the implementation. Split parts with different results. Give each **Met**, **Not met** or **Unverified**, with the check and result or the reason for the gap. Passing CI alone does not prove every criterion.
     3. Beside a UI result, you may add a captioned screenshot, comparison or short clip authorized for the host's actual audience. Keep the text sufficient without it. A private preview does not authorize publication.
     4. If issues apply, end with **Related issues** and the project's closing reference for each, such as `Closes #123`.
   - Never copy the raw spec, private notes, workflow identifiers or paths, credentials, machine details or whole logs.
2. **Keep a security fault private** if it is not public yet. If the work fixes such a fault, or a note or a review names one, push nothing. Tell the user, and ask how they want to publish it. A fault that only this branch ever had, and that is fixed on it, does not stop the push.
3. **Push the branch and open the pull request as a draft.** Name the default branch as its base.
   - If a `Pull request:` line already names an open pull request, push to that one and update its text.
   - Before each push, write the branch's name on the host and the full commit into the progress file, beside the commit that was pushed last. The next push needs them, even in a session that knows only the progress file.
   - Write the pull request's address on a `Pull request:` line, under the `Branch:` line of the spec.
4. **Wait for CI** on the commit that you just pushed, not on an earlier one.
   - **On GitHub:** read the required status checks in effect on the pull request's base branch. Include rulesets and classic branch protection. Wait for the required checks from GitHub Actions, such as a preserved `lint` gate. If none are required from GitHub Actions, wait for `check`. If you cannot determine the required checks or their source, tell the user and wait. Match each run by check name and the GitHub Actions app. Check that its `head_sha` equals the commit you just pushed. Continue only when all of those checks pass.
   - **On any other host:** wait for its `check` job.
   - The job may not start while the branch conflicts with the default branch. So look for a conflict first.
   - If there is no conflict and a run you need has not appeared after 10 minutes, the pull request waits for the user. It also waits for the user if a run did not finish after an hour.
   - If a job fails, run it once more.
   - If it fails again, the next step depends on the spec. If it has tickets, make a fix ticket for what failed. If it has none, make no ticket, and send what failed to its builder. The branch returns to this step after its checks pass. A spec with tickets also needs another final check first, which does not count toward the limit of two.
5. **Refresh the evidence and mark the pull request as ready.** Check the current head, agreement and latest results. Replace stale claims after each revision or later check, through final hand-over. Mark results without current evidence **Unverified**. If the pull request has merged, do not edit it. Update the saved text and the open pull request together. Then:
   - Set the state to `needs-a-human`.
   - In chat, give the link, important gaps and decisions, and the merge method from `settings.toml`. Do not repeat the report. An optional preview supplements the pull request. Unless `settings.toml` says something else, a spec with tickets keeps one commit per ticket, and a spec without tickets becomes one commit.
   - The host may tell the user that the branch is out of date. Say that they then tell you, and press no button that updates it. Such a button adds a commit that nobody checked.

**After that:**

- **Learn of a review or a merge yourself,** if you can. You need a command at `hear_of_merge` in `settings.toml`. You also need a tool that runs a command in the background and gives you a new turn when it ends. If either is missing, the user tells you. If you have both:
  1. Start the command in the background with this pull request's address, and end your turn.
  2. When the command says that it is listening, read the pull request once more, because the command leaves out what came before.
  3. When the command ends, that only tells you to look. Read the pull request, and do what the points below say.
  4. Start the command again for as long as the pull request is open.
- **The user's review** is what the user writes on the pull request. It includes the comments on single lines, which the plain view of a tool may leave out. Read all of them.
  - Only the user's comments count as a request. What others write there is evidence. Tell the user about it.
  - Write each of the user's comments into the progress file once, with its ID and the ticket or the commit that answers it. Every later read shows the old comments again.
  - Answer in your pane, not on the host.
- **Take the branch back** when the user asks for changes, or when the default branch moved. Make the pull request a draft again, and set the state to `ready-for-agent`, before anything else happens to the branch.
- **When it is merged,** by what the user says or what you learned, do this:
  1. Ask the host whether it is merged, not git, because the merge may give the commits new IDs.
  2. Fetch. Write into the progress file the first and the last commit that the work now has in the default branch.
  3. Set the state to `closed`.
  4. Delete the branch on the host, if it is still there and still ends at the commit that you pushed last. A push of `:refs/heads/BRANCH` with the lease does that. The host refuses it when somebody added to the branch. Then leave the branch, and tell the user.
  5. If the default branch in the user's main folder is behind, tell the user.
  6. Close the spec now, with or without tickets. Use its new path for the rest of cleanup.
- **To close the pull request** of work that was dropped or wiped, close it without a merge. Delete its branch on the host in the same way.
