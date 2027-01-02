# What comes next

This file sets the order of commands. Only `/swe` chooses the steps of a new request. Only the user types `/swe`.

## 1. How a spec continues

Use the first applicable row. A command names a destination, not permission to start it.

| State | Next step |
| --- | --- |
| Merged, but the spec is open or cleanup remains | `/swe-apply NUMBER` for cleanup only |
| `draft` with `## Decisions`, tickets, or an Approval that says it changes or was brought back | `/swe-align NUMBER` |
| Other `draft` | Give the user `/swe NUMBER` |
| `ready-for-agent` | `/swe-apply NUMBER` to start or continue the build |
| `needs-a-human` | The progress file says what the user must do |
| Interrupted retro, including a periodic one | Offer `/swe-retro` with the focus and saved record when requested or selected in section 3 |
| Other closed or dropped work | Nothing remains. Looking up finished work does not repeat an invitation |

**After a confirmed merge and cleanup**, including a small change or a spec with or without tickets, offer **Start retro / Skip** once. This is the handoff question in section 2. It never delays closure.

- **Start retro:** Start `/swe-retro NUMBER` for a spec. For a small change, use `/swe-retro` with the merged pull request or commit range instead. Include the reference to any interrupted periodic retro so the session can continue it.
- **Skip:** End here. A short list of available work is optional. Ask nothing else.
- **Silence:** Leave the offer unanswered. Do not repeat it or block other work.

Only acceptance starts or resumes the retro. The invitation creates no pane, session, file or background job. The retro decides how much to examine. If the user explicitly requests this retro now, that request counts as acceptance.

## 2. Hand off once

A handoff replaces the main session. Starting a worker for approved work is not a handoff.

1. Save any facts the next session needs. Check that no other session owns the work.
2. Get consent **before** you invoke `handoff`, open even an idle pane, or start or resume a session. Name the work, the destination and the effect of closing this session. Ask once unless the user explicitly requested this transition now or accepted this offer. “Launch” covers the displayed spec's build only. A request for an outcome, approval alone, a merge or silence gives no consent. If the scope or destination changes, confirm the difference. Without consent, stop.
3. Use `handoff`. Tell it the user already agreed to this transition. Use the main agent's exact start command and `skill_command` from the project settings. Give the command and its argument together. Use the project's main folder and a pane on your left. For numbered work name it `REPOSITORY-NUMBER`.
4. Verify that the intended skill runs before your pane closes. If it read the prompt as plain text, stop it. Undo only its unintended edits. If the handoff fails or is unavailable, keep your pane open. Give the user the exact command for a fresh main session.

## 3. Recommend work

After the user ends a retro, after a drop, or when `/swe` asks what is next, inspect open work. Honor explicit direction and urgent bugs first. Otherwise recommend the first applicable item:

1. Resolve or pause unfinished work: merge cleanup, stopped builds, interrupted retros or setup, then unfinished small changes. Leave paused work alone unless requested.
2. An approved retro improvement. Check the recorded origin in `From:` or `## Approval`, also after a restart or declined handoff.
3. Other approved work.
4. A draft, with written drafts before requests saved for later. Leave wiped builds for an explicit request.

Name other available work briefly. If nothing remains, say so. For a new request give the user `/swe` with their words. A recommendation never starts work. Use section 2 for any handoff.
