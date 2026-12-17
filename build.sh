#!/usr/bin/env bash
set -eu
root="$(cd "$(dirname "$0")" && pwd -P)"
if [ "$#" -ne 1 ]; then echo "Usage: $0 OUTPUT" >&2; exit 2; fi
exec "$root/linkedin2md" index --output "$1"
