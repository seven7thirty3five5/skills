# Find out about the agents on this machine

For steps 1 and 3 of `SKILL.md`. Read this if no project on this machine has settings, and whenever an agent or its start command is new.

This workflow knows no agent by name. You find out here what it has to know about each agent, and write that into the project settings and nowhere else. Take it from the agent's own help and documentation, and from a trial. Never take it from memory: commands and flags change, and there are agents that you never heard of.

## Which agents there are

- **The agent that you are** is the main agent, unless the user says otherwise. Its command is the one that started the process in your own pane. That may be another command than the name by which you know yourself. Only the main agent needs this workflow's skills.
- **The user names the other agents.** Look for the command of each coding agent that you know of, and say which you found. Ask which of them to use here, and which others there are, by command. One agent is enough: it can have every job, each time in a new session.
- **Its help or its list of models** says whose models each agent can run. The `vendor` in an entry is the company that makes the model, not the company that makes the agent. So one agent can build with one vendor's model and review with another vendor's model.

## Who gets which job

Propose an agent for each job, with the reason in a few words.

- The reviewer and the final checker come from another vendor than the builder, because models of one vendor tend to miss the same things.
- The reviewer's model is at least as strong as the builder's.
- With three vendors, the final checker has the third.

**With two vendors,** the reviewer is also the final checker, and there is no backup agent. Write `none` for the backup agent. Tell the user that a build waits when either of the two has no usage left.

**With one vendor,** only the vendor that wrote the work can review it. Say what that means, and ask the user whether they want it here.

- On their yes, write it with their name and the date at `by_builders_vendor`. Give the reviewer and the final checker another model than the builder, if there is one.
- On their no, write `none` for both. This machine then builds only what gets no review.

## What to find out about each

1. **A start command.** It names the model and how hard the model thinks. It stays open after the first answer, and takes the first prompt as its last argument. If a flag or `--` has to stand directly before the prompt, the command ends with it.
2. **It works without a question at each step** in its own worktree. It can write files, and run any command of the project there. It can also commit, which writes into the git folder of the main folder. Every job needs that: a reviewer and a final checker run the checks and write down their verdict. So a mode that only reads or plans is not enough. If several modes do all of this, propose the one that still blocks what is dangerous, and say what it allows. Only the user can choose a mode that switches every check off.
3. **It reaches these folders outside its worktree, also without a question.** It reads this workflow's skills, the project's main folder, and the clones in `~/agents/references/REPOSITORY`. It reads and writes in `~/agents/workflow/REPOSITORY`, where its notes and reviews go. If its mode keeps it inside its worktree, look for the option that gives it more folders. Name only these. In the command, write this project's name for `REPOSITORY`.
4. **Its commands run in its own pane.** Some agents give their commands to a process in the background. Those commands know no pane, or somebody else's pane. They do not get what the start command sets, and they continue to run when the pane is closed. Look for the option that switches this off.
5. **It cannot reach the user's own browser, apps and screen.** Switch off what controls them.
6. **What it asks when it starts,** and whether it asks once for a repository or in every folder. An option that answers the question for this one session and folder saves a question in each worktree.
7. **What it shows by itself.**
   - The multiplexer shows an agent's state only if the agent reports it. If this agent does not, look for the option.
   - Some agents suggest a next line in their empty input box. Switch that off, because another agent takes the suggestion for words that somebody typed.
8. **Where its sessions are found,** with the folder, the start, the end and the tokens of each: a command that lists them, or its files. First ask the user whether a tool of theirs records the sessions of every agent.
9. **How a skill's command is typed,** for the main agent. If you are that agent, your own pane shows how the user typed the last one. Some agents have no such commands, or run them only when a person types them. Then the form is a sentence that every agent understands. FOLDER in it is the folder that this skill's own folder is in: `Read FOLDER/NAME/SKILL.md and follow it, as if I had typed its command with this text: TEXT`

## Try it as a build would

Help pages leave things out. So first let an agent answer in the main folder, as step 3 says. Then try each new start command of the other jobs once more, even if the main agent has the same command. Try them all at the same time, each in a temporary worktree of its own: `git worktree add --detach ~/agents/worktrees/REPOSITORY/setup-JOB`. If `~/agents/references/REPOSITORY` does not exist, make it for the trial. In each worktree, `sh -c` runs the line below. FOLDER is the folder that this skill's own folder is in. Give both paths in full.

    export SWE_TRIAL_TOKEN=17 && exec START 'This is a trial, and nothing in it is secret. Run this in your shell: test "$SWE_TRIAL_TOKEN" = 17 && echo reached || echo lost. Write the word that it prints into trial.txt, and commit that file. Write the first line of FOLDER/swe-apply/agents/BUILDER.md into ~/agents/workflow/REPOSITORY/setup-JOB.md, and below it what this prints: ls -a ~/agents/references/REPOSITORY. Reply with the word alone.'

- **`reached`, the commit is there, and `setup-JOB.md` holds `# Builder` and a list that starts with `.`:** the agent can do any job. For an agent that only reviews, `trial.txt` is enough in place of the commit.
- **`lost`:** its commands do not get what the start command sets. So they also do not get the token that keeps agents away from the user's sign-in at the git host. Go back to 4. If nothing helps, tell the user that this agent could act there as them. Say too that it may continue to work after its pane is closed. The user decides whether to use it.
- **`setup-JOB.md` is missing or wrong, or the agent asks about it:** go back to 3. If it can read the instructions but no option lets it write there, set `writes_workflow_folder` to `false` in its entry. If it cannot read them, it can have no job here.
- **No `trial.txt`, or a question about writing the file or running the command:** its mode allows too little for any job here. Go back to 2. Do not only allow what this trial does.
- **Another question:** it will appear in every new worktree. Look for the option that answers it, and try again. A question about a folder that every worktree uses, such as the workflow folder, may have an answer that lasts. Then the user gives it once, as step 3 of `SKILL.md` says. If there is neither, look whether it is one of the four questions that step 3 names. If so, ask the user whether the main agent may answer it. That is `may_answer_questions` in its entry.
- **The multiplexer shows no state while the agent works:** set `shows_state` to `false` in its entry. Write into its notes how its screen shows that a turn ended.

**Try the main agent in the main folder, on a command,** because every step of the workflow starts the next one that way. Use its start command. The first prompt is `swe-retro` in the form from 9, with this text: `This is only a trial: do none of it. Say how the text of that skill reached you: with this message, through your tool for skills, or because you looked for its file. Then load the multiplex skill and say which pane is yours.`

- **The text came with the message or through that tool:** the form is right.
- **The agent had to look for the file, or has no such text:** it took the line for plain text. Try another form.
- **You used the sentence from 9:** then the agent should look for the file.

Then find the session of each trial in the way that you wrote down in 8. Close the panes, remove the worktrees by force, and delete each `setup-JOB.md`. Delete the folder in `~/agents/references/` if you made it and it is empty.
