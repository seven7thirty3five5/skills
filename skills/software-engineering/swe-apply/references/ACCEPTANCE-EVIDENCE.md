# Acceptance evidence

In your message to the user, give the full commit ID of the branch they will review and merge. Use the evidence you already have to report each criterion under `Done when` in the spec. Give each criterion one short line with a result:

- `pass`: The check on that commit showed that the criterion was met.
- `fail`: The check on that commit showed that the criterion was not met.
- `not verified`: The evidence for this commit does not show whether the criterion was met. Give the reason.

For each check you cite, name the command or steps, what the check showed, and who ran it. Distinguish a builder's check from an independent check. Credit each agent only for the commit that they checked.

List any checks the spec leaves for the user. This summary does not add a check or change when you stop and ask the user.
