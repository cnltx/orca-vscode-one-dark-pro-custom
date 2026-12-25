#!/usr/bin/env bash
set -euo pipefail
PLUGIN_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
echo "Installing VS Code One Dark Pro (Custom) from ${PLUGIN_DIR} ..."
orca plugin install "${PLUGIN_DIR}" --json
echo "Installed! In Orca Settings -> Appearance, select:"
echo "  App theme (Dark):      VS Code One Dark Pro (Custom)"
echo "  Terminal theme (Dark): VS Code One Dark Pro (Custom)"
