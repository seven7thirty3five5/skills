---
name: swe-eval
description: "Produces a log of successes and failures of the software-engineering workflow on real projects, with the resulting skill changes, and leaves the machine unchanged. Use for /swe-eval."
compatibility: "Requires git, a terminal multiplexer, and the user's agents, all signed in. This session can open, read and type into panes from its shell. Benchmark cases also need network access."
disable-model-invocation: true
---

# Test the workflow by using it

Use the software-engineering workflow on real projects as its user does. Find where the workflow stops, loses time or gets a wrong result. In a run you play the user: you type the commands, answer the agents, approve and merge. A run produces:

- a log of each case
- a list of findings, each with the change that you made in the skills for it
- a machine with no trace of the projects.

The skills under test are the folders beside this one: `swe`, `swe-setup`, `swe-align`, `swe-apply` and `swe-retro`. The `README.md` beside them describes the workflow. It also says briefly what was tried.

The words used here:

- **Pane:** one terminal in a terminal multiplexer, the program that shows several terminals side by side.
- **Worktree:** a second folder of the same repository, with its own branch.
- **Starting record:** the files that show what was on the machine before the run.

The text that came with the invocation is the assignment. It may name:

- the cases to run
- the projects that are yours
- where the log goes
- who edits the skills
- other sessions that run this skill at the same time.

The steps decide what the assignment leaves open. The assignment may name the log folder of a run that stopped before its clean-up. In that case, continue that run: `LOG.md` there says how far it is. If the assignment names other sessions, read `references/SEVERAL-AT-ONCE.md` now. It changes how you do every step.

**Prerequisites.** Check these first. If one is missing, stop and say which one.

- The user said that this session may open panes in their multiplexer, start their agents and create projects. The assignment contains their words. If it does not, ask.
- A folder for projects and a folder for the log, both from the assignment or the user. The log folder is outside every project.
- This session's shell can open a pane in the multiplexer, type into it, read it and ask its state. Load the `multiplex` skill now to check this. Use that skill for every pane of the run. Without that skill, the multiplexer's own guide has the commands.
- The agents that the cases need are installed and signed in. The user's machine settings, `~/.config/swe/settings.md`, say which agent does which job. If there are no machine settings, ask the user.

**Done.** All of these are true:

- every planned case has a result in the log, or a line that says why you did not run it
- every finding is in the findings list, marked as step 5 says
- nothing of the run is left on the machine. You checked this with the search and against the starting record. You listed what you could not restore
- the user has the report, written from `assets/REPORT.md`.

If a run has to stop early, still do steps 6 and 7 for the work that it did.

**Progress.** Step 1 starts the log. Keep this list at the top of the log. Tick an item only when it is true.

- [ ] Prerequisites met
- [ ] 1. Starting state written
- [ ] 2. Cases planned
- [ ] 3. Projects made
- [ ] 4. Cases run and judged
- [ ] 5. Findings fed back
- [ ] 6. Cleaned up and compared
- [ ] 7. Reported

## Rules

These rules apply in every step.

1. **Act as the user, and do nothing more.** Give the workflow only what its user types: a command, an idea in a sentence, an answer, a yes, a merge. When an agent goes wrong, do what the user would have to do, and write that down as a finding. If you help the agent without a note, the run measures you and not the skills. A case may need a build that you steer to a certain point. Then say in the log that you steered.
2. **Judge every result yourself.** An agent's report is a claim. Run the checks on what was merged, try the product from outside, and look at what the run left.
3. **Keep something running.** Run cases in different projects side by side. Prepare the next case while one builds. Do not sit and watch. If a step takes far longer than the same work given to one agent directly, write that down as a finding. When a vendor's usage is used up, continue with the cases that don't need that vendor. If no such case is left, go to step 6. A run never waits for a usage reset.
4. **Take times and numbers from the clock and the log.** Write the clock time when a command starts, when the finished work is handed over and when you merge. A number that was recalled from memory was wrong before.
5. **Change only what is yours:**
   - projects that you made
   - panes that you opened
   - the records of sessions that ran in your projects.

   The starting record says what was there before you.
