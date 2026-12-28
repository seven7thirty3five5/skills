# Starting from an issue

This file is for work that starts from an issue on the git host or in another tracker. `/swe-setup` wrote it, and "here" is the folder that it is in.

The user names the issue as `#123`, by its ID in another tracker, or by its link. Never start from an issue that the user did not name. `settings.md` says where issues come from, and which tool reads one.

- `references/NAMED-WORK.md` of the `swe` skill says how to read the issue. It also says how to see whether a work item here covers it already. Only a new issue gets a folder, and only when a work item is written for it.
- The work item's `From:` line names the issue and who wrote it: `#123, by LOGIN`. If one work item covers several issues, the line names each.
- Write the issue's text and its comments into `from-issue-123.md` in the new folder, because agents in worktrees cannot reach the issue.
  - In the file name, use the ID that the issue's tracker gives it.
  - Give the text and each comment its author and date.
  - Write `<REDACTED>` in place of every secret or private detail.
- Write the problem in the spec or the issue in your own words, from what you checked.
