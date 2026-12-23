---
name: swe-eval
description: "Produces a log of what worked and what went wrong when the software-engineering workflow was used on real projects, with the changes made to its skills because of it, and leaves the machine as it was found. Use for /swe-eval."
compatibility: "Requires git, a terminal multiplexer whose tabs this session can open, read and type into from its shell, the workflow's main agent, and a builder and a reviewer from different vendors, all signed in. Benchmark cases also need network access."
disable-model-invocation: true
---

# Test the workflow by using it

Use the software-engineering workflow on real projects the way its user would, and find where it stops, loses time or gets a wrong result. In a run you play the user: you type the commands, answer the agents, approve and merge. A run produces a log of each case, a list of findings with what was changed in the skills for each, and a machine with no trace of the projects.

The skills under test are the folders beside this one: `swe-setup`, `swe-explore`, `swe-spec`, `swe-implement` and `swe-retro`. The `README.md` beside them describes the workflow and lists what earlier runs tried.

The text that came with the invocation is the assignment. It may name the cases to run, the projects that are yours, where the log goes, who edits the skills, and other sessions that run this at the same time. What it leaves open, the steps decide. If it names other sessions, read `references/SEVERAL-AT-ONCE.md` now: it changes how every step is done.

**Prerequisites.** Check these first, and stop and say which is missing:

- The user has said that this session may open tabs in their multiplexer, start their agents and create projects. The assignment carries their words, or ask.
- A folder for projects and a folder for the log, both from the assignment or the user. The log folder is outside every project.
- This session's shell can open a tab in the multiplexer, type into it, read it and ask its state. The multiplexer's own guide has the commands.
- The agents the cases need are installed and signed in: the main agent, and a builder and a reviewer from different vendors.

**Done.** All of these hold:

- every planned case has a result in the log, or a line that says why it was not run;
- every finding is in the findings list, marked as step 5 says;
- nothing of the run is left on the machine, checked against the starting record, and what could not be put back is listed;
- the user has the report.

A run that has to stop early still does steps 6 and 7 for what it did.

**Progress.** Keep this list in your replies, and tick an item only when it holds:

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
5. **Touch only what is yours:** projects you made, tabs you opened, and the records of sessions that ran in your projects. The starting record says what was there before you.
6. **Answer an agent only as the user could.** A question about the product: answer as the project's owner would. A question about trusting a folder of a project you made: accept it for that folder, with the choice that applies once or to that folder alone. A permission or safety question that your own rules keep for a person: leave it, and start that agent only where the user has already answered. On a screen about usage, take no upgrade, credits or other model.
7. **Keep it on this machine**, unless the assignment says otherwise: specs and tickets in local files, no repository, account or post on a hosting service. Download only from a project's or a benchmark's official source, and list each download in the log.
8. **Move, never delete.** What the run leaves goes into one dated folder in the system's trash, where the user can get it back.
9. **Keep private details out** of the log, the skills and every commit. An agent's screen can show the user's account name.

## Step 1: Record the starting state

In the log folder, make a folder `start` and write into it what exists now, one file each, as a sorted list or a checksum:

- the projects folder, the worktrees folder (or that there is none), and the top level of the home folder, of the user's cache folders and of the system's temporary folder;
- the multiplexer's tabs and sessions, which shows which are the user's;
- any tool of the user's that records shell commands or agents' sessions, with how many it holds now;
- for each agent this run may start: the list of its session records, and a checksum of each settings file it can change. `references/EACH-AGENT.md` says where those are;
- the branches and worktrees of the repository that holds the skills under test;
- the time.

Start the log: a file `LOG.md` in the log folder, with the time and the assignment.

Done when: `start` holds a file for each line above, and the log has its first entry.

## Step 2: Plan the cases

A case is one thing a user does with the workflow, with a way to tell whether it went right. Take the cases from the assignment. For what it leaves open, read `references/CASES.md` and the README's account of what earlier runs tried, and choose what has not been tried or went wrong last time. Spread the cases over kinds of project, over the workflow's paths, and over the things that happen to a project after its first merge.

Write each case in the log before it runs: the project, the command, what you plant, what a pass is, and how long the same work would take one agent given it directly. Say which cases run side by side. Keep to about three builds at once for one vendor, counted over every session and every job its agents have in those builds: their usage is shared.

Done when: every case is in the log with those five things.

## Step 3: Make the projects

Make each project in the projects folder as its owner would have it before turning to the workflow: a new repository with a first commit, or a clone of an existing one. Give it a short name, because tab names are built from it. If the case plants something, plant it now, as `references/CASES.md` describes, and write what you planted in the log, never in the project. Before a benchmark case, read `references/BENCHMARKS.md`.

Then run `swe-setup` in the project as its user. That is a case too: it is the first thing a user meets. Once it has written the settings file, add to the main agent's start command there whatever loads the skills under test, as `references/EACH-AGENT.md` says. The workflow opens its later tabs from that line, and without it they get an installed copy of the skills or none.

Done when: each project has nothing uncommitted, its check command passes on the default branch, and the settings file that `swe-setup` wrote starts the main agent with the skills under test.

