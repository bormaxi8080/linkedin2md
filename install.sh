#!/usr/bin/env bash
set -eu
root="$(cd "$(dirname "$0")" && pwd -P)"
umask 077
mkdir -p "$root/workspace/input" "$root/workspace/backup" "$root/workspace/output"
python3 -B "$root/linkedin2md.py" --version
