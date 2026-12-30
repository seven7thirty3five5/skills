# Project instructions for agents

Add these lines to `AGENTS.md`, for any agent that works in the repository, whoever runs it. They say nothing about this workflow, or about the user's accounts and machine, because other people work here in another way. If the file says the same already, do not change it.

    ## Checks
    - `<command>` runs everything CI runs. A change isn't done until it passes.

    ## Git
    - Commit messages are Conventional Commits, such as `feat(export): add a button`.
    - One logical change per commit. The body says why, when that isn't obvious.

    ## Words and decisions
    - `GLOSSARY.md`, where there is one, has the words this project uses for its own things. Use them in code, tests and texts.
    - `docs/adr/`, where there is one, has the decisions behind the design. Don't undo one in passing.

Fit the lines to the project:

- **The full check is a command of its own:** the first line names that command. Add one more line that names the quick check, for use during the work.
- **Commit messages follow another form,** or a contributing guide gives one: write that form under `## Git` in place of the first line. Look at the history first.
- **The project keeps a glossary or its decisions under another name:** name those in place of the two here.
- **A file that only some agents read has rules that apply to every agent:** if the user agreed, move those rules in here. One line in that file points to this one.

The user's personal habits do not go here. They belong in the instructions file that each of the user's agents reads for every project.

Create no glossary and no decisions now. The first change that decides on a term or makes such a decision brings the file.
