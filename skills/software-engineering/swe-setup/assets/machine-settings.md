# Workflow settings of this machine

Written by /swe-setup on YYYY-MM-DD. This file is for every project here whose own `settings.md` in `~/agents/workflow/` names it. No other file of the workflow names an agent, its command or its model. Edit this file by hand. Every command of the workflow reads it when it starts.

- The workflow's skills: OWNER/REPO, the user's own, developed in FOLDER
- Reviews by the builder's own vendor: no

## How a command is typed

    FORM

The skills write a command as `/NAME TEXT`. This is the main agent's own form for it, as the setup tried it here. In another form, a command can arrive as plain text. Then the agent does whatever it understands from that text. If another agent becomes the main agent below, write its form here.

## Agents

| Job | Agent and model | Vendor | Start command | Main agent may answer its questions |
| --- | --- | --- | --- | --- |
| Main agent | AGENT, MODEL | VENDOR | `START` | |
| Builder | AGENT, MODEL | VENDOR | `START` | no |
| Reviewer | AGENT, MODEL | VENDOR | `START` | no |
| Second reviewer | none | | | |
| Final checker | AGENT, MODEL | VENDOR | `START` | no |
| Backup agent | AGENT, MODEL | VENDOR | `START` | no |

- **Vendor:** the company that makes the model. One agent can have several rows, each with the model of another vendor.
- **Start command:** it is complete. Copy it character for character. Add only the agent's first prompt, as the last argument.
  - For an agent that starts without a prompt, leave out a `--` or a flag at the end that only introduces the prompt.
  - Every agent stays open as a live session. So no start command has a flag that prints one answer and exits.
  - It lets the agent read this workflow's skills, the main folder and `~/agents/references/$REPOSITORY`, and read and write in `~/agents/workflow/$REPOSITORY`. For some agents, that needs an option that names more folders. The line that starts an agent sets `$REPOSITORY`.
  - `sh` runs the command in the folder that the agent works in. So `$PWD` in it is that folder. It is the agent's own worktree, or the project's main folder for a helper that only reads.
- **Backup agent:** it takes a job when that job's agent has no usage left or cannot start. If the backup agent itself cannot work, another agent from this table takes the job, but never the one in the main agent's row. The rules in `swe-apply` say who may do which job.
- **Second reviewer:** if there is one, both reviewers do the first review of everything that gets a review. They work at the same time, each alone. The second reviewer's vendor is neither the builder's nor the reviewer's.
- **Helpers:** the agents that a talk in `swe-align` starts, which are a researcher, a debugger, a prototyper, a code reader and a spec reader. A helper is the builder's agent. To give one of these jobs to another agent, add a row for it to the table.
- **The last column** belongs to the agent, not to the job. When another agent takes a job, move the value with the agent.

## What to know about each agent

Write an entry for each agent:

- what each flag in its start command is for
- what it asks when it starts, and whether it asks once for a repository or in every worktree
- only if it is so: it takes no prompt in its start command
- only if it is so: it cannot write in `~/agents/workflow/`. Then it shows its text in its pane, and the main agent saves it
- only if it is so: the terminal multiplexer shows no state for it. Then say how its screen shows that a turn ended.

The entries:

- AGENT: WHAT TO KNOW

## Where sessions are found

<The user's tool that stores the sessions of every agent, with two commands: one that lists the sessions of a folder, and one that shows a session. If there is no such tool, write one line for each agent. It gives the command or the files that list its sessions. It also says where to find the folder, the start, the end and the tokens of each session. Write `unknown` for what nobody can find.>
