
## Hand over

Nothing here goes to GitHub or any other host. The user merges in their own terminal, and nobody else touches the default branch: never run these commands yourself. They are written out because the user pastes them onto their own branch.

- **A spec.** Set its state to `needs-a-human`. Tell the user in your tab that the branch is ready and where the final check's summary is, and give them these commands, to run in the project's main folder on the default branch:

      git log --oneline DEFAULT_BRANCH..COMMIT
      git diff DEFAULT_BRANCH...COMMIT
      git merge --ff-only COMMIT

  `COMMIT` is the full commit that the final check passed at, or that it failed at when it failed twice, so that what they merge is what they read. The last command keeps one commit per ticket, and refuses if the default branch has moved: then they tell you.
- **A single issue.** Set its state to `needs-a-human` and give the user these commands, to run in the same place:

      git diff BASE COMMIT
      sh .workflow/NUMBER-NAME/merge.sh

  `COMMIT` is the full commit you hand over, and `BASE` the default branch's commit that it was built and checked on, which is the default branch's last commit at that moment. The second runs a script that you write there, with the words in capitals filled in. `MESSAGE_FILE` is `.workflow/NUMBER-NAME/message.txt`, written out like that because the script runs in the main folder. It holds the title, and a title never goes into the script itself: a shell would run what stands between backticks in it.

      set -e
      test "$(git symbolic-ref --short HEAD)" = 'DEFAULT_BRANCH' || { echo "Not merged: this folder is not on DEFAULT_BRANCH."; exit 1; }
      changes=$(git status --porcelain --untracked-files=no)
      test -z "$changes" || { echo "Not merged: there are changes here that aren't committed."; exit 1; }
      test "$(git rev-parse HEAD)" = BASE || { echo "Not merged: DEFAULT_BRANCH has moved. Tell the build, and it brings the branch up to date."; exit 1; }
      git merge --squash COMMIT
      git commit -F 'MESSAGE_FILE'

- **Take it back,** when the user asks for changes or their merge was refused: set the state to `ready-for-agent` before anything else happens to the branch, and remove `merge.sh` and `message.txt`.
- **When they say they have merged,** see for yourself. A spec's branch is now part of the default branch. For a single issue, the default branch has a commit after `BASE` with the same files as `COMMIT`.
- **Pull requests:** there are none here.
