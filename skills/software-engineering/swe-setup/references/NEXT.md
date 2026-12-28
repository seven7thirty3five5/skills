# What comes next

This file says which command follows which, and how to start it. `/swe-setup` wrote it, and "here" is the folder that it is in. It is for the main agent, in two cases:

- A command finished its part, or has to continue in a new session. Do section 1 for its spec.
- `/swe` looks for how a spec continues. Section 1 says it.

No command names the command that follows it. Only this file does. Use its words as `tracker.md` explains them.

## 1. How a spec continues

Save first, because the next session reads only the workflow folder. Then use the first row that applies:

| The spec | What comes next |
| --- | --- |
| `draft`, and it has a `## Decisions`, or tickets, or its Approval says that it changes or was brought back | `/swe-align NUMBER` |
| Any other `draft` | The user types `/swe NUMBER`. Only `/swe` chooses the steps of new work |
| `ready-for-agent` | `/swe-apply NUMBER`. It starts the build, or continues one that stopped |
| `needs-a-human`, and its branch is not merged | The user acts. The progress file says what they have to do |
| Merged, and its state is not `closed`, or a worktree, a branch or another agent's pane of the build is left | `/swe-apply NUMBER`. It cleans up |
| Merged and `closed`, with tickets, and its retro is missing or not finished | `/swe-retro NUMBER` |
| Anything else that is merged, or `dropped` | Nothing. The work is finished: section 3 |

Before you start a command, make sure that no session except yours works on the spec. Its pane would be named `REPOSITORY-NUMBER`.

**You may start it without a question** in these cases only, because the user said yes already and may be away:

- They said "launch", and the build follows.
- They merged a spec with tickets, and its retro follows.
- Your build continues in a new session.

In every other case, the `handoff` skill asks the user once. Do section 2 in both cases.

**The user wants something else,** such as new work, or an end to a build with everything that it made. Then they type `/swe` with their words. Tell them the whole line to type, in the form at `skill_command`. Choose no command for it yourself, and never start a session with `/swe`.

## 2. Open the next session

1. If the work has a number, write into its spec folder what this session knows and the folder does not hold. Then save.
2. Use the `handoff` skill to give the command to a new session.
   - The command and its number are the prompt. Use the form at `skill_command` in the main agent's entry in the project settings.
   - Start it with the start command of the main agent there, not of the builder, character for character. Read both again when you do this.
   - It runs in the main folder of the project that the work belongs to. It opens on the left of your own pane, with the name `REPOSITORY-NUMBER`. Your own pane can have the same name until it closes.
   - If section 1 lets you start without a question, tell the skill that the user said yes already. If not, the skill asks. So ask no question of your own before it.
3. Check on the new session's screen that the command's skill runs, before your pane closes. An agent that works without the skill read the command as plain text, and may already be changing code. Then:
   - Stop the agent.
   - Undo what it changed in the main folder. Do not undo anything that was there uncommitted before.
   - Start again with the right form.
4. If the user says no, or if you are in no pane or have no such skill, give them the command in the same form. They type it into a new session of the main agent, in the main folder. Say that `/swe` finds the work again at any time.

## 3. When the work is finished

No command follows from finished work by itself. Look at what is open, as `tracker.md` says. Offer the first of these that exists, as section 2 says. Let the skill ask, even if the user approved the work already:

1. After a retro: the first spec that it made. Then the next work has the change already.
2. Work that stopped before its end, and that no session works on. Take what is merged first, then a build, also a paused one, then a retro. A retro that never ran after a spec with tickets counts too.
3. The first spec that is `ready-for-agent` and that no build took.
4. A `draft` that the user brought while this work was going on. It has a higher number than this work. After work without a number, it has today's date on its `From:` line. If section 1 names `/swe` for it, do not start it. Tell the user the line to type.
5. `/swe-retro` alone, for a general retro. Offer it when this work brought the number of changes merged since the last retro to or past 10, 20, 30 and so on. Do not offer it between those numbers, so that the user does not have to say no after every change.
6. A spec that is ready in the project where the workflow's skills are developed, if the project settings name that project.

Name each of the others in one line. If none of these exists, say so, and give one line for each spec that is still open. Then say that the user types `/swe` with what they want next.