6. **Answer an agent only as the user can.**
   - A question about the product: answer as the project's owner answers.
   - A question about trust in a folder of a project that you made: accept it for that folder. Take the choice that applies once, or to that folder alone.
   - A permission or safety question that your own rules keep for a person: leave it. Start that agent only where the user already answered.
   - A screen about usage: take no upgrade, credits or other model.
7. **Keep everything on this machine**, unless the assignment says otherwise. Write specs and tickets in local files. Make no repository, account or post on a hosting service. Download only from the official source of a project or a benchmark. List each download in the log.
8. **Move, never delete.** Put what the run leaves into one dated folder in the system's trash, where the user can get it back.
9. **Keep private details out** of the log, the skills and every commit. An agent's screen can show the user's account name.
10. **The log is the state of the run.** Write a line before you start something, and when it ends. Read the log again at the start of each step. A new session continues from the log.

## Step 1: Record the starting state

Before anything of the run exists, write down what is on the machine, in a folder `start` in the log folder. Put the commands into a script there, `look.sh`, because step 6 runs the same commands again. The script prints these, sorted, each place below a heading:

- the names at the top of the home folder, the projects folder, the cache folders (`~/.cache`, `~/Library/Caches`) and the temporary folders (`$TMPDIR`, `/tmp`, `/var/tmp`)
- every path with its size below `~/agents`, and below each folder where an agent that this run may start keeps its sessions
- a checksum of each settings file that one of those agents can change.

`references/EACH-AGENT.md` says where to find the folders of each agent. If a place does not exist yet, print it as missing. Keep errors in the output: a place that could not be read is not written down. Run the script into `start/before.txt`, and check that every place is in it. From then on, do not change that file. A file that you make after a run started hides what the run left. Step 6 also uses the time of this file.

Beside it, write what the script can't read, one file for each:

- the multiplexer's panes, tabs and sessions. This shows which ones are the user's
- each tool of the user's that saves shell commands or agent sessions, with the number that it holds now
- the branches and worktrees of the repository that holds the skills under test.

Start the log: a file `LOG.md` in the log folder. Put the progress list at its top, then the time and the assignment.

Done when: `start` holds `look.sh`, `before.txt` and those three files, and the log has its first entry.

## Step 2: Plan the cases

A case is one thing that a user does with the workflow, with a way to tell if it went right. Take the cases from the assignment. If the assignment leaves cases open, read `references/CASES.md` and "What has been tried" in the README. Choose what was not tried, or what went wrong last time. Spread the cases over:

- kinds of project
- the steps that a work item or small change can have
- the things that happen to a project after its first merge.

Write each case in the log before you run it:

- the project
- the command
- what you plant
- what a pass is
- how long one agent that gets the same work directly would take.

Say which cases run side by side, including the cases of other sessions. If some run side by side, ask the user once about those cases. Does the main agent run on a cheaper model there, and on which one? Otherwise it runs on the model in the user's own settings. Keep to about three builds at once for one vendor. Count the builds of every session, and every job that the vendor's agents have in those builds, because they share the vendor's usage.

Done when: every case is in the log with those five things.

## Step 3: Make the projects

Make each project in the projects folder, in the state that its owner has before the owner uses the workflow. That is a new repository with a first commit, or a clone of an existing one. Give it a short name that nothing else on the machine has: a made-up word, and not the clone's own name. Pane names are made from this name, and step 6 searches the machine for it.

If the case plants something, plant it now, as `references/CASES.md` describes. Write what you planted in the log, never in the project. Before a benchmark case, read `references/BENCHMARKS.md`.

The workflow hands finished work over on a git host. Make a repository on a git host only when the user says so, in the assignment or after you ask once. The user decides: public or private, and which account. The user also deletes it later.

