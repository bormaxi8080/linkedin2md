# Contributing

Use fictional profiles, reserved example domains and local test directories. Do not submit real exports, contact data, screenshots of private workspaces, tokens or identifiable logs. Explain the change, migration impact and tests in the pull request.

Before submitting, reproduce your change with the [example files](examples/README.md), run the checks for the affected modes and inspect `git diff --cached`. Follow [the release process](VERSIONING.md). Keep new flags and privacy behavior consistent across the English and Russian guides.

## Checks

Run `python3 -B -m unittest discover -s tests -v` for offline tests and `shellcheck linkedin2md install.sh update.sh build.sh` for the Bash entry points. For the optional renderer, run `bash install.sh --pdf` then `.venv/bin/python -B -m unittest discover -s tests -v`.

The suite checks tracked links, the version and fixture reproducibility. The file checks detect common publication mistakes, not every possible form of personal data. Review staged files manually.

## Publication checks

PDF installation requires Python 3.11+ and compatible wheels. Markdown still supports Python 3.10+. In a fresh clone, enable the staged and outgoing checks with `git config --local core.hooksPath .githooks`. If you use existing hooks, integrate the two scripts manually. Inspect changes before pushing. CI runs after upload.

Run `python3 tools/check_publication.py` on the index. To locate a reported entry, number the paths in `LC_ALL=C git ls-files | LC_ALL=C sort | cat -n` for ordinary ASCII paths. The scanner rejects common contact patterns, private directories, non-text files and changes to the approved fictional fixture digest. Review any fixture update independently before updating that digest.

Weekly and pull request checks run CodeQL and `python3 tools/audit_pdf.py`. The audit compares wheel hashes, PyPI advisories and the CycloneDX inventory in docs/pdf.cdx.json. For a reviewed pin update run `python3 tools/audit_pdf.py --refresh`, inspect every difference and retest PDF installation in a clean environment.

### Dependabot PDF updates

When a pip PR fails the inventory check, CI regenerates the wheel hashes and CycloneDX inventory in a read-only job and uploads a `pdf-refresh` patch if the refresh succeeds. The check stays red until the committed files match. On the same PR head, inspect the downloaded patch, run `git apply --check pdf-refresh.patch`, then `git apply pdf-refresh.patch`. Alternatively, regenerate it locally with the command above.

Check the package metadata and licenses before updating the reviewed digest in [.github/rights.json](.github/rights.json). Follow the [rights review](.github/RIGHTS_REVIEW.md), run both checks again, and commit the reviewed files with the version and changelog. CI never approves licenses or pushes to the PR branch.
