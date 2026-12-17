# Installation

Run `bash install.sh` in the checkout. The setup checks Python 3.10+, creates workspace directories with a restrictive umask and runs `./linkedin2md doctor`. Existing directory permissions stay unchanged. The launcher prefers the project virtual environment. Use Python directly with `python3 -B linkedin2md.py --help` if Bash is unavailable. Native Windows use is untested.

For PDF support, install a Python distribution with venv and pip, then run `bash install.sh --pdf`. The installer requests binary wheels only. Supply a local TTF via `LINKEDIN2MD_FONT` or `--font`. The renderer checks common Linux, macOS and Windows paths. No fonts are distributed with the tool. Check glyph coverage and embedding permissions before sharing PDFs.

The working directory determines the default workspace. Invoke commands from the project root or provide explicit paths.
