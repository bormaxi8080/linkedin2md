#!/usr/bin/env bash
set -eu
umask 077
cd "$(dirname "$0")"
case "$*" in
  ""|--pdf) ;;
  *) echo 'Usage: bash install.sh [--pdf]' >&2; exit 2 ;;
esac
python3 -c 'import sys; sys.exit("Python 3.10 or newer required") if sys.version_info < (3, 10) else None'
if [ -L workspace ] || [ -L .venv ]; then
  echo "Refusing to install into symlinked directories" >&2
  exit 1
fi
mkdir -p workspace/input workspace/output workspace/backup
if [ "${1:-}" = --pdf ]; then
  python3 -c 'import sys; sys.exit("Optional PDF support requires Python 3.11+") if sys.version_info < (3, 11) else None'
  python3 -m venv .venv
  .venv/bin/python -m pip install --disable-pip-version-check --require-hashes --only-binary=:all: -r requirements-pdf.txt
  .venv/bin/python -m pip check
  exec ./linkedin2md doctor --pdf
fi
exec ./linkedin2md doctor
