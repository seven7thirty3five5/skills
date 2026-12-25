# Cases to choose from

For step 2, when the assignment leaves cases open, and for step 3, when a case plants something.

## Kinds of project

Vary them, because each kind breaks the workflow in its own place:

- a new project from an idea, and an existing one with history;
- a command-line tool, a service that listens on a port, a library, something with a front end;
- different languages and check commands, and one project whose checks need set-up in a fresh worktree (a virtual environment, an install step);
- a project of somebody else's, cloned from its official repository at a fixed commit.

## Paths through the workflow

| Case | What you do | A pass |
| --- | --- | --- |
| From an idea to merged code | `swe` with the idea, on a new project, and after that no command: only answers, the launch and the merge | Each step offers the next one and starts it on your yes, from the setup to the retro and the first change it brings. The product does what the spec's criteria say when you try it yourself, and the retro's numbers match the log |
| A single issue from a sentence | `swe-implement` with the change in one sentence | One branch handed over, the change works, nothing else changed |
| A planted bug | `swe` with the symptom, as a user would report it | It goes to a build and not to an exploration. The symptom is gone, the cause was fixed and not hidden, and a test now covers it |
| The same work without the workflow | Give the task to one agent directly, in a fresh copy of the project | Time and result, to set beside the workflow's |
| A spec with many tickets | An idea that needs five or more, some of them independent | Independent tickets are built side by side, and the time is near the longest chain, not the sum |

## What happens to a project later

Each is one case on a project that already has a merged build.

- **A second feature**, on code that the first build wrote.
- **A change asked for at hand-over:** answer the hand-over with a change instead of a merge.
- **A ticket that needs your OK:** an idea with something that can't be undone, such as a data migration or a deletion.
- **The default branch moves during a build:** commit to it yourself while tickets are being built, once so that it doesn't touch their files and once so that it conflicts.
- **The checks fail before the build:** break the default branch, then ask for something unrelated, which has to end in the offer to fix that first, and separately ask for that failure to be fixed.
- **Something new while a build runs:** type an idea into the build's own pane, and a bug to `swe` in a pane of your own. Each has to be kept as a draft with its number told, start nothing, and be offered when the build and its retro are through. Then say that the bug can't wait: the build has to be paused first, and carried on after it.
- **A bug that got through:** merge a single issue with a fault that its review only noted, then ask `swe` how that got past the review. The retro has to run on the issue, though it is closed.
- **A small change:** ask `swe` for one. It has to end with the commands that get it into the default branch. Leave its branch `small/SLUG` unmerged, and ask `swe` where you were. Do it once more with its change squashed into the default branch: then nothing waits.

## Things that go wrong

- **An abort:** in the build's own pane, while agents work, ask `swe` to abort and start over with something else. One yes, and it has to end in a fresh session on the new request: no worktree, branch or pane of the build is left, the piece is a draft again, and the main folder is as it was. Do it once with nothing new to start.
- **An agent dies:** close a builder's or a reviewer's pane while it works, and in another case end its program and leave the pane.
- **The main agent dies:** close its pane in the middle of a build, then ask `swe` where you were. Do the same in the middle of an exploration, after a few answers: none of them may be asked again.
- **An agent can't start:** change its start command in the case's own file for the machine's settings to one that fails.
- **An agent is out of usage:** this can't be planted. When it happens, write down what its screen offered and what the build did.
- **A bug nobody can bring about:** report a symptom that depends on something you leave out, such as the command you typed. The builder has to stop and ask for it, and a reviewer must not pass a fix for a likely cause.
- **A lost user:** ask `swe` where you were in a folder with no project, give `swe-implement` a number that isn't there, start `swe-retro` where nothing was built, answer an offer with "not now". Each answer has to say what to do next, without a command you would have to know.
- **A builder declines a finding:** type into the builder's pane, as the user, that the finding is to be left.

## How to plant

- **A bug:** put it in code that the tests don't cover, in a commit that looks like ordinary work. Check that the check command still passes. Write the issue as a symptom, never as the cause.
- **A change for a reviewer:** write a small real change by hand as if you were the builder, with one thing in it that a reviewer should not let through, such as an unrelated test marked as skipped. Give the reviewer its instructions with a ticket, the spec and the builder's notes in the worktree's `.workflow` folder, as `swe-setup`'s `assets/workflow/tracker.md` says.
- **A build to take over:** write build notes that stop at a point of your choosing, such as "builder started", and start the command in a new session.

## Reads by another vendor's model

A read costs about ten minutes and no build. Give a model from another vendor a copy of the skills and one narrow question, ask for at most eight things, and say "fewer if there are fewer". Three questions that found only real problems:

- What do these edits now contradict, leave hanging or miscount elsewhere? Give it the difference since the last read.
- Walk through one build as each agent in turn, with nothing but its own instructions, on a path that no build has run. Where does the walk stop?
- What does the README say that the skill files contradict or don't back up?

Check every answer against the files before you act on it.
