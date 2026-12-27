---
name: swe-eval
description: "Produces a log of what worked and what went wrong when the software-engineering workflow was used on real projects, with the changes made to its skills because of it, and leaves the machine as it was found. Use for /swe-eval."
compatibility: "Requires git, a terminal multiplexer whose panes this session can open, read and type into from its shell, and the agents that the user works with, all signed in. Benchmark cases also need network access."
disable-model-invocation: true
---

# Test the workflow by using it

Use the software-engineering workflow on real projects the way its user would, and find where it stops, loses time or gets a wrong result. In a run you play the user: you type the commands, answer the agents, approve and merge. A run produces a log of each case, a list of findings with what was changed in the skills for each, and a machine with no trace of the projects.

The skills under test are the folders beside this one: `swe`, `swe-setup`, `swe-align`, `swe-apply` and `swe-retro`. The `README.md` beside them describes the workflow and says in short what has been tried.

The text that came with the invocation is the assignment. It may name the cases to run, the projects that are yours, where the log goes, who edits the skills, and other sessions that run this at the same time. What it leaves open, the steps decide. If it names the log folder of a run that broke off before its clean-up, go on with that run: `LOG.md` there says how far it is. If it names other sessions, read `references/SEVERAL-AT-ONCE.md` now: it changes how every step is done.

**Prerequisites.** Check these first, and stop and say which is missing:

- The user has said that this session may open panes in their multiplexer, start their agents and create projects. The assignment carries their words, or ask.
- A folder for projects and a folder for the log, both from the assignment or the user. The log folder is outside every project.
- This session's shell can open a pane in the multiplexer, type into it, read it and ask its state. Load the `multiplex` skill now to see that it can, and for every pane of the run. Without that skill, the multiplexer's own guide has the commands.
- The agents the cases need are installed and signed in. Which agent does which job stands in the user's own settings of this machine, `~/.config/swe/settings.md`. If there are none, ask them.

**Done.** All of these hold:

- every planned case has a result in the log, or a line that says why it was not run;
- every finding is in the findings list, marked as step 5 says;
- nothing of the run is left on the machine, checked by the search and against the starting record, and what could not be put back is listed;
- the user has the report, written from `assets/REPORT.md`.

A run that has to stop early still does steps 6 and 7 for what it did.

**Progress.** Keep this list at the top of the log, which step 1 starts, and tick an item only when it holds:

- [ ] Prerequisites met
- [ ] 1. Starting state recorded
- [ ] 2. Cases planned
- [ ] 3. Projects made
- [ ] 4. Cases run and judged
- [ ] 5. Findings fed back
- [ ] 6. Cleaned up and compared
- [ ] 7. Reported

## Rules

These hold in every step.

1. **Be the user and nothing more.** Give the workflow what its user would type: a command, an idea in a sentence, an answer, a yes, a merge. When an agent goes wrong, do what the user would have to do, and write that down as a finding. Help it quietly and the run measures you instead of the skills. If a case needs a build steered to a certain point, say in the log that you steered.
2. **Judge every result yourself.** An agent's report is a claim. Run the checks on what was merged, try the product from outside, and look at what was left behind.
3. **Keep something running.** Run cases in different projects side by side, and prepare the next while one builds. A step that takes far longer than the same work given to one agent directly is a finding to write down, and no reason to sit and watch. When a vendor's usage runs out, go on with the cases that don't need it. If none is left, go to step 6: waiting for a reset is not part of a run.
4. **Take times and numbers from the clock and the log.** Note the clock time when a command starts, when it hands over and when you merged. A number recalled from memory has been wrong before.
5. **Touch only what is yours:** projects you made, panes you opened, and the records of sessions that ran in your projects. The starting record says what was there before you.
6. **Answer an agent only as the user could.** A question about the product: answer as the project's owner would. A question about trusting a folder of a project you made: accept it for that folder, with the choice that applies once or to that folder alone. A permission or safety question that your own rules keep for a person: leave it, and start that agent only where the user has already answered. On a screen about usage, take no upgrade, credits or other model.
7. **Keep it on this machine**, unless the assignment says otherwise: specs and tickets in local files, no repository, account or post on a hosting service. Download only from a project's or a benchmark's official source, and list each download in the log.
8. **Move, never delete.** What the run leaves goes into one dated folder in the system's trash, where the user can get it back.
9. **Keep private details out** of the log, the skills and every commit. An agent's screen can show the user's account name.
10. **The log is the run's state.** Write a line before you start something and when it has ended, and read the log again at the start of each step. A new session goes on from it.

## Step 1: Record the starting state

Before anything of the run exists, write down what is on the machine, in a folder `start` in the log folder. Put the commands into a script there, `look.sh`, because step 6 runs the same ones again. It prints, sorted and each place under a heading:

