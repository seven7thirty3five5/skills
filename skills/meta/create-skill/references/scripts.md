# Scripts

How a script that a skill bundles is written and checked, so that all of the owner's scripts are alike. The house rules in SKILL.md say when a skill bundles one.

**The standard first.** Fetch its page on scripts, https://agentskills.io/skill-creation/using-scripts.md, and write the script the way it says: how SKILL.md refers to it, how it carries its dependencies, how its interface is designed for an agent. What follows is the owner's own and repeats none of that page.

## Every script

- **Language.** Settled with the owner in the design. Recommend Bash where the script mostly runs other commands, Python where it handles data or has logic worth testing, and JavaScript where the skill's subject is JavaScript.
- **Name.** What the script does, a verb, in lowercase: `scripts/check-links.sh`.
- **Opening comment.** What the script does, and what it was written for: the oldest version of the language and the systems it must run on.
- **Dependencies.** Use what ships with the language where that is enough. Whatever else a script needs, such as an interpreter or another command, is a prerequisite of the skill and is checked with the others.
- **Paths.** A script finds the skill's other files from its own location, not from the current directory, so that it works wherever it is run from.
- **Failures.** The script handles each failure it can foresee itself, and does not leave the agent to work it out from a raw error. It never hides one: a command's error output is discarded only where the script handles the failure it reports.
- **Nothing found is not a failure, and nothing checked is not a pass.** A search that ran and found nothing exits 0. A check that had nothing to check fails, because passing would hide a wrong path or pattern.
- **Constants.** Each one has its reason beside it.
- **Secrets.** A script holds none and prints none: its output goes wherever the skill's text goes.
- **In SKILL.md.** Call the script through its interpreter, as in `bash scripts/check-links.sh <folder>`, because some installers drop the executable bit. Give it a shebang line and the executable bit all the same. SKILL.md gives the usual call, when to make it, what comes back and what to do if it fails. For the rest it points to the script's own help: a copy of the options would drift.

## Check

Before the skill is shown:

1. **Format and lint** the script with the tools for its language, below. Point them at the script, not at the skill folder, where some of them also check the code blocks in Markdown files. Give them no style options and no configuration file of your own, so that every script comes out the same. Where a tool reports something that is not a fault, silence that one line with the tool's own comment, and give the reason in the same comment.
2. **Run it**, from a directory other than the skill's: with `--help`, with input that should work and with input that should not. A script that changes anything is run with its dry run, or where nothing can be harmed.
3. **Say what was not done.** If a tool is not installed, or the script could not be run, tell the owner, and ask before installing anything. Never report a check that was not run.

## Bash

- First line `#!/usr/bin/env bash`: both tools read the dialect from it.
- Check with `shfmt -d` and `shellcheck`. `shfmt` alone only prints the formatted script; `-d` fails when the formatting differs, and `-w` rewrites the file.
- Neither tool knows which Bash a script must run on, and macOS still ships Bash 3.2 with BSD tools. A script written for it is run there before it is called tested.

## Python

- A script that uses only the standard library runs as `python3 scripts/<name>.py`. One with dependencies declares them inline, as the standard's page shows, and runs as `uv run scripts/<name>.py`, which makes `uv` a prerequisite.
- Parse arguments with `argparse`, which writes the help. It exits 2 on a usage error, as `uv` does when it fails itself, so give 2 no meaning of your own.
- Check with `ruff format --check` and `ruff check`.

## JavaScript

- A `.mjs` file that starts `#!/usr/bin/env node`, runs as `node scripts/<name>.mjs` and imports only Node's built-in modules. Node cannot declare a package inside the file: for a script that needs one, the standard's page shows the runtimes that can, and the choice is the owner's.
- Parse arguments with `parseArgs` from `node:util`. It writes no help, so the script writes its own.
- Check with `biome check --error-on-warnings`, which covers formatting and linting. Without the option, a script that Biome only warns about passes.
