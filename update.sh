#!/usr/bin/env bash
set -eu
root="$(cd "$(dirname "$0")" && pwd -P)"
if [ "$#" -lt 3 ] || [ "$#" -gt 4 ]; then
  echo "Usage: $0 INPUT OUTPUT BACKUP [0|1]" >&2
  exit 2
fi
case "${4:-0}" in
  0) set -- --input "$1" --output "$2" --backup "$3" ;;
  1) set -- --input "$1" --output "$2" --backup "$3" --regenerate ;;
  *) echo "Expected 0 or 1" >&2; exit 2 ;;
esac
exec "$root/linkedin2md" convert "$@"
