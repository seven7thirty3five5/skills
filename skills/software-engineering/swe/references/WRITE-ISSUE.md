# Write the issue

For step 4 of `SKILL.md`, when one change gets a review and needs no talk.

1. Make a single issue, as `tracker.md` says. If a draft holds only the user's words, use the file that is there.
2. Fill in its template. The title is the Conventional Commit that the work will be merged as.
3. Leave the issue in `draft`, and save.

Three headings need more than the template asks for.

**`## Problem`** holds:

- the user's words, in full and unchanged
- what you see in the code about those words
- each choice that you made.

For an issue on the git host, write the problem in your own words, from what you checked.

**`## Done when`** holds:

- the few lines that a reviewer can check
- `Verify:` with one command that shows that the change works
- if the project settings call the check command provisional, the real checks that this change makes possible.

For a bug or a slowdown, write that what the user saw no longer happens. `Verify:` then runs the test that shows this. The builder writes that test, and sees it fail before the fix.

**`## Approval`** stays as the template has it.
