# Writing scripts

This file says how to write and check a script that a skill bundles, so that all of the owner's scripts are alike. The house rules in SKILL.md say when a skill bundles one.

**First the standard.** Fetch its page on scripts, https://agentskills.io/skill-creation/using-scripts.md, and write the script as that page says. It covers how SKILL.md refers to a script, how a script has its dependencies with it, and how to design its interface for an agent. The rules below are the owner's own, and repeat nothing of that page.

**Then common practice.** If neither that page nor this file decides a point of style, do what most respected developers do in that language. The style and the tools below were chosen in the same way.

## Every script

- **Language.** The owner decides it in the design. Recommend Bash if the script mostly runs other commands. Recommend Python if it works with data, or has logic that is worth a test. Recommend JavaScript if the skill's subject is JavaScript.
- **Name.** It says what the script does, with a verb, in lowercase. Put hyphens between the words, or underscores in Python: `scripts/check-links.sh`, `scripts/check_links.py`.
- **Opening comment.** It says what the script does. It also says what the script must run on, as decided in the design: the systems, and the oldest version of the language.
- **Dependencies.** Use what comes with the language, if that is enough. Everything else that a script needs, such as an interpreter or another command, is a prerequisite of the skill. The skill checks it with the others.
- **Paths.** A script finds the skill's other files from its own location, not from the folder where it is started. So it works from every folder.
- **Failures.** The script handles each failure that it can foresee. It does not leave the agent to find the cause from a raw error. It never hides a failure. It discards the error output of a command only if it handles the failure that this output reports.
- **Nothing found is no failure, and nothing checked is no pass.** A search that ran and found nothing exits with 0. A check that got nothing to check fails, for example when the folder has no file of the kind that it checks. A pass would hide a wrong path or pattern.
- **Constants.** Each one has its reason beside it.
- **Secrets.** A script holds none and prints none. Its output goes to every place that the skill's text goes to.
- **In SKILL.md.** Call the script through its interpreter, as in `bash scripts/check-links.sh <folder>`, because some installers remove the executable bit. Still give it a shebang line and the executable bit. SKILL.md gives the usual call, when to make it, what comes back, and what to do if it fails. For the rest it points to the script's own help, because a copy of the options would become wrong.

## Check

Do this before you show the skill. Work from a folder outside the skill. Give each command the full path of the script, never the skill's folder. There are three reasons:

- An agent that works in a project runs the script in this way.
- The caches of the tools stay out of the skill.
- No tool also checks the code blocks in the skill's Markdown files.

1. **Format and lint the script** with the tools for its language, below.
   - Use the options given there, and no configuration file of your own, so that all of the owner's scripts are alike. All four tools are installed where the owner's agents run.
   - If the project that holds the skill configures a tool itself, that configuration wins.
   - If a tool reports something that is not a fault, silence only that finding, as narrowly as the tool allows. Use the tool's own comment, and give the reason in the same comment.
2. **Run it** with `--help`, with input that should work, and with input that should not. If the script changes anything, use its dry run, or run it where it can do no harm.
3. **Say what was not done.** If you could not run a check, tell the owner which one and why. Never report such a check as done.

## Bash

- The first line is `#!/usr/bin/env bash`, because both tools read the dialect from it. After the opening comment, write `set -euo pipefail`.
- With `set -e`, a command that reports "nothing found" through its exit status ends the script. An example is `grep`. Handle this wherever an empty result is expected.
- Check with `shfmt -i 2 -ci -bn -d` and `shellcheck`. The options give Google's shell style, which most scripts follow. `-d` fails if the format differs. `-w` in its place rewrites the file.
- A `# shellcheck disable=` comment silences the whole command after it, also a loop. Write its reason after a second `#`.
- Neither tool knows which Bash a script must run on, and macOS still comes with Bash 3.2 and BSD tools. If a script is for macOS, run it there before you call it tested.

## Python

- A script that uses only the standard library starts with `#!/usr/bin/env python3` and runs as `python3 scripts/<name>.py`.
- A script with dependencies declares them inside the file, as the standard's page shows. It starts with `#!/usr/bin/env -S uv run --script` and runs as `uv run scripts/<name>.py`. Then `uv` is a prerequisite, and on a first run the network is one too.
- Parse arguments with `argparse`, which writes the help. It exits with 2 on a usage error, so give 2 no other meaning.
- Check with `ruff format --check` and `ruff check`.

## JavaScript

- The script is a `.mjs` file that starts with `#!/usr/bin/env node` and runs as `node scripts/<name>.mjs`. It imports only Node's built-in modules.
- Node cannot declare a package inside the file. If a script needs one, the standard's page shows the runtimes that can do that. The owner chooses.
- Parse arguments with `parseArgs` from `node:util`. It writes no help, so the script writes its own.
- Check with `biome check --indent-style=space --error-on-warnings`, which formats and lints in one pass. The first option gives the indentation of two spaces that most JavaScript uses. Biome's default is tabs. Without the second option, a script that Biome only warns about passes.
