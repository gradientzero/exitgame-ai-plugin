#!/usr/bin/env bash
# Build the skill pack (EGM-389): the code-game skill without the MCP server, for claude.ai
# (upload the zip under Settings > Capabilities > Skills) and other AI tools (attach the files).
# Output: dist/exitgame-skill-pack-<version>.zip with one folder sdk-code-game/.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
plugin="$root/plugins/exitgame"
version="$(node -p "require('$plugin/.claude-plugin/plugin.json').version")"
out="$root/dist"
pack="$out/sdk-code-game"

rm -rf "$out"
mkdir -p "$pack"
cp "$plugin/skills/sdk-code-game/"*.md "$pack/"
cp -R "$plugin/template" "$plugin/tools" "$pack/"
cp "$root/LICENSE" "$pack/"
rm -f "$pack/tools/SOURCE.txt"
# In the pack every file sits in the skill folder, not in a plugin.
sed -i.bak \
  -e 's#${CLAUDE_PLUGIN_ROOT}/skills/sdk-code-game/#${CLAUDE_PLUGIN_ROOT}/#g' \
  -e 's#${CLAUDE_PLUGIN_ROOT}#<skill folder>#g' \
  "$pack/SKILL.md"
rm "$pack/SKILL.md.bak"
grep -q 'CLAUDE_PLUGIN_ROOT' "$pack/SKILL.md" && { echo "SKILL.md still names the plugin root" >&2; exit 1; }

(cd "$out" && zip -qr -X "exitgame-skill-pack-$version.zip" sdk-code-game)
echo "Built dist/exitgame-skill-pack-$version.zip"