Without that permission, give the project a bare repository in the projects folder as its remote. Say in the report which steps are then not tested: the account, the rules, the draft, the host's checks and the merge there. You then replace the host:

- Tell the setup so.
- Let the setup write plain `git push` in the settings file, and skip the account and the rules.
- At a hand-over, read `pull-request.md` as the pull request. Merge the pushed branch into the bare repository yourself.

Then run `swe-setup` in the project as its user. That run is also a case: the setup is the first thing that a user sees. In the text after the command, name a machine settings file for this case only, in the log folder. Otherwise the setup reads or writes the user's own. Before the setup, make that file a copy of the user's file, because it takes a while to learn about every agent. Do not copy it if the case is a machine without settings. After the setup, change the main agent's start command in that file as `references/EACH-AGENT.md` says. The command must load the skills under test and name the model of this case. The workflow starts each later main agent from that line. Without the change, those agents get the user's own model, and an installed copy of the skills or none.

Done when, for each project:

- nothing is uncommitted
- its check command passes on the default branch
- the last line of its settings names the case's own machine settings file
- the main agent's start command in that file loads the skills under test, on the model of its case.

## Step 4: Run and judge the cases

For each case:

1. Write the clock time in the log. Start the main agent on the workflow's command in a new space or session, in the main folder of the project. Use one space or session for each project, with a shell below the agent. `references/EACH-AGENT.md` says how the agent loads the skills under test and not an installed copy.
2. Read its pane and the panes that it opens, to follow the work. Each start of a next session puts a new main agent on the left and closes the earlier one. Answer what it asks the user, as rule 6 says. If it waits for your OK or your review, look at the hand-over text and the diff as a user does, and answer.
3. When the work is handed over, write the time. Merge exactly as the agent told you. Tell the agent that you merged, and let it clean up. If one agent worked alone, look at what it shows and answer "merge". If a retro opens, answer its proposals as the user would. Each proposal that you accept there is a finding for step 5.
4. Judge the result, as rule 2 says. Check these:
   - the checks on the default branch
   - the behaviour that the case was about, tried from outside
   - the worktrees, branches, panes and processes that are left
   - the state of the spec, tickets and notes, against what the skills describe.
5. Write the result in the log:
   - the times
   - the reviews and their findings
   - everything that you did by hand
   - pass or fail against the plan
   - each finding.

Give a case three times the time that the plan gives for one agent. After that time, read the panes to find what the case waits for. Write the finding, and decide if you let the case finish or close it.

Done when: every case has a result in the log, or a line that says why you did not run it.

## Step 5: Feed the findings back

A finding is something that a user would not accept:

- a build that stopped
- lost time
- a wrong result
- a hand-over that says something untrue
- something that was left on the machine
- a step that you had to do by hand.

Number each finding. Write it in the findings list, a file `FINDINGS.md` in the log folder:

- the case
- what happened, with the evidence (the text on the screen, the times, the commits)
- what it cost
- the passage in the skills that you think causes it.

If the assignment names a different editor of the skills, add the wording that you propose, and tell that editor. Otherwise you edit:

1. Change the skill where the cause is, in the file that the agent with the failure actually reads. Replace a line or make it more exact before you add one. Fix at once a fault that stopped a build or lost work. If a small fault happens once, write it down and wait for a second time.
2. Keep to the rules that apply to these skills, including their size limit. Check that every file that a skill names still exists.
3. Commit on the current branch of the repository, one finding or one group of findings in each commit. The subject of the commit says what now happens in a build. Push only if the assignment says so.
4. Check that the change works: run the case again, or a smaller case that reaches the same place. Mark the finding `seen fixed`, `fixed, not seen`, `handed over` or `left`. For `left`, give the reason.
5. Update "What has been tried" in the README. Keep it as short as it is: the details stay in the log.

Then go back to step 2 for another round, while rounds still find things that change how a build behaves. Stop when one of these is true:

