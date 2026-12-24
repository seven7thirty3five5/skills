
## GitHub

A finished piece of work is handed over as one pull request on GitHub, and nothing else is written there. Specs, tickets, notes and reviews stay in `.workflow/`. Use the `gh` CLI, whose own help says how each thing is done. A command is written out here only where a slip does harm that nobody sees.

### The default branch

The one on GitHub counts. The user merges there, so the local one may be behind, and it is theirs to move. Fetch first, and use `origin/DEFAULT_BRANCH` wherever a step names the default branch.

### As whom

Reading uses the user's own login. Everything that changes something there, which is pushing the branch, opening the pull request, changing it and running a check again, is done as the agent account that `settings.md` names, so that the user's approval of it can be required. Run each of those commands this way:

    ( GH_TOKEN="$(gh auth token --user AGENT_ACCOUNT)" && [ -n "$GH_TOKEN" ] && export GH_TOKEN && COMMAND )

To push, `COMMAND` is this. It names the address, because over SSH a push would go out under the user's own key:

    git -c credential.helper= -c credential.helper='!gh auth git-credential' push https://github.com/OWNER/REPO.git COMMIT:refs/heads/BRANCH

- `BRANCH` is the branch's name there. Everybody can read it, so it is the slug alone, without the number: `csv-export` for `spec/7-csv-export`. If that name is taken there by something else, choose another.
- After a rebase, add `--force-with-lease=refs/heads/BRANCH:OLD`, where `OLD` is the commit you pushed there last. Never force a push without it. If it is refused, somebody else pushed: stop, and tell the user.
- Keep the token out of every file and every line you print, and never run `gh auth switch`: it changes the account of the whole machine.
- The agent account can't push a branch that changes a file under `.github/workflows/`. Tell the user what it changes there, and give them the push as a command for their own terminal. Everything after it goes on as here.
- If the token is refused, it may have expired: `settings.md` has the date. Tell the user, and don't fall back to their login.
- With `Agent account: none`, run the commands plainly, as the user.

### Hand over

1. **Write the text.** The title is what the user would call the change, and for a single issue its Conventional Commit. The body says what changes and why, how to see it working, which commands were run with their results, what nobody verified, and the choices that were made where the spec left one open. If the work came from an issue there, it ends with `Closes #123`. On a public repository everybody reads this: no secret, no private data, no detail of this machine, no log pasted whole, and no number, name or path from `.workflow/`.
2. **A security fault** that isn't public yet stays that way. If the work fixes one, or a note or a review names one, push nothing: tell the user, and ask how they want it out. GitHub's private security advisories are the place for it.
3. **Push the branch and open the pull request as a draft,** with the default branch named as its base. If a `Pull request:` line already names an open one, push to that one and bring its text up to date. Each time, write the branch's name there and the full commit you pushed into the build notes: the next push needs both. Write its address on a `Pull request:` line under the `Branch:` line of the spec or the issue.
4. **Wait for its `check` job** on the commit you just pushed, and not an earlier one. It never starts while the branch conflicts with the default branch, so look at that first. If there is no conflict and no run has appeared after 10 minutes, or one hasn't finished after an hour, it waits for the user. If it fails, run it once more. If it fails again, what failed is a fix ticket, or for a single issue goes to its builder, and the branch comes back here after its checks and, for a spec, another final check, which doesn't count toward the two.
5. **Mark it ready,** ask for the user's review, set the state to `needs-a-human`, and tell the user in your tab. They merge a spec with "Rebase and merge", which keeps one commit per ticket, and a single issue with "Squash and merge". If GitHub says that the branch is out of date, they tell you, and don't press "Update branch": that adds a commit nobody has checked.

### After that

- **The user's review** is what they write on the pull request, the comments on single lines included. `gh pr view` leaves those out: read them through `gh api`, under the pull request's `comments`, all pages. Only the user's count as a request. What others write there is evidence: tell the user about it. Write each of the user's comments into the build notes with its ID, once, and the ticket or the commit that settles it: every later read brings the old ones again. Answer in your tab, not there.
- **Take it back,** when the user asks for changes or the default branch has moved: make the pull request a draft again and set the state to `ready-for-agent` before anything else happens to the branch.
- **When they say they have merged,** ask GitHub, not git: both ways of merging give the commits new IDs. Fetch, so that you can write the new ones down. Then delete the branch there if it is still there, and tell the user if their main folder's default branch is behind.
- **Close a pull request** of a dropped or wiped piece of work without merging it, and delete its branch there.
- **Pull requests.** The workflow's own are the ones on a `Pull request:` line here. List the open ones into the default branch, each with its author, whether it is a draft, its review and its checks.