## Step 4: Run and judge the cases

For each case:

1. Write the clock time in the log. Start the main agent on the workflow's command in a new tab in the project's main folder. `references/EACH-AGENT.md` says how it loads the skills under test instead of an installed copy.
2. Follow it by reading its tab and the tabs it opens. Answer what it asks the user, as rule 6 says. Where it waits for your OK or your review, look as a user would, at the hand-over text and the diff, and answer.
3. At hand-over, write the time. Merge with the commands it gave you, exactly. Tell it you merged, and let it clean up. If a retro opens, answer its proposals as the user would: what you accept there is a finding for step 5.
4. Judge the result, as rule 2 says: the checks on the default branch; the behaviour the case was about, tried from outside; the worktrees, branches, tabs and processes that are left; and whether the spec, tickets and notes are in the state the skills describe.
5. Write the result in the log: the times, the reviews and what they found, everything you did by hand, pass or fail against the plan, and each finding.

Give a case three times what the plan says one agent would need. Past that, read the tabs to find what it is waiting on, write the finding, and decide whether to let it finish or close it.

Done when: every case has a result in the log, or a line that says why it was not run.

## Step 5: Feed the findings back

A finding is something a user would not accept: a build that stopped, time lost, a wrong result, a hand-over that says something untrue, something left behind, a step you had to do by hand. Number it and write in the findings list, a file `FINDINGS.md` in the log folder: the case, what happened with its evidence (the text on the tab, the times, the commits), what it cost, and the passage in the skills that you think causes it.

If the assignment names someone else who edits the skills, add the wording you propose and tell them. Otherwise you edit:

1. Change the skill at the place that caused it, in the file that the agent which went wrong actually reads. Replace or narrow a line before you add one. Fix at once what stopped a build or lost work. For a small thing seen once, write it down and wait for a second time.
2. Keep to the rules the skills were written by, their size limit among them, and check that every file a skill names still exists.
3. Commit on the branch the repository is on, one finding or one group of them a commit, with a subject that says what now happens in a build. Push only if the assignment says so.
4. See it working: run the case again, or a smaller one that reaches the same place. Mark the finding `seen fixed`, `fixed, not seen`, `handed over` or `left`, with the reason for the last.
5. Bring the README's account of what has been tried up to date.

Then go back to step 2 for another round, while rounds still find things that change how a build behaves. Stop when a round's cases all pass with nothing new, when the assignment's cases are done, or when usage or the user's time runs out.

Done when: every finding carries one of the four marks.

## Step 6: Clean up

1. Close every tab you opened and every tab your agents opened, and stop any process still running from your projects.
2. Make one dated folder in the system's trash. Move each project and its worktrees folder there. Then search the cache and temporary folders for anything that carries a project's name or was made since the start, and move that too: tools keep files by the path of what they ran. Search what files say as well as what they are called, in the shell's history files and package managers' logs too.
3. For each agent you started, `references/EACH-AGENT.md` says where its records of your sessions are, how to tell them from the user's, and which settings it changed. Move the records. Put each settings file back and compare its checksum with the starting record. Where it doesn't match, leave the file and write down the difference.
4. Compare every file in `start` with the machine as it is now.

Done when: every comparison matches or its difference is written down with the reason, no tab or process of the run is left, and the log lists what could not be put back.

## Step 7: Report

Tell the user, shortly, with every number taken from the log:

- the cases, each with its result and its times;
- the findings: what changed in the skills, and for each whether the fix was seen working;
- what was not run, and why;
- what was downloaded, and from where;
- what is in the trash folder, and what could not be put back;
- the decisions that are theirs.

Done when: the user has the report, and the log ends with the same.

## Gotchas

- A new agent in a new project stops at a question about trusting the folder. Some ask once for a repository, some for every folder. An agent at a question often shows no status, so read its tab shortly after it starts.
- Text typed into a tab that is showing a question answers the question. Read a tab before you type into it.
- A typed line can sit unsent in an agent's input box. After typing, check that its turn started.
- A status of idle straight after a start does not mean finished.
- Apple's Python keeps the byte code of every file it runs under `~/Library/Caches/com.apple.python`, in folders named by the file's path, so each project and worktree leaves one there. A tool's own tests can leave a cache folder in the home folder too. A package manager keeps a build of each project it installed in editable mode, in folders named by a hash, as uv does under `~/.cache/uv`: search inside a cache for the project's name, not only its top level.
- Agents of one vendor share a usage window. Seven builds at once emptied a five-hour window in 46 minutes, and four did in 85. Three sessions with a build each, two of them with the same vendor's model reviewing, emptied one in 46 minutes as well.
- Agents leave things running: test runners, servers, tabs of their own. Look for them when you judge a case, and again in step 6.
- A tool that records the user's shell or their agents' sessions, as atuin does, records every session of the run as well, and may have no command that removes one. Report how many it took.
- A starting record made after an earlier run hides what that run left. Search for the earlier run's project names too.
- Multiplexers cap the length of a tab's name, one takes lower case only, and some agents rename the session they run in.
