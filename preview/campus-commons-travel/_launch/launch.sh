#!/bin/bash
# Builds the launch-ready site from the preview. Pushes nothing.
#   ./launch.sh dry-run OUTPUT_FOLDER    works with empty slots, for testing
#   ./launch.sh final   OUTPUT_FOLDER    refuses unless the required slots are filled
set -e
cd "$(dirname "$0")"
if [ $# -ne 2 ] || { [ "$1" != "dry-run" ] && [ "$1" != "final" ]; }; then
  sed -n 2,5p "$0"; exit 2
fi
exec python3 build.py "$1" "$2"
