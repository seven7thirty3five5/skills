# Writing scripts

How a script that a skill bundles is written and checked, so that all of the owner's scripts are alike. The house rules in SKILL.md say when a skill bundles one.

**The standard first.** Fetch its page on scripts, https://agentskills.io/skill-creation/using-scripts.md, and write the script the way it says: how SKILL.md refers to it, how it carries its dependencies, how its interface is designed for an agent. What follows is the owner's own and repeats none of that page.

**Then common practice.** Where neither that page nor this file settles a point of style, do what most respected developers do in that language. The style and the tools below were chosen the same way.

## Every script

- **Language.** Settled with the owner in the design. Recommend Bash where the script mostly runs other commands, Python where it handles data or has logic worth testing, and JavaScript where the skill's subject is JavaScript.
- **Name.** What the script does, a verb, in lowercase, with hyphens between the words, or underscores in Python: `scripts/check-links.sh`, `scripts/check_links.py`.
- **Opening comment.** What the script does, and what it must run on, as settled in the design: the systems, and the oldest version of the language.
- **Dependencies.** Use what ships with the language where that is enough. Whatever else a script needs, such as an interpreter or another command, is a prerequisite of the skill and is checked with the others.
- **Paths.** A script finds the skill's other files from its own location, not from the current directory, so that it works wherever it is run from.
- **Failures.** The script handles each failure it can foresee itself, and does not leave the agent to work it out from a raw error. It never hides one: a command's error output is discarded only where the script handles the failure it reports.
- **Nothing found is not a failure, and nothing checked is not a pass.** A search that ran and found nothing exits 0. A check that was given nothing to check, such as a folder with no file of the kind it checks, fails, because passing would hide a wrong path or pattern.
- **Constants.** Each one has its reason beside it.
- **Secrets.** A script holds none and prints none: its output goes wherever the skill's text goes.
- **In SKILL.md.** Call the script through its interpreter, as in `bash scripts/check-links.sh <folder>`, because some installers drop the executable bit. Give it a shebang line and the executable bit all the same. SKILL.md gives the usual call, when to make it, what comes back and what to do if it fails. For the rest it points to the script's own help: a copy of the options would drift.

## Check

Before the skill is shown. Work from a directory other than the skill's, and give each command the script's full path, never the skill folder. An agent at work in a project runs the script that way, the tools' caches stay out of the skill, and no tool goes on to check the code blocks in the skill's Markdown files.

1. **Format and lint** the script with the tools for its language, below, with the options given there and no configuration file of your own, so that the owner's scripts come out alike. All four tools are installed where the owner's agents run. Where the project that holds the skill configures a tool itself, that configuration wins. Where a tool reports something that is not a fault, silence that one finding as narrowly as the tool allows, with the tool's own comment, and give the reason in the same comment.
2. **Run it**: with `--help`, with input that should work and with input that should not. A script that changes anything is run with its dry run, or where nothing can be harmed.
3. **Say what was not done.** If a check could not be run, tell the owner which one and why. Never report a check that was not run.

## Bash

- First line `#!/usr/bin/env bash`: both tools read the dialect from it. After the opening comment, `set -euo pipefail`.
- Under `set -e`, a command that reports "nothing found" through its exit status, such as `grep`, ends the script. Handle it wherever an empty result is expected.
- Check with `shfmt -i 2 -ci -bn -d` and `shellcheck`. The options give Google's shell style, the one most scripts follow. `-d` fails when the formatting differs; `-w` in its place rewrites the file.
- A `# shellcheck disable=` comment silences the whole command that follows it, a loop included, and takes its reason after a second `#`.
- Neither tool knows which Bash a script must run on, and macOS still ships Bash 3.2 with BSD tools. A script written for it is run there before it is called tested.

## Python

- A script that uses only the standard library starts `#!/usr/bin/env python3` and runs as `python3 scripts/<name>.py`. One with dependencies declares them inline, as the standard's page shows, starts `#!/usr/bin/env -S uv run --script` and runs as `uv run scripts/<name>.py`. That makes `uv` a prerequisite, and the network too on a first run.
- Parse arguments with `argparse`, which writes the help. It exits 2 on a usage error, so give 2 no other meaning.
- Check with `ruff format --check` and `ruff check`.

## JavaScript

- A `.mjs` file that starts `#!/usr/bin/env node`, runs as `node scripts/<name>.mjs` and imports only Node's built-in modules. Node cannot declare a package inside the file: for a script that needs one, the standard's page shows the runtimes that can, and the choice is the owner's.
- Parse arguments with `parseArgs` from `node:util`. It writes no help, so the script writes its own.
- Check with `biome check --indent-style=space --error-on-warnings`, which formats and lints in one pass. The first option gives the two-space indentation most JavaScript uses, where Biome's default is tabs. Without the second, a script that Biome only warns about passes.
