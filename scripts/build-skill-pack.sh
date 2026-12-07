#!/usr/bin/env bash
# Build the skill pack (EGM-389): the code-game skill without the MCP server, in two variants.
#
# dist/exitgame-skill-pack-<version>.zip  claude.ai: upload under Customize > Skills. One folder
#                                         make-game/ (the folder name must match the skill name).
# dist/exitgame-chat-pack-<version>.zip   ChatGPT and other AI tools: INSTRUCTIONS.md (paste into
#                                         the project or GPT instructions) plus four files to
#                                         attach: the three docs and exitgame-files.zip.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
plugin="$root/plugins/exitgame"
version="$(node -p "require('$plugin/.claude-plugin/plugin.json').version")"
out="$root/dist"
pack="$out/make-game"
chat="$out/exitgame-chat-pack"

rm -rf "$out"
mkdir -p "$pack" "$chat/files"

# --- claude.ai skill zip ---
cp "$plugin/skills/make-game/"*.md "$pack/"
cp -R "$plugin/template" "$plugin/tools" "$pack/"
cp "$root/LICENSE" "$pack/"
# A chat has no local preview (nobody can open a link into the sandbox) and no MCP server.
rm -f "$pack/tools/SOURCE.txt" "$pack/tools/preview.mjs"
# In the pack every file sits in the skill folder, not in a plugin.
sed -i.bak \
  -e 's#${CLAUDE_PLUGIN_ROOT}/skills/make-game/#${CLAUDE_PLUGIN_ROOT}/#g' \
  -e 's#${CLAUDE_PLUGIN_ROOT}#<skill folder>#g' \
  -e 's#, check it with the game doctor and play it in the local preview\.# and check it with the game doctor.#' \
  -e 's#, check or preview an#, or check an#' \
  -e '/tools\/preview\.mjs`: the local preview/d' \
  -e '/^A whole escape game for school/,/uses this skill to build\.$/d' \
  "$pack/SKILL.md"
rm "$pack/SKILL.md.bak"
# Steps 6 (preview) and 7 (upload with publish-game) become the chat steps; the sections after them stay.
node -e '
  const fs = require("fs");
  const [file, steps] = process.argv.slice(1);
  const s = fs.readFileSync(file, "utf8");
  const from = s.indexOf("6. **Preview**"), to = s.indexOf("\n## ", from) + 1;
  if (from < 0 || to <= from) { console.error("SKILL.md: steps 6-7 not found"); process.exit(1); }
  fs.writeFileSync(file, s.slice(0, from) + fs.readFileSync(steps, "utf8") + s.slice(to));
' "$pack/SKILL.md" "$root/skill-pack/chat-steps.md"
cat "$root/skill-pack/chat-notes.md" >> "$pack/SKILL.md"
if grep -nE 'CLAUDE_PLUGIN_ROOT|preview|publish-game|MCP' "$pack/SKILL.md"; then
  echo "SKILL.md of the pack still names something the pack lacks (lines above)" >&2
  exit 1
fi
find "$out" -name .DS_Store -delete
(cd "$out" && zip -qr -X "exitgame-skill-pack-$version.zip" make-game)

# --- ChatGPT & co. ---
cp "$root/skill-pack/INSTRUCTIONS.md" "$plugin/skills/make-game/code-game-format.md" \
  "$plugin/skills/make-game/game-sdk.md" "$plugin/skills/make-game/look-and-feel.md" \
  "$root/LICENSE" "$chat/"
cp -R "$plugin/template" "$chat/files/template"
mkdir -p "$chat/files/tools"
cp "$plugin/tools/doctor.mjs" "$chat/files/tools/"
find "$chat" -name .DS_Store -delete
(cd "$chat/files" && zip -qr -X ../exitgame-files.zip template tools)
rm -rf "$chat/files"
# ChatGPT custom GPTs take at most 8000 characters of instructions.
chars="$(node -p "require('fs').readFileSync('$chat/INSTRUCTIONS.md', 'utf8').length")"
[ "$chars" -le 8000 ] || { echo "INSTRUCTIONS.md has $chars characters, at most 8000" >&2; exit 1; }
(cd "$out" && zip -qr -X "exitgame-chat-pack-$version.zip" exitgame-chat-pack)

echo "Built dist/exitgame-skill-pack-$version.zip and dist/exitgame-chat-pack-$version.zip"
