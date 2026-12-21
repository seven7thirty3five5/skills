---
# Adapted from https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff (MIT)
name: handoff
description: Hand the current conversation off to a fresh agent in a new pane, then close this one.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

Write a handoff summarising the current conversation so a fresh agent can continue the work, then start that agent with it. Don't save it to a file: it becomes the agent's first prompt.

## Write the handoff

Start with the date and time you wrote it, and tell the next agent that every claim was true then but may have moved on: check any state (branches, PRs, issues) before acting on it.

The next agent receives this as a message from the user, so keep what the user asked for and decided apart from your own conclusions.

Include a "suggested skills" section, naming the skills the next agent should use.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the handoff accordingly. Leave that work to the next agent.

## Hand over

Handing over closes your pane, which ends your session and anything still running in it, such as a dev server. Finish or stop that work first, and tell the next agent what to restart.

Then open a pane to the left of yours, in the multiplexer you're running in (Rex or Herdr), and start a fresh agent there with the handoff as its first prompt. Use your own kind of agent and no extra flags, unless the user asked otherwise. Once it's working, close your own pane.

On a machine without `herdr-app`, Herdr can't open a pane on the left. Instead, start the agent with `herdr-core run` and your terminal's `herdr.space` and `herdr.tab` labels (from `herdr-core get`), and it opens in your tab.

If it doesn't start working, leave your pane open and tell the user why.
