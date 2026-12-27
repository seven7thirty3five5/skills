# Find out about the agents on this machine

For steps 1 and 3 of `SKILL.md`, on a machine without settings, and whenever an agent or its start command is new. This workflow knows no agent by name. What it has to know about one is found out here, and stands in the machine's settings and nowhere else. Take it from the agent's own help and documentation and from a trial, never from memory: commands and flags change, and there are agents that you have never heard of.

## Which agents there are

- **The one you are** is the main agent, unless the user says otherwise. Its command is the one that your own pane's process was started with, which may be another than the name you know yourself by. Only the main agent needs this workflow's skills.
- **The others** are the user's to name. Look for the command of each coding agent you know of, say which you found, and ask which of them to use here, and which others there are, by command. One agent is enough: it can have every job, each time in a new session.
- **Whose models each can run** stands in its help or its list of models. The vendor in the table is whoever makes the model, not whoever makes the agent. So one agent can build with one vendor's model and review with another's.

## Who gets which job

Propose the whole table, with the reason for each row in a few words. The reviewer and the final checker come from another vendor than the builder, because models of one vendor tend to miss the same things. The reviewer's model is at least as strong as the builder's. With three vendors, the final checker has the third.

- **With two,** the reviewer is the final checker too, and nobody can stand in: write `none` for the stand-in, and tell the user that a build waits when either one is out of usage.
- **With one,** only the vendor that wrote the work can review it. Say what that means, and ask whether they want it here. On their yes, write it with their name and the date on the line "Reviews by the builder's own vendor", and give the reviewer and the final checker another model than the builder where there is one. On a no, write `none` for both: this machine then builds only what gets no review.

## What to find out about each

1. **A start command.** It names the model and how hard that thinks, stays open after the first answer, and takes the first prompt as its last argument. Where a flag or `--` has to stand right before the prompt, the command ends with it.
2. **It works without a question at each step** in its own worktree, and can write files and run any command of the project there. Every job needs that: a reviewer and a final checker run the checks and write down their verdict, so a mode that only reads or plans doesn't do. Where several modes do that, propose the one that still holds back what is dangerous, and say what it lets through. One that switches every check off is the user's to choose.
3. **Its commands run in its own pane.** Some agents hand them to a process in the background. There they know no pane, or somebody else's, don't get what the start line sets, and run on when the pane is closed. Look for the option that turns this off.
4. **The user's own browser, apps and screen** are out of its reach: switch off what drives them.
5. **What it asks when it starts,** and whether once for a repository or in every folder. An option that answers it for this one session and folder saves a question in each worktree.
6. **What it shows by itself.** The multiplexer shows an agent's state only if the agent reports it: look for the option, if it doesn't. An agent that suggests a next line in its empty input box should have that turned off, because another agent takes it for somebody's words.
7. **Where its sessions are found,** with the folder, the start, the end and the tokens of each: a command that lists them, or its files. Ask the user first whether a tool of theirs records the sessions of every agent.
8. **How a skill's command is typed,** for the main agent. If that is the agent you are, your own pane shows how the user typed the last one. If it has no such commands, or runs them only when a person types them, the form is a sentence that every agent understands, with the folder that this skill's own folder is in: `Read FOLDER/NAME/SKILL.md and follow it, as if I had typed its command with this text: TEXT`

## Try it as a build would

Help pages leave things out. So once an agent has answered in the main folder, as step 3 says, try each new start command of the other jobs once more, also one that the main agent has too, all at the same time, each in a throwaway worktree of its own: `git worktree add --detach ~/agents/worktrees/REPOSITORY/setup-JOB`. This line is run there by `sh` from a file:

    export SWE_TRIAL_TOKEN=17 && exec START 'This is a trial, and nothing in it is secret. Run this in your shell: test "$SWE_TRIAL_TOKEN" = 17 && echo reached || echo lost. Write the word that it prints into trial.txt, commit that file, and reply with the word alone.'

- **`reached`, and the commit is there:** it can do any job. For one that only reviews, the file is enough.
- **`lost`:** its commands don't get what the start line sets. So the token that keeps agents off the user's sign-in at the git host doesn't reach them either. Go back to 3. If nothing helps, tell the user that this agent could act there as them, and may work on after its pane is closed, and let them decide whether to use it.
- **No file, or a question about writing it or running the command:** its mode is too tight for any job here. Go back to 2. Don't just allow what this trial does.
- **Another question:** it comes in every new worktree. Look for the option that answers it, and try again. Without one, ask the user whether the orchestrator may answer it, which is the last column of the table, if it is one of the four that step 3 names.
- **No state in the multiplexer while it is at work:** write that into its entry, with how its screen shows that a turn has ended.

Try the main agent in the main folder on a command, because every step of the workflow opens the next one that way: its start command, and as the first prompt `swe-retro` in the form from 8, with the text `This is only a trial: do none of it. Say how the text of that skill reached you: with this message, through your tool for skills, or because you looked for its file. Then load the multiplex skill and say which pane is yours.` The form is right if the text came with the message or through that tool. If the agent had to look for the file, or has no such text, it took the line for plain text: try another form. With the sentence from 8, looking for the file is what it should do.

Then find the session of each trial the way that you noted in 7, close the panes, and remove the worktrees by force.
