#!/usr/bin/env bash

# Copy repository Codex prompts into the user's Codex prompts directory.
# Uses cp -vup to preserve attributes, skip newer destination files, and show actions.

set -euo pipefail

SCRIPT_DIR="$(CDPATH="" cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_DIR="$SCRIPT_DIR/prompts"
DEST_DIR="$HOME/.codex/prompts"

if [[ ! -d "$SOURCE_DIR" ]]; then
  echo "ERROR: Source prompts directory not found: $SOURCE_DIR" >&2
  exit 1
fi

mkdir -p "$DEST_DIR"

cp -vup "$SOURCE_DIR"/* "$DEST_DIR"/

echo "Done. Synced prompts from $SOURCE_DIR to $DEST_DIR"
