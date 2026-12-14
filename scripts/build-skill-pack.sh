#!/usr/bin/env bash
# Build the skill pack (EGM-389): the code-game skill without the MCP server, in two variants.
#
# dist/exitgame-skill-pack-<version>.zip  claude.ai: upload under Customize > Skills. One folder
#                                         make-game/ (the folder name must match the skill name).
# dist/exitgame-chat-pack-<version>.zip   ChatGPT and other AI tools: INSTRUCTIONS.md (paste into
#                                         the project instructions) plus four files to attach:
#                                         three docs and exitgame-files.zip (free ChatGPT: at most
#                                         five files per project).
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
# One skill named make-game: the technique of game-kit as SKILL.md, plus the tutor of make-game
# (tutor.md), the plan template, the build standards and the movement guide, all in one folder.
kit="$plugin/skills/game-kit"
mg="$plugin/skills/make-game"
cp "$kit/"*.md "$pack/"
cp -R "$kit/template" "$kit/tools" "$pack/"
cp "$mg/spielplan-vorlage.md" "$mg/anlagen/BAUVORGABEN.md" "$mg/anlagen/bewegung.md" \
  "$mg/skripte/teile_freistellen.py" "$root/LICENSE" "$pack/"
cp -R "$mg/beispiele" "$pack/"
# tutor.md: the SKILL.md of make-game without its front matter, with a note on what the pack lacks.
node -e '
  const fs = require("fs");
  const [src, dst] = process.argv.slice(1);
  let s = fs.readFileSync(src, "utf8").replace(/^---\n[\s\S]*?\n---\n/, "");
  const note = "> **Im Paket:** Was hier über den Skill `game-kit` steht, steht in `SKILL.md` dieses Ordners; alle genannten Dateien liegen in diesem Ordner. Eine Verbindung zur Plattform (Skill `publish-game`, Bildbibliothek, Hochladen) gibt es im Paket nicht: Übergib das Spiel am Ende als ZIP-Datei, die Person lädt sie selbst hoch.\n\n";
  s = s.replace(/^(\s*#[^\n]*\n)/, "$1\n" + note);
  fs.writeFileSync(dst, s);
' "$mg/SKILL.md" "$pack/tutor.md"
# A chat has no local preview (nobody can open a link into the sandbox) and no MCP server.
rm -f "$pack/tools/SOURCE.txt" "$pack/tools/preview.mjs"
# All files lie next to SKILL.md in the pack.
sed -i.bak \
  -e 's#`make-game/anlagen/BAUVORGABEN.md`#`BAUVORGABEN.md`#g' \
  -e 's#`anlagen/BAUVORGABEN.md`#`BAUVORGABEN.md`#g' \
  -e 's#`anlagen/bewegung.md`#`bewegung.md`#g' \
  -e 's#`skripte/teile_freistellen.py`#`teile_freistellen.py`#g' \
  -e 's#`game-kit/\([a-z-]*\.md\)`#`\1`#g' \
  -e 's#the skill `game-kit`#this skill#g' -e 's#skill `game-kit`#this skill#g' \
  "$pack/"*.md
rm "$pack/"*.md.bak
# SKILL.md: the pack is the entry point, so name and description change, and the design rules
# point at the files in the pack.
node -e '
  const fs = require("fs");
  const file = process.argv[1];
  let s = fs.readFileSync(file, "utf8");
  const swap = (from, to) => {
    if (!s.includes(from)) { console.error("SKILL.md: not found: " + from.slice(0, 60)); process.exit(1); }
    s = s.replace(from, to);
  };
  s = s.replace(/^---\n[\s\S]*?\n---\n/, "---\nname: make-game\ndescription: Make or change a code game for the Exit-Game Editor (a game of your own HTML/JS, uploaded as a zip) and check it with the game doctor. Use when the user asks to build, change, fix or check an exit game, escape room or code game for the Exit-Game Editor.\n---\n");
  swap(s.slice(s.indexOf("This skill holds only the technique."), s.indexOf("Files of this skill.")),
    "**Start here.** Before you build, guide the person through developing their own game as\n`tutor.md` (German) says: the ideas come from them, you give feedback, and proposals only on\nrequest. Their plan goes at the top of `GAME.md` (template: `spielplan-vorlage.md`). Standards\nfor whatever they left open: `BAUVORGABEN.md`; movement and real physics: `bewegung.md` and\n`beispiele/`. All lie in this folder.\n\n");
  swap("# Game kit: the technical side of a code game", "# Make a code game");
  swap("the plan comes from `make-game` (scenes, puzzles, interactions, look).", "develop it with the person as `tutor.md` says.");
  swap("by the rules of `make-game`\n   (`BAUVORGABEN.md`)", "and, where the person left\n   something open, by `BAUVORGABEN.md`");
  swap("Check it against the\nrules of `make-game` and the choices in `GAME.md`.", "Check it against the\nplan in `GAME.md` and `BAUVORGABEN.md`.");
  fs.writeFileSync(file, s);
' "$pack/SKILL.md"
sed -i.bak -e '/tools\/preview\.mjs`: the local preview/d' "$pack/SKILL.md"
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
cp "$root/skill-pack/INSTRUCTIONS.md" "$kit/code-game-format.md" "$kit/game-sdk.md" \
  "$pack/tutor.md" "$root/LICENSE" "$chat/"
cp -R "$kit/template" "$chat/files/template"
mkdir -p "$chat/files/tools"
cp "$kit/tools/doctor.mjs" "$chat/files/tools/"
cp "$pack/look-and-feel.md" "$pack/BAUVORGABEN.md" "$pack/spielplan-vorlage.md" "$pack/bewegung.md" "$pack/teile_freistellen.py" "$chat/files/"
cp -R "$pack/beispiele" "$chat/files/"
find "$chat" -name .DS_Store -delete
(cd "$chat/files" && zip -qr -X ../exitgame-files.zip template tools beispiele look-and-feel.md BAUVORGABEN.md spielplan-vorlage.md bewegung.md teile_freistellen.py)
rm -rf "$chat/files"
# ChatGPT custom GPTs take at most 8000 characters of instructions.
chars="$(node -p "require('fs').readFileSync('$chat/INSTRUCTIONS.md', 'utf8').length")"
[ "$chars" -le 8000 ] || { echo "INSTRUCTIONS.md has $chars characters, at most 8000" >&2; exit 1; }
(cd "$out" && zip -qr -X "exitgame-chat-pack-$version.zip" exitgame-chat-pack)

echo "Built dist/exitgame-skill-pack-$version.zip and dist/exitgame-chat-pack-$version.zip"
