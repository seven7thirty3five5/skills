---
name: handoff
description: "Replaces the current agent with a fresh one in a new pane of the terminal multiplexer. Use whenever the user asks to hand off, to pass the work to a new agent, or to carry on in a fresh session or with a clean context, and whenever a skill or task says to hand its next step, prompt or command to a fresh agent, even if nobody says handoff. This is how a handover is carried out, whatever its prompt says. Not for starting a helper, worker or sub-agent while the current session carries on."
compatibility: "Requires a session running in a pane of a terminal multiplexer, and a skill for working in that multiplexer."
---

# Hand off

Move the work to a fresh agent in a new pane, and close your own pane once that agent is working. This skill is only how that is done.

**The prompt** is the invoker's to decide. Take it from the text that came with the invocation, or from the request or skill step that sent you here: pass on a prompt as given, or write the one described. With nothing given, write one from which a fresh agent can carry on this conversation's work.

**Prerequisites.** Check both first, and stop and say which is missing:

- Your session runs in a pane of a terminal multiplexer.
- The skill this session has for working in the terminal multiplexer it is running in, which says how to open, read, type into and close panes there. Load it now.

**Done.** The new agent is working on the prompt and your pane is closed. Otherwise your pane is still open and the user knows why.

## Steps

Keep this order. Your pane stays open until the new agent is working, so a handoff that fails can be seen and put right.

1. **Start the new agent.** Open a pane to the left of yours and start a fresh agent in it, with no prompt yet. Start it so that it keeps running after your pane closes. Unless you were asked for something else, start the same agent you are, on the model and reasoning level you are on now, and add no other flags. The command that the process in your own pane was started with shows which program that is, also where it isn't the name you know yourself by. The same command, or the pane's status line, shows the model and level. If neither does, ask the user.
2. **Get it ready.** Wait until it is ready for a prompt. If it stops at a question first, such as whether to trust the folder, answer it so that it starts. A question you can't answer for the user, such as a sign-in, goes to them: say what it asks and wait.
3. **Type the prompt in without sending it**, so the user can see it waiting in the new pane. If your multiplexer can only type text together with Enter, show the user the prompt instead and hold it back until step 5.
4. **Ask the user to confirm.** Say that on their yes you send the prompt and close your pane, which ends your session and anything still running in it. Say too if the new agent's model or reasoning level is not yours.
5. **Send, then close.** On their yes, send the prompt. Check that the new agent is working on it, and only then close your own pane.

## A prompt that runs a skill

The prompt may start a skill by its command, as a person would type it. Each agent writes that differently:

| New agent | A skill named `review` |
|---|---|
| Pi | `/skill:review` |
| Claude Code | `/review`, or `/plugin:review` when a plugin brings it |
| Codex CLI | `$review` |
| Antigravity CLI | `/review` |
| Any other | as its help or its own list of commands shows it. If it has none, or runs none that reaches it this way: `Read PATH/review/SKILL.md and follow it.` |

- **Write it the new agent's way**, whichever way it was given to you. A new agent of another kind needs that skill installed too.
- **Put it first.** The command opens the prompt, with nothing before it, and the rest of the prompt follows as the skill's request. Anywhere else, most agents read it as plain text.
- **Send it as typed.** It runs only if it reaches the new agent bare. A mark the multiplexer puts on text from an agent, or a pasted block, turns it into plain text.
- **Check that it ran.** After you send, the new pane shows the skill starting, not the command as a line of text. A command that didn't run, or that the new agent doesn't know, is a failed handoff.

## When it fails

If a step fails, read the new pane to see what happened, put it right if you can, and carry on from that step. If you can't, or the new agent never starts working on the prompt, stop. Keep your pane open and tell the user which step failed, what the new pane shows, and what you left open.

## Gotchas

- Some agents take a long prompt as a pasted block and run no command inside one. In Claude Code that is about 1,000 characters when typed, and more than two lines when pasted. Type the command by itself, then the rest after it. Where text can only go in whole, close the waiting agent after the user's yes and start one with the prompt as its start argument.