- the names at the top of the home folder, the projects folder, the cache folders (`~/.cache`, `~/Library/Caches`) and the temporary folders (`$TMPDIR`, `/tmp`, `/var/tmp`);
- every path with its size under `~/agents`, and under each folder where an agent that this run may start keeps its sessions;
- a checksum of each settings file that one of those agents can change.

`references/EACH-AGENT.md` says where the agents keep theirs. A place that isn't there yet is printed as missing, and errors stay in the output: what couldn't be read wasn't recorded. Run it into `start/before.txt`, and see that every place is in it. From then on leave that file alone: one made after a run has begun hides what the run left, and step 6 also goes by its time.

Beside it, write what the script can't read, one file each:

- the multiplexer's panes, tabs and sessions, which shows which are the user's;
- any tool of the user's that records shell commands or agents' sessions, with how many it holds now;
- the branches and worktrees of the repository that holds the skills under test.

Start the log: a file `LOG.md` in the log folder, with the progress list at its top, the time and the assignment.

Done when: `start` holds `look.sh`, `before.txt` and those three files, and the log has its first entry.

## Step 2: Plan the cases

A case is one thing a user does with the workflow, with a way to tell whether it went right. Take the cases from the assignment. For what it leaves open, read `references/CASES.md` and "What has been tried" in the README, and choose what has not been tried or went wrong last time. Spread the cases over kinds of project, over the steps that a piece of work can take, and over the things that happen to a project after its first merge.

Write each case in the log before it runs: the project, the command, what you plant, what a pass is, and how long the same work would take one agent given it directly. Say which cases run side by side, other sessions' cases included. If there are any, ask the user once whether the main agent runs on a cheaper model in those, and on which. Otherwise it runs on the one in the user's own settings. Keep to about three builds at once for one vendor, counted over every session and every job its agents have in those builds: their usage is shared.

Done when: every case is in the log with those five things.

## Step 3: Make the projects

Make each project in the projects folder as its owner would have it before turning to the workflow: a new repository with a first commit, or a clone of an existing one. Give it a short name that nothing else on the machine holds, a made-up word and not a clone's own name: pane names are built from it, and step 6 searches the machine for it. If the case plants something, plant it now, as `references/CASES.md` describes, and write what you planted in the log, never in the project. Before a benchmark case, read `references/BENCHMARKS.md`.

The workflow hands finished work over on a git host. A repository there is made only on the user's word, in the run's assignment or when you ask once: public or private, under which account, and that deleting it afterwards is theirs. Without one, give the project a bare repository in the projects folder as its remote, and say in the report which steps that leaves untested: the account, the rules, the draft, the host's checks and the merge there. You then stand in for the host: tell setup so, let it write plain `git push` in the settings file and skip the account and the rules, and at a hand-over read `pull-request.md` as the pull request and merge the pushed branch there yourself.

Then run `swe-setup` in the project as its user. That is a case too: it is the first thing a user meets. In the text behind the command, name a file of the case's own, in the log folder, for the machine's settings: otherwise it reads or writes the user's own. Make that file a copy of theirs first, unless the case is a machine without settings: finding out about every agent takes a while. Once the setup has gone through it, change the main agent's start command there as `references/EACH-AGENT.md` says, so that it loads the skills under test and names the model of this case. The workflow opens each later main agent from that line. Unchanged, it gives them the user's own model and an installed copy of the skills, or none.

Done when: each project has nothing uncommitted, its check command passes on the default branch, the last line of its settings names the case's own file for the machine's settings, and the main agent's start command there loads the skills under test, on the model of its case.

## Step 4: Run and judge the cases

For each case:

1. Write the clock time in the log. Start the main agent on the workflow's command in a new space or session in the project's main folder, one for each project, with a shell under it. `references/EACH-AGENT.md` says how it loads the skills under test instead of an installed copy.
2. Follow it by reading its pane and the panes it opens. Each hand-over puts a new main agent on the left and closes the one before. Answer what it asks the user, as rule 6 says. Where it waits for your OK or your review, look as a user would, at the hand-over text and the diff, and answer.
3. At hand-over, write the time. Merge the way it told you, exactly. Tell it you merged, and let it clean up. Where one agent worked alone, look at what it shows and answer "merge". If a retro opens, answer its proposals as the user would: what you accept there is a finding for step 5.
4. Judge the result, as rule 2 says: the checks on the default branch; the behaviour the case was about, tried from outside; the worktrees, branches, panes and processes that are left; and whether the spec, tickets and notes are in the state the skills describe.
5. Write the result in the log: the times, the reviews and what they found, everything you did by hand, pass or fail against the plan, and each finding.

Give a case three times what the plan says one agent would need. Past that, read the panes to find what it is waiting on, write the finding, and decide whether to let it finish or close it.

Done when: every case has a result in the log, or a line that says why it was not run.

## Step 5: Feed the findings back