- all cases of a round pass with nothing new
- the cases of the assignment are done
- the usage or the user's time is used up.

Done when: every finding has one of the four marks.

## Step 6: Clean up

1. Close every space, session and pane that you or your agents opened. Stop each process of your projects that still runs.
2. Make one dated folder in the system's trash. Move each project there, with its folders in `~/agents/worktrees`, `~/agents/references` and `~/agents/workflow`. A clone in `references` is read-only. Run `chmod -R u+w` on it before you move it.
3. For each agent that you started, `references/EACH-AGENT.md` covers where its records of your sessions are, how to identify them, and which settings it changed. Move those records, and restore each settings file.
4. Search the machine for every name that the run used. These are the folder of each project, and the name of each thing that a project builds, from the project's manifest. Search for every form that a tool writes, such as `my-proj` and `my_proj`, in any case. Search the home folder and the temporary folders, but not the log folder. List:
   - each path whose name holds one of these names
   - each file that holds one of them inside and changed after the starting record, databases included: `find FOLDER -type f -cnewer LOG/start/before.txt -exec grep -ilF -e NAME -e NAME {} +`
   - everything that is new after that time in the temporary folders, and in the cache folders two levels deep, with any name.

   Keep the errors with the lists: a folder that could not be read was not searched. On a Mac, write `/tmp/` with its final slash, or `find` stops at the link. Check every line. Move what belongs to the run. Write down, with the reason, what belongs to someone else, and what belongs to the run but can't be moved. Search again until every line is written down.
5. Compare the machine with the starting record. Run `start/look.sh` again, into `after.txt` in the log folder. Check each difference that `diff` shows between the two files. Compare the three files that you wrote by hand with what they list now.

Done when:

- every line of the search and the comparison is written down with its reason
- no pane or process of the run is left
- the log lists what could not be restored.

## Step 7: Report

Copy `assets/REPORT.md` to `REPORT.md` in the log folder and fill it in. It holds:

- the cases, with their results and times
- what the reviews found
- the findings, with the changes in the skills
- what you did not run
- what you downloaded
- what is in the trash folder, and what was left
- the decisions that are the user's.

Keep its headings, their order and its columns, so that two reports can be compared side by side. Then give the user the text of the report.

Done when: `REPORT.md` has every heading of the template and nothing left to fill in, and the user has its text.

## Gotchas

- A new agent in a new project stops at a question about trust in the folder. Some agents ask once for a repository, some for every folder. An agent at a question often shows no status. Read its pane soon after it starts.
- If a pane shows a question, text that you type into it answers the question. Read a pane before you type into it.
- A typed line can stay unsent in an agent's input box. After you type, check that the agent's turn started.
- A status of idle immediately after a start does not mean finished.
- Caches keep a project under their own names. Examples:
  - A language keeps byte code in a cache folder by path.
  - A package tool keeps a build of a project under a hash.
  - A package tool can keep a packed copy for each time that a test installed the project. After two rounds there were 692 entries, under the name of the package and not of the folder.
  - A tool's own tests can leave a cache folder in the home folder.
- Agents of one vendor share a usage window. Seven builds at once used all of a five-hour window in 46 minutes, and four builds did it in 85. Three sessions with one build each, two of them with a reviewer from the same vendor's model, also used a window in 46 minutes.
- Agents leave things running: test runners, servers, their own panes. Look for them when you judge a case, and again in step 6.
- A tool that saves the user's shell commands or agent sessions also saves every session of the run. It may have no command that removes one. Report how many sessions it saved.
- A starting record that you make after an earlier run hides what that run left. Also search for the names of the earlier run, in every file that changed after that run started.
- Some agents rename their tab or session. The workflow names panes with its own label, which these agents do not change.
- If nobody looked at a session, a multiplexer may keep a pane that is too small to split, about 80 by 24. Agents then open in their own tabs. This is correct for such a pane, and it shows nothing of what the user sees.
