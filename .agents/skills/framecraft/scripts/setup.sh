#!/bin/sh
# FrameCraft skill setup wrapper: locate the FrameCraft library and run tools/setup.sh.
#   sh setup.sh                    report missing system tools and package tiers -> LIB=<path>
#   sh setup.sh deps [voice] [music]
set -e

is_lib() { [ -f "$1/AGENTS.md" ] && [ -d "$1/core/render" ]; }

SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd -P)
if [ -n "$FRAMECRAFT_HOME" ] && is_lib "$FRAMECRAFT_HOME"; then
  LIB=$FRAMECRAFT_HOME
elif is_lib "$SCRIPT_DIR/../../.."; then
  LIB=$(cd "$SCRIPT_DIR/../../.." && pwd -P)
elif is_lib "$SCRIPT_DIR/../../../.."; then
  LIB=$(cd "$SCRIPT_DIR/../../../.." && pwd -P)
elif top=$(git rev-parse --show-toplevel 2>/dev/null) && is_lib "$top"; then
  LIB=$top
elif is_lib "$HOME/.framecraft"; then
  LIB=$HOME/.framecraft
else
  echo "✗ FrameCraft library not found. Set FRAMECRAFT_HOME to the repository path." >&2
  exit 1
fi

exec sh "$LIB/tools/setup.sh" "$@"
