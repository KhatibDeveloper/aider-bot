#!/usr/bin/env bash
set -e

REPO_URL="https://githubusercontent.com"
INSTALL_DIR="$HOME/.local/bin"
TARGET_FILE="$INSTALL_DIR/aider-bot"

mkdir -p "$INSTALL_DIR"

echo "Downloading aider-bot CLI from GitHub..."
curl -fsSL "$REPO_URL/src/installer.py" -o "$TARGET_FILE"
chmod +x "$TARGET_FILE"

echo "Installed successfully to $TARGET_FILE"
if [[ ":$PATH:" != *":$INSTALL_DIR:"* ]]; then
  echo "Note: Add $INSTALL_DIR to your PATH to run 'aider-bot' from anywhere."
fi
