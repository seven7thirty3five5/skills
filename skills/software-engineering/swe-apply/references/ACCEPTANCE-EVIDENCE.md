# Acceptance evidence

Give the full commit ID of the branch for review. With a pull request, put the results there as `rules/hand-over.md` says. Summarize the relevant risks without copying private notes. In chat, mention only the link, important gaps and decisions, including how to merge.

Without a pull request, give the evidence directly to the user. Give each `Done when` criterion one short line with a result:

- `pass`: The check on that commit showed that the criterion was met.
- `fail`: The check on that commit showed that the criterion was not met.
- `not verified`: The evidence for this commit does not show whether the criterion was met. Give the reason.

For each check you cite, name the command or steps, what the check showed, and who ran it. Distinguish a builder's check from an independent check. Credit each agent only for the commit that they checked.

List any checks the spec leaves for the user. This summary does not add a check or change when you stop and ask the user.
