# Contributing

Use fictional profiles, reserved example domains and local test directories. Do not submit real exports, contact data, screenshots of private workspaces, tokens or identifiable logs. Explain the change, migration impact and tests in the pull request.

Before submitting, reproduce your change with the [example files](examples/README.md), run the checks for the affected modes and inspect `git diff --cached`. Follow [the release process](VERSIONING.md). Keep new flags and privacy behavior consistent across the English and Russian guides.

## Checks

Run `python3 -B -m unittest discover -s tests -v` for offline tests and `shellcheck linkedin2md install.sh update.sh build.sh` for the Bash entry points. For the optional renderer, run `bash install.sh --pdf` then `.venv/bin/python -B -m unittest discover -s tests -v`.

The suite checks tracked links, the version and fixture reproducibility. The file checks detect common publication mistakes, not every possible form of personal data. Review staged files manually.
