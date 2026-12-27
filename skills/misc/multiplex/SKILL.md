---
# Model-invocable on purpose: other skills load this one.
# The guide commands are the ones the installed rex and herdr-core skills give (rex 1.0.1, herdr-core 0.1.23). Recheck them when those update.
name: multiplex
description: "Work in the terminal multiplexer you are running in, Rex or Herdr. Use before you open, split, arrange, read, type into or close anything there (a session, workspace or space; a tab or window; a pane, block or terminal), or run a command, server, background task or long-running command in one. Also use it to start, message, wait for or coordinate other agents or sub-agents, or to learn when one has stopped, to work on another machine, to control the Rex or Herdr app, or to build Herdr mods and layouts, and when another skill asks for any of this."
---

Other skills, and the user, ask for things in plain words, such as "open a pane to the left of yours", "wait until one of your agents stops" or "close your own pane". This skill tells you which multiplexer you're in, how to get its guide, and what that guide leaves out.

## Find your multiplexer

Use only the multiplexer you're in, even when the other one is installed.

**Rex**, if `$REX_BLOCK` is set. It names your pane. Run `rex __internal skill` and follow the guide it prints. If it prints no guide, your Rex is older than the guide: use `rex --help` and `rex COMMAND --help`.

**Herdr**, if `$HC_TERMINAL_ID` is set. It names your terminal. Run `herdr-core --skill` and follow it. For the window that shows your terminal, with its spaces, tabs and panes, also run `herdr-app --skill`. The command is `herdr-core`, or `hc` for short, and never `herdr`, which is an older, different multiplexer.

**Neither**, if neither is set. You aren't in a multiplexer, so there is no pane of yours to work from. Tell the user instead of opening one elsewhere.

## Wait for an agent

An agent stops when its turn ends, when it asks something, when it fails, and when it or its pane is gone. To hear of it, run your multiplexer's own command for it, as it stands here. Write no script around it or in its place. Don't sleep, don't ask for its state in a loop, and don't have anything type into your pane: such a line gets sent together with what the user has half typed there.

**Herdr:** `herdr-core wait --children any --timeout 540`. It hears every agent that is a child of yours. One that `herdr-app` opened is not. So start an agent that you will wait for with `herdr-core run --bg --no-notify --outlive-parent`, with the `herdr.space` and `herdr.tab` labels of your own terminal, which `herdr-core get "$HC_TERMINAL_ID"` shows. Without the second label it gets a new tab. `herdr-app` can move its pane afterwards. For an agent that isn't your child, `herdr-core wait TERMINAL --timeout 540`. A message to you ends this wait too: start it again.

**Rex:** `rex do -s "$REX_BLOCK" -e 'rex.wait("terminal.program_status_changed", function(e) return e.block_id ~= os.getenv("REX_BLOCK") and e.record.state ~= "working" end, 540)'`. It ends when any agent in your session but you stops working. It hears only what happens from then on, so ask for each agent's state right before it: `rex block call -b BLOCK program_status`. An agent whose pane is closed shows up when the nine minutes are over. `rex wait` is for a program that exits, and an agent stays open after its turn.

**Where the command runs** depends on your own tools:

- **In the background,** if you have a tool that runs a command there and gives you a new turn when it ends. Start it with that tool and end your turn: the user can talk to you all along. Have one such wait running for all agents together, never one for each, and see that it runs before you end a turn while an agent is at work. It ends when your session does, so a session that carries on starts its own.
- **In your turn,** if you have none. What the user types to you by hand then stays queued until the wait is over. Tell them once, before the first wait: the key that interrupts you, Esc in most agents, ends it, and their message then goes out with Enter. After you have answered, wait again. Give your shell tool a limit longer than the wait's.

In both:

- **Before the first wait,** read the agent's screen until it is at work. One that has just started shows as idle for a few seconds, and one that stands at a question may show no state at all.
- **When the wait ends,** read the pane. The state only says where to look, and an agent between two steps can show as stopped for a moment. After nine minutes without news the wait ends by itself: look at each agent, and wait again.
- **On a Mac,** put `caffeinate -i` in front of the command, so that the machine doesn't go to sleep while you wait.

## What the guides leave out

**The name of a pane.** When a skill gives a pane a name, that is the block's label in Rex. In Herdr it is a label called `name`: set it with `herdr-core label TERMINAL name=NAME`, also on a pane that got a name when it was started, because that one can't be changed. `herdr-core ls --label name=NAME` finds it again. `ls` alone doesn't show labels, and `herdr-core get TERMINAL` does.

**Herdr without `herdr-app`.** `herdr-app` splits and arranges panes. On a machine that doesn't have it, start the program with `herdr-core run` and the two labels named under "Wait for an agent". It opens in your tab, and you can't choose which side.

**Text that waits unsent, in Herdr.** In Herdr, text reaches a program only with Enter attached: that is `herdr-core send`. `herdr-core keys` is for named keys, and prose typed with it comes out garbled. So text can't wait unsent in a program's input box there. Hold it back and send it at the moment it should run.

**Who Herdr says text is from.** Text an agent sends with `herdr-core send` arrives marked with the sender, as `<hc from="t7">TEXT</hc>`. The agent that gets it reads a message from another agent, and a command in it, such as `/skill:name`, is not run as a command. Text the user has approved word for word, such as a handoff prompt, can go unmarked, as if typed: `env -u HC_TERMINAL_ID herdr-core send TERMINAL TEXT`.
