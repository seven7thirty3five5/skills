---
# Model-invocable on purpose: other skills load this one.
# The guide commands are the ones the installed rex and herdr-core skills give (rex 1.0.1, herdr-core 0.1.23). Recheck them when those update.
name: multiplex
description: "Work in the terminal multiplexer you are running in, Rex or Herdr. Use before you open, split, arrange, read, type into or close anything there (a session, workspace or space; a tab or window; a pane, block or terminal), or run a command, server, background task or long-running command in one. Also use it to start, message or coordinate other agents or sub-agents, to work on another machine, to control the Rex or Herdr app, or to build Herdr mods and layouts, and when another skill asks for any of this."
---

Other skills, and the user, ask for things in plain words, such as "open a pane to the left of yours" or "close your own pane". This skill tells you which multiplexer you're in, how to get its guide, and what that guide leaves out.

## Find your multiplexer

Use only the multiplexer you're in, even when the other one is installed.

**Rex**, if `$REX_BLOCK` is set. It names your pane. Run `rex __internal skill` and follow the guide it prints. If it prints no guide, your Rex is older than the guide: use `rex --help` and `rex COMMAND --help`.

**Herdr**, if `$HC_TERMINAL_ID` is set. It names your terminal. Run `herdr-core --skill` and follow it. For the window that shows your terminal, with its spaces, tabs and panes, also run `herdr-app --skill`. The command is `herdr-core`, or `hc` for short, and never `herdr`, which is an older, different multiplexer.

**Neither**, if neither is set. You aren't in a multiplexer, so there is no pane of yours to work from. Tell the user instead of opening one elsewhere.

## What the guides leave out

**Herdr without `herdr-app`.** `herdr-app` splits and arranges panes. On a machine that doesn't have it, start the program with `herdr-core run`, giving it the `herdr.space` and `herdr.tab` labels of your own terminal, which `herdr-core get "$HC_TERMINAL_ID"` shows. It opens in your tab, and you can't choose which side.

**Text that waits unsent, in Herdr.** In Herdr, text reaches a program only with Enter attached: that is `herdr-core send`. `herdr-core keys` is for named keys, and prose typed with it comes out garbled. So text can't wait unsent in a program's input box there. Hold it back and send it at the moment it should run.

**Who Herdr says text is from.** Text an agent sends with `herdr-core send` arrives marked with the sender, as `<hc from="t7">TEXT</hc>`. The agent that gets it reads a message from another agent, and a command in it, such as `/skill:name`, is not run as a command. Text the user has approved word for word, such as a handoff prompt, can go unmarked, as if typed: `env -u HC_TERMINAL_ID herdr-core send TERMINAL TEXT`.
