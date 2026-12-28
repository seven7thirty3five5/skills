# Write the decisions up

For step 4 of `SKILL.md`. The draft's confirmed decision list becomes a spec, with or without tickets. The build reads what you write, and nothing from this conversation. So everything that the build needs has to be in the text.

- What you write holds decisions, not code.
- Keep the headings of the templates as they are, because the build finds things by them. The template of a spec says which headings are only for one with tickets, and which only for one without. Remove those that do not apply.
- If the draft has tickets already, first change or remove what the list no longer agrees with. Then continue with what is missing.
- Write over the draft, and over any tickets that it has. Do not write beside it. The draft keeps its number. The user's own words stay in its problem.
- Make each ticket's file as `tracker.md` says, and fill in what the templates ask for.
- Keep the decision list, `## Decisions`, at the end until the check below is finished.
- The work can come from an issue on the git host or in another tracker. Then `rules/from-an-issue.md` in the workflow folder says how to name and keep that issue.
- The helpers' reports and reproductions are in the draft's `research/`. Name each one where the text depends on it.
- If the draft has no `PROGRESS.md` yet, copy that from its template. Give its Sessions table the rows that `tracker.md` says.

## With or without tickets

First estimate the whole change in changed lines, without the tests. The spec needs no tickets if all of these are true:

- the decisions come to one change
- one builder can make it
- one reviewer can read it whole, which is up to about 500 of those lines
- no other spec waits for it.

Such a spec holds these things, and no more:

- the problem, with what was decided about it and why
- what done means, with the command that shows it
- the scope, and what a reviewer should look at first
- what the build needs from the user.

The parts below about real checks, terms and another project also apply to it. Anything bigger gets tickets.

## A spec with tickets

It holds:

- the problem
- the outcome
- the acceptance criteria, under "Done when", with how each is checked
- the design decisions, with their reasons
- what is out of scope
- the risks
- what the build needs from the user.

For a bug, a stack trace goes in as evidence. A call tree goes in only where the flow of control changes.

**Give each criterion a Verify.** Where one command can do it, the Verify shows the behaviour from outside: run the built thing, and say what it prints.

- An agent looks at a page, also a printed one, in a browser that it starts itself.
- Something that only the user can try, such as their own printer, is not a criterion. The final check fails on a criterion that no agent can run. Name it under the Risks, or under the Review focus if there are no tickets, as something for the user to try before the merge.
- Do not write a Verify that only names the tests. With it, the final check only repeats what the builders wrote.
- The project's `settings.toml` can name a full check beside the check command. Then no ticket and no spec asks for the full check, because the build runs it once, on the finished work.

## Tickets

Tickets belong to the spec. Each ticket names the tickets that must be merged before it. Each ticket is one vertical slice: it leaves the product working, and has its own checks. It is no bigger than a spec without tickets.

- **Make as few as that allows.** Each ticket costs a review, a merge and a check. In trials that took four or five minutes, however small the ticket was. One agent built a thousand lines with their tests in less than six minutes. Split further only where agents can build the parts side by side.
- **Two tickets that touch the same code, tests or documentation have an order,** so that nobody builds them side by side. So if both together stay inside that size, make them one ticket.
- **A ticket asserts nothing about what a later ticket builds.** Otherwise the later ticket has to undo its tests.
- **A spec that comes to one ticket gets none.**
- **If one ticket depends on another's interface,** write the same contract into both.

## Real checks first

If `provisional` is `true` in the project's `settings.toml`, the first ticket, or the spec if it has none, also adds the real checks. It extends that command to run them.

## Terms and decisions

The spec stays private. So what everybody who works on the code has to know goes into two files that are committed.

- The spec holds their text word for word, and names the ticket that commits it. The scope of that ticket names the file. The user then sees the text now, and again in the pull request.
- A spec without tickets has the text in its "Done when".
- Most work needs neither file. Then say "none".

**`GLOSSARY.md`** holds the words that this project uses for its own things. Each entry has a term, what it means here in a line or two, and which other words not to use for it. It says nothing about how something is built. Leave out a word that means here what it means everywhere. The first term makes the file.

**`docs/adr/`** holds one short file for each decision that is all three of these:

- hard to undo
- surprising to someone who was not there
- made against a real alternative.

The form of a file, or of data that users will keep, is such a decision if another form was rejected. The file has less than a page. It says:

- what was decided, and why
- what was rejected
- what follows from the decision.

Its name is `YYYY-MM-DD-SLUG.md`, unless the project already names these files another way. A decision that no longer applies gets a new file, and the old file gets a line that names the new one.

## What came from another project

The problem names it: the project, its address, the commit and the licence. The builder does not see the other project. So write the rules of how it behaves into the criteria and the tickets, as this project's own, with their test cases. If the builder writes a part new, say so.

If the builder copies the code of a part:

1. Put those files into `code/` beside the code reader's report, as they are at that commit, with the licence, and the `NOTICE` if there is one.
2. In the ticket, name those files.
3. In the ticket, say for each thing that they depend on whether it is copied too, what replaces it, or that it is left out.
4. Put these three things into the ticket's "Done when" and into the spec's criteria:
   - The notices at the top of those files are still there.
   - A line beside them says where the code came from, and that it was changed.
   - The licence's whole text with its copyright line, and the `NOTICE`, are where this project keeps such texts. If it has no such place, they are in `THIRD_PARTY_NOTICES.md`, under a heading that names the code they belong to. They are part of what the project's users get.

## Tickets that need the user's OK

Propose which tickets must wait for the user's OK before they are merged:

- anything that cannot be undone, such as a migration, deleted data or a published interface
- anything that changes what the checks require: the check command, a lint or type rule, which tests run, a CI workflow.

It does not count if a ticket adds a dependency, a script or an entry point to a file that also holds check settings. Each ticket that needs an OK stops the build until the user answers. So propose only the ones that need it.

## Check

Check that all of this is true:

- The spec is complete, as `tracker.md` says.
- No text of a template is left, except in the Approval. The Approval may say that it was taken back, or that the draft was brought back. Then put the template's text back in its place.
- Every line under "Done when" has its Verify, or one Verify below them shows all of them.
- With tickets, each of those lines has its own Verify, and a ticket covers it.
- Every ticket says what blocks it, and has its Verify command.
- If a ticket and the ticket that blocks it are together small enough for one ticket, make them one ticket.
- The spec has no ticket or more than one. If one is left, put what it says into the spec, and remove it.

Fix what fails, and check again. Last, read the draft's decision list point by point. The spec and its tickets must say all of it, and still say which choices were yours and not the user's. When they do, remove the list, and save.

## Titles

The title of a spec with tickets names the outcome in plain words. The title of a ticket, or of a spec without tickets, is the Conventional Commit that its work will be merged as, such as `feat(auth): rotate refresh tokens`. A slug is two to four words of the title.
