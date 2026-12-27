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

An agent stops when its turn ends, when it asks something, when it fails, and when it or its pane is gone. To hear of it, stay in your turn and run one command that ends when that happens. Don't sleep, don't ask for its state in a loop, and don't have anything type into your pane: such a line gets sent together with what the user has half typed there.

**Herdr:** `herdr-core wait --children any --timeout 600`. Every agent you started is a child of yours, in whatever pane it is. For one that you didn't start, `herdr-core wait TERMINAL --timeout 600`.

**Rex** has no single command for it. `rex wait` waits for a program to exit, and an agent stays open after its turn. Run this, with the IDs of the agents that are at work and no others, because one that has stopped already ends it at once:

```sh
rex do - blocks="BLOCK BLOCK" --for 10m <<'LUA'
local ids = {}
local function look(id, state)
  if ids[id] and state ~= "working" then print(id .. " " .. state); rex.stop(0) end
end
rex.on("terminal.program_status_changed", function(ctx, ev) look(ctx.block_id, ev.record.state) end)
rex.on("terminal.child_exited", function(ctx) look(ctx.block_id, "exited") end)
rex.on("block_closed", function(_, ev) look(ev.block_id, "closed") end)
for id in rex.args.blocks:gmatch("%S+") do
  ids[id] = true
  local now = rex.block.call("com.superlogical.terminal", "program_status", { block_id = id })
  if not now then look(id, "gone") end
  for _, record in ipairs(now and now.records or {}) do look(id, record.state) end
end
LUA
```

In both:

- **Before the first wait,** read the agent's screen until it is at work. One that has just started shows as idle for a few seconds, and one that stands at a question may show no state at all.
- **When the wait ends,** read the pane. The state only says where to look, and an agent between two steps can show as stopped for a moment. After ten minutes without news the wait ends by itself: look at each agent, and wait again. Give your shell tool a limit longer than that.
- **What the user types to you by hand doesn't end the wait.** It stays queued until the wait is over. Tell them once, before the first wait: the key that interrupts you, Esc in most agents, ends it, and their message then goes out with Enter. After you have answered, wait again.
- **On a Mac,** put `caffeinate -i` in front of the command, so that the machine doesn't go to sleep while you wait.

## What the guides leave out

**The name of a pane.** When a skill gives a pane a name, that is the block's label in Rex. In Herdr it is a label called `name`: set it with `herdr-core label TERMINAL name=NAME`, also on a pane that got a name when it was started, because that one can't be changed. `herdr-core ls --label name=NAME` finds it again. `ls` alone doesn't show labels, and `herdr-core get TERMINAL` does.

**Herdr without `herdr-app`.** `herdr-app` splits and arranges panes. On a machine that doesn't have it, start the program with `herdr-core run`, giving it the `herdr.space` and `herdr.tab` labels of your own terminal, which `herdr-core get "$HC_TERMINAL_ID"` shows. It opens in your tab, and you can't choose which side.

**Text that waits unsent, in Herdr.** In Herdr, text reaches a program only with Enter attached: that is `herdr-core send`. `herdr-core keys` is for named keys, and prose typed with it comes out garbled. So text can't wait unsent in a program's input box there. Hold it back and send it at the moment it should run.

**Who Herdr says text is from.** Text an agent sends with `herdr-core send` arrives marked with the sender, as `<hc from="t7">TEXT</hc>`. The agent that gets it reads a message from another agent, and a command in it, such as `/skill:name`, is not run as a command. Text the user has approved word for word, such as a handoff prompt, can go unmarked, as if typed: `env -u HC_TERMINAL_ID herdr-core send TERMINAL TEXT`.
