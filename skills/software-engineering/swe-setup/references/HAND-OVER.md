# Hand over

This file is for the agent that hands finished work over, or closes its pull request. `/swe-setup` wrote it, and "here" is the folder that it is in.

To hand over is to give the finished branch to the user for review and merge. The work goes to the git host as one pull request, which some hosts call a merge request. Write nothing else on the host. Use the tool that `settings.toml` names. The tool's own help says how to do each thing.

**Which account to use.** Read with the user's own login. Do everything that changes something on the host as the agent account, so that the host can require the user's approval. That is: push the branch, open the pull request, change it, and run a check again.

`settings.toml` has the two commands for this, which the setup tried: `run_as`, in which `COMMAND` stands for any command, and `push`. If there is no `[agent_account]`, the user chose that. Then do the same things as the user.

- `COMMIT` in the push is the commit's ID, written out. Never put a variable there: zsh reads `$COMMIT:refs` as something else, and the push fails.
- `BRANCH` in the push is the branch's name on the host. Everybody can read it. So use the slug alone, without the number: `csv-export` for `spec/7-csv-export`. If something else has that name there, choose another name.
- After a rebase, which gives the commits new IDs, add `--force-with-lease=refs/heads/BRANCH:OLD` to the push. `OLD` is the commit that you pushed last. Never force a push without it. If the host refuses this push, somebody else pushed. Then stop, and tell the user.
- Keep the token out of every file and every line that you print. Never switch the account that the host's tool is signed in with, because that changes the whole machine.
- If the host refuses the token, it may have expired. `settings.toml` has the date. Tell the user, and do not use their login in its place.
- The host may refuse a push because the branch changes a CI file. Then tell the user what the branch changes there. Give them the push as a command for their own terminal. Everything after the push continues as this file says.

**The steps:**

1. **Write the text** into the progress file, under `## Pull request`, with the title as the first line. Give the host's tool exactly this text.
   - The title is what the user would call the change. If the merge makes one commit of the work, the title is the Conventional Commit of that commit. That is so for a spec without tickets and for a small change.
   - The body says:
     - what changes and why
     - how to see it work
     - which commands were run, with their results
     - what nobody checked
     - each choice that was made where the spec left one open. Leave out the wording of messages, and what nobody who uses the product would notice.
   - If the work came from issues on the host, end the body with `Closes #123` for each.
   - On a public repository everybody reads this text. Write no secret, no private data and no detail of this machine. Paste no whole log. Write no number, name or path from the workflow folder.
2. **Keep a security fault private** if it is not public yet. If the work fixes such a fault, or a note or a review names one, push nothing. Tell the user, and ask how they want to publish it. A fault that only this branch ever had, and that is fixed on it, does not stop the push.
3. **Push the branch and open the pull request as a draft.** Name the default branch as its base.
   - If a `Pull request:` line already names an open pull request, push to that one and update its text.
   - Before each push, write the branch's name on the host and the full commit into the progress file, beside the commit that was pushed last. The next push needs them, even in a session that knows only the progress file.
   - Write the pull request's address on a `Pull request:` line, under the `Branch:` line of the spec.
4. **Wait for its `check` job** on the commit that you just pushed, not on an earlier one.
   - The job may not start while the branch conflicts with the default branch. So look for a conflict first.
   - If there is no conflict and no run appeared after 10 minutes, the pull request waits for the user. It also waits for the user if a run did not finish after an hour.
   - If the job fails, run it once more.
   - If it fails again, the next step depends on the spec. If it has tickets, make a fix ticket for what failed. If it has none, make no ticket, and send what failed to its builder. The branch returns to this step after its checks pass. A spec with tickets also needs another final check first, which does not count toward the limit of two.
5. **Mark the pull request as ready.** Then:
   - Ask for the user's review on the host.
   - Set the state to `needs-a-human`.
   - Tell the user in your pane, with the way to merge that `settings.toml` gives. Unless `settings.toml` says something else, a spec with tickets keeps one commit per ticket, and a spec without tickets becomes one commit.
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
  6. Close a spec without tickets now, and a spec with tickets after its retro.
- **To close the pull request** of work that was dropped or wiped, close it without a merge. Delete its branch on the host in the same way.
