---
# Model-invocable on purpose: other skills load this one.
# The guide commands are the ones the installed rex and herdr-core skills give (rex 1.0.1, herdr-core 0.1.23). Recheck them when those update.
name: multiplex
description: "Work in the terminal multiplexer you are running in, Rex or Herdr. Use before you open, split, arrange, read, type into or close anything there: a session, workspace or space, a tab or window, a pane, block or terminal. Use it also before you run a command, server, background task or long-running command in one. Use it to start, message, wait for or coordinate other agents or sub-agents, or to learn when one has stopped. Use it to work on another machine, to control the Rex or Herdr app, or to build Herdr mods and layouts. Use it when another skill asks for any of this."
---

A terminal multiplexer is a program that shows several terminals side by side. Each of these terminals is a pane. The user and other skills ask for things in plain words. Examples are "open a pane to the left of yours", "wait until one of your agents stops" and "close your own pane". This skill tells you three things: which multiplexer you are in, how to get its guide, and what that guide leaves out.

## Find your multiplexer

Use only the multiplexer that you are in, even when the other one is installed.

**Rex**, if `$REX_BLOCK` is set. It names your pane. Run `rex __internal skill`, and follow the guide that it prints. If it prints no guide, your Rex is older than the guide. Then use `rex --help` and `rex COMMAND --help`.

**Herdr**, if `$HC_TERMINAL_ID` is set. It names your terminal. Run `herdr-core --skill`, and follow it. For the window that shows your terminal, with its spaces, tabs and panes, also run `herdr-app --skill`. The command is `herdr-core`, or `hc` for short. It is never `herdr`, which is an older, different multiplexer.

**Check that the pane is yours** before you first use that name. Read the pane, and find this conversation in it. Some agents run their commands in a process outside their pane. That process has neither variable, or it has an old one from another pane.

If the pane shows something else, or neither variable is set:

1. Look through the panes of each of the two multiplexers that is installed here. Find the pane with this conversation.
2. Begin every command of yours with an `export` of the variable, with that pane's name as its value.
3. If you find no such pane, tell the user. Do not open a pane in another place.

## Wait for an agent

An agent stops in these cases: its turn ends, it asks something, it fails, or it or its pane is gone. To learn of that, run your multiplexer's own command, exactly as it is written here.

- Write no script around the command or in its place.
- Do not use `sleep`, and do not ask for the agent's state in a loop.
- Let nothing type into your pane. Such a line gets sent together with what the user has half typed there.

**Herdr:** `herdr-core wait --children any --timeout 540`. It reports every agent that is a child of yours.

- An agent that `herdr-app` opened is not your child. So start an agent that you will wait for with `herdr-core run --bg --no-notify --outlive-parent`. Give it the `herdr.space` and `herdr.tab` labels of your own terminal, which `herdr-core get "$HC_TERMINAL_ID"` shows. Without the second label, the agent gets a new tab. Its pane opens at the right side of the tab. "What the guides leave out" says how to put it below another.
- For an agent that is not your child, use `herdr-core wait TERMINAL --timeout 540`.
- A message to you also ends this wait. Then start the wait again.

**Rex:** `rex do -s "$REX_BLOCK" -e 'rex.wait("terminal.program_status_changed", function(e) return e.block_id ~= os.getenv("REX_BLOCK") and e.record.state ~= "working" end, 540)'`. It ends when any agent in your session except you stops working.

- If the pane of an agent is closed, you see that only when the nine minutes are over.
- Do not use `rex wait` for an agent. It is for a program that exits, and an agent stays open after its turn.

**Where the command runs** depends on your own tools:

- **In the background,** if you have a tool that runs a command there and gives you a new turn when the command ends.
  - Start the wait with that tool, and end your turn. The user can talk to you all the time.
  - Run one such wait for all agents together, never one for each agent.
  - Before you end a turn while an agent works, check that the wait runs.
  - The wait ends when your session ends. So a session that continues the work starts its own wait.
- **In your turn,** if you have no such tool. What the user types to you by hand then stays in a queue until the wait is over.
  - Tell the user this once, before the first wait: the key that interrupts you ends the wait. In most agents that key is Esc. Then Enter sends their message.
  - After you answered, wait again.
  - Give your shell tool a limit that is longer than the wait's limit. If the tool does not allow that, make the wait shorter.

In both cases:

- **Before the first wait,** read the agent's screen until the agent works. An agent that has just started shows as idle for a few seconds. An agent that stopped at a question may show no state at all.
- **Immediately before each wait,** ask for the state of every agent that you wait for: `herdr-core ls` in Herdr, `rex block call -b BLOCK program_status` in Rex. If one of them has stopped by now, read its pane and do not wait. In Rex, the wait reports only what happens after it starts. In Herdr, the wait leaves out an agent that had already stopped when you last read its pane.
- **When the wait ends,** read the pane. The state only says where to look, and an agent between two steps can show as stopped for a moment. After nine minutes without news, the wait ends by itself. Then look at each agent, and wait again.
- **An agent may show no state** while its screen shows that it works. Such an agent never reports a state, so no wait can report that it stopped. While an agent like that works, wait 120 seconds in place of 540, and read its pane each time.
- **On a Mac,** put `caffeinate -i` in front of the command, so that the machine does not go to sleep while you wait.

## What the guides leave out

**The name of a pane.** When a skill gives a pane a name, use the block's label in Rex. In Herdr, use a label called `name`, and set it with `herdr-core label TERMINAL name=NAME`. Do this even if the pane got a name when it was started, because that name cannot be changed. `herdr-core ls --label name=NAME` finds the pane again. `ls` alone does not show labels, and `herdr-core get TERMINAL` does.

**One agent below another, in Herdr.** A second agent from `herdr-core run` opens beside the first one, and both get half the width. No command moves a pane below another, so use a placeholder. `herdr-app ls` shows the ID of each pane.

1. Split the pane that is to be above: `herdr-app do pane.split '{"direction":"down","pane":"ABOVE","argv":["cat"]}'`. The answer names the placeholder's pane.
2. Trade places: `herdr-app do pane.swap '{"pane":"NEW AGENT","target":"PLACEHOLDER"}'`.
3. Close the placeholder: `herdr-app do pane.close '{"pane":"PLACEHOLDER"}'`.

**Herdr without `herdr-app`.** `herdr-app` splits and arranges panes. If a machine does not have it, start the program with `herdr-core run` and the two labels that "Wait for an agent" names. The program opens in your tab, and you cannot choose the side.

**Text that waits unsent, in Herdr.** In Herdr, text reaches a program only with Enter attached, by `herdr-core send`. `herdr-core keys` is for named keys, and ordinary text that you type with it arrives damaged. So text cannot wait unsent in a program's input box there. Keep the text back, and send it at the moment when it should run.

**The sender that Herdr shows.** Text that an agent sends with `herdr-core send` arrives with a mark that names the sender, as `<hc from="t7">TEXT</hc>`. The agent that gets it reads a message from another agent, and does not run a skill's command in it. Text that the user approved word for word, such as a handoff prompt, can go without the mark, as if a person typed it: `env -u HC_TERMINAL_ID herdr-core send TERMINAL TEXT`.