A finding is something a user would not accept: a build that stopped, time lost, a wrong result, a hand-over that says something untrue, something left behind, a step you had to do by hand. Number it and write in the findings list, a file `FINDINGS.md` in the log folder: the case, what happened with its evidence (the text on the screen, the times, the commits), what it cost, and the passage in the skills that you think causes it.

If the assignment names someone else who edits the skills, add the wording you propose and tell them. Otherwise you edit:

1. Change the skill at the place that caused it, in the file that the agent which went wrong actually reads. Replace or narrow a line before you add one. Fix at once what stopped a build or lost work. For a small thing seen once, write it down and wait for a second time.
2. Keep to the rules the skills were written by, their size limit among them, and check that every file a skill names still exists.
3. Commit on the branch the repository is on, one finding or one group of them a commit, with a subject that says what now happens in a build. Push only if the assignment says so.
4. See it working: run the case again, or a smaller one that reaches the same place. Mark the finding `seen fixed`, `fixed, not seen`, `handed over` or `left`, with the reason for the last.
5. Bring "What has been tried" in the README up to date. Keep it as short as it is: the details stay in the log.

Then go back to step 2 for another round, while rounds still find things that change how a build behaves. Stop when a round's cases all pass with nothing new, when the assignment's cases are done, or when usage or the user's time runs out.

Done when: every finding carries one of the four marks.

## Step 6: Clean up

1. Close every space, session and pane that you or your agents opened, and stop any process still running from your projects.
2. Make one dated folder in the system's trash, and move each project there, with its folders in `~/agents/worktrees`, `~/agents/references` and `~/agents/workflow`. A clone in `references` is read-only and can't be moved until you run `chmod -R u+w` on it.
3. For each agent you started, `references/EACH-AGENT.md` says where its records of your sessions are, how to tell them from the user's, and which settings it changed. Move the records, and put each settings file back.
4. Search the machine for every name the run used: each project's folder, and what each project builds, as its own manifest names it, in every form a tool writes, such as `my-proj` and `my_proj`, and in any case. Go through the home folder and the temporary folders, without the log folder, and list:
   - each path whose name holds one of them;
   - each file that holds one inside and has changed since the starting record, databases too: `find FOLDER -type f -cnewer LOG/start/before.txt -exec grep -ilF -e NAME -e NAME {} +`;
   - what is new since then in the temporary folders, and in the cache folders two levels deep, whatever it is called.

   Keep the errors with the lists: a folder that couldn't be read wasn't searched. On a Mac, write `/tmp/` with its final slash, or `find` stops at the link. Go through every line. Move what is the run's. Write down what is somebody else's, and what is the run's but can't be moved, with the reason. Search again until every line is written down.
5. Compare the machine with the starting record: run `start/look.sh` again, into `after.txt` in the log folder, and go through what `diff` shows between the two. Compare the three files you wrote by hand with what they list now.

Done when: every line of the search and the comparison is written down with its reason, no pane or process of the run is left, and the log lists what could not be put back.

## Step 7: Report

Copy `assets/REPORT.md` to `REPORT.md` in the log folder and fill it in. It holds the cases with their results and times, what the reviews found, the findings with what changed in the skills, what was not run, what was downloaded, what is in the trash folder and what was left, and the decisions that are the user's. Keep its headings, their order and its columns, so that one run's report can be laid beside another's. Then give the user the report's text.

Done when: `REPORT.md` has every heading of the template and nothing left to fill in, and the user has its text.

## Gotchas

- A new agent in a new project stops at a question about trusting the folder. Some ask once for a repository, some for every folder. An agent at a question often shows no status, so read its pane shortly after it starts.
- Text typed into a pane that is showing a question answers the question. Read a pane before you type into it.
- A typed line can sit unsent in an agent's input box. After typing, check that its turn started.
- A status of idle straight after a start does not mean finished.
- Caches keep a project under names of their own. A language keeps byte code in a cache folder by path, a package tool keeps a build of a project under a hash, or a packed copy for every time a test installed it, 692 entries after two rounds, under the package's name and not the folder's. A tool's own tests can leave a cache folder in the home folder too.
- Agents of one vendor share a usage window. Seven builds at once emptied a five-hour window in 46 minutes, and four did in 85. Three sessions with a build each, two of them with the same vendor's model reviewing, emptied one in 46 minutes as well.
- Agents leave things running: test runners, servers, panes of their own. Look for them when you judge a case, and again in step 6.
- A tool that records the user's shell or their agents' sessions records every session of the run as well, and may have no command that removes one. Report how many it took.
- A starting record made after an earlier run hides what that run left. Search for the earlier run's names too, in every file changed since that one began.
- Some agents rename the tab or the session they run in. The workflow names panes by a label of its own, which they don't touch.
- In a session that nobody has looked at, a multiplexer may keep a pane too small to split, 80 by 24 or so. Agents then open in tabs of their own, which is right for such a pane and shows nothing of how it looks to the user.
