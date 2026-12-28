---
name: handoff
description: "Replaces the current agent with a fresh one in a new pane of the terminal multiplexer. Use whenever the user asks to hand off or to pass the work to a new agent. Use it when they ask to carry on in a fresh session or with a clean context. Use it also whenever a skill or task says to hand its next step, prompt or command to a fresh agent. Do so even if nobody says handoff. This skill is how a handoff is done, whatever its prompt says. Not for starting a helper, worker or sub-agent while the current session continues."
compatibility: "Requires a session running in a pane of a terminal multiplexer, and the multiplex skill."
---

# Hand off

Move the work to a fresh agent in a new pane. Close your own pane when that agent works. This skill says only how to do that. A pane is one terminal in a terminal multiplexer, the program that shows several terminals side by side.

**The prompt** is the decision of whoever started this skill: the user, or another skill. Take it from the text that came with the command, or from the request or skill step that sent you here. If you got a prompt, pass it on as it is. If you got a description of a prompt, write that prompt. If you got nothing, write a prompt from which a fresh agent can continue the work of this conversation.

**Prerequisites.** Check both first. If one is missing, say which, and stop:

- You have the `multiplex` skill.
- Your session runs in a pane of a terminal multiplexer. Load the `multiplex` skill now to check this. Use it in the steps below to open, read, type into and close panes.

**Done.** The new agent works on the prompt, and your pane is closed. Otherwise your pane is still open, and the user knows why.

## Steps

Keep this order. Your pane stays open until the new agent works. So if a handoff fails, you and the user can see that and fix it.

1. **Start the new agent.** Open a pane to the left of yours, and start a fresh agent in it, with no prompt yet.
   - Start it so that it continues to run after your pane closes.
   - Unless you were asked for something else, start the same agent that you are, on the model and reasoning level that you use now. Add no other flags.
   - To find out which program that is, look at the command that started the process in your own pane. The program may have another name than the one that you know yourself by.
   - The same command, or the status line of the pane, shows the model and the level. If neither shows them, ask the user.
2. **Get it ready.** Wait until it is ready for a prompt. It may stop at a question first, such as whether to trust the folder. Answer the question so that the agent starts. If you cannot answer it for the user, such as a sign-in, tell the user what it asks, and wait.
3. **Type the prompt in without sending it,** so that the user can see it in the new pane. Some multiplexers can type text only together with Enter. Then show the user the prompt instead, and do not type it before step 5.
4. **Ask the user to confirm.** Skip this if the skill that sent you here says that the user already said yes to this handoff. Then tell the user in one line what you send, and that your pane closes. Otherwise say that on their yes you send the prompt and close your pane. Say that this ends your session and anything that still runs in it. If the new agent's model or reasoning level is not yours, say that also.
5. **Send, then close.** With the user's yes, send the prompt. Check that the new agent works on it. Only then close your own pane.

## A prompt that runs a skill

The prompt may start a skill by its command, as a person would type it. Each agent writes that command differently:

| New agent | A skill named `review` |
|---|---|
| Pi | `/skill:review` |
| Claude Code | `/review`, or `/plugin:review` when a plugin brings it |
| Codex CLI | `$review` |
| Antigravity CLI | `/review` |
| Any other | As its help or its own list of commands shows it. If it has no such commands, or runs none that reaches it this way: `Read PATH/review/SKILL.md and follow it.` |

- **Write it in the new agent's form,** whatever form you got it in. If the new agent is of another kind than you, that skill has to be installed for it too.
- **Put it first.** The command is the start of the prompt, with nothing before it. The rest of the prompt follows as the skill's request. In any other place, most agents read the command as plain text.
- **Send it exactly as typed.** The command runs only if it reaches the new agent with nothing added. Some multiplexers put a mark on text that comes from an agent. A mark or a pasted block turns the command into plain text.
- **Check that it ran.** After you send it, the new pane shows that the skill starts, and not the command as a line of text. If the command did not run, or the new agent does not know it, the handoff failed.

## When it fails

If a step fails, read the new pane to see what happened. Fix it if you can, and continue from that step.

If you cannot fix it, or the new agent never starts to work on the prompt, stop. Keep your pane open. Tell the user which step failed, what the new pane shows, and what you left open.

## Gotchas

- Some agents take a long prompt as a pasted block, and run no command inside such a block. In Claude Code, that happens at about 1,000 characters when the text is typed, and at more than two lines when it is pasted. Type the command by itself, then the rest after it. If text can only go in whole, first make sure that you have the user's yes. Then close the waiting agent, and start one with the prompt as its start argument.
