# Media: where pictures, sounds and films come from

Every file the game shows or plays must be in the package under `assets/` and be loaded with
`game.asset(path)` (offline rule in `code-game-format.md`). Get each file from the first source
that fits, and write down where it came from.

**Start with the library.** It holds about 12,000 curated pictures in 15 drawing styles, made
for games like this one: backgrounds for whole scenes, objects and characters as cut-outs. A
game built from it looks finished; a game of shapes you drew yourself mostly does not. Read
`library.md` first: it shows what the library holds by style and theme, and how to pick a style.
Skip the library only when the user asks for another source, or when it has nothing that fits
(then say so).

## 1. The platform library (needs the connection to the platform)

The platform has a curated library of pictures and films (no sounds yet), cleared for use in
games on the platform. Overview: `library.md`. The connection to the platform (the `exit-games`
server) has three tools for it:

1. `list_assets` with `{ gameId, type: "image" | "video" | "audio", search?, tagIds?, page? }`
   finds files. With a code game's `gameId` it lists only the library. Each item has `id`,
   `name`, `tags`, size, `width`/`height` or `durationMs`, and other variants of the same
   picture in `variants`. `list_asset_tags` with `{ type }` gives the tags (themes, drawing
   styles, categories) for `tagIds`. Search words are English.
2. `view_asset` with `{ gameId, type, assetId }` shows a picture or film as a small image. Look
   at a picture before you take it.
3. `get_asset_file` with `{ gameId, type, assetId }` answers `{ url, fileName, contentType,
   bytes, ... }`. Download it: `curl -o assets/<fileName> "<url>"`. Check `bytes`: one file may
   have at most 25 MB.
4. Add the file to `libraryAssets` in `meta.json`:
   `{ "type": "image", "id": "<assetId>", "path": "assets/<fileName>" }`. This is only a back
   link: the game's page on the platform shows which files came from the library. The game
   always loads its own copy, so it keeps working when the library changes.

The tools need a game: create it on the platform first (`create_code_game`).
Never put the library URL into the game. Keep one drawing style per game: pick it from the
drawing-style tags (group `zeichenstil`). A style may have `sample`, the URL of a picture that
shows the style: show it to the user, or download it and look at it, before you pick.

## 2. A media generator the user connected (optional)

The user may connect a generator for pictures, sounds, music, speech or films as their own
connection, for example fal.ai or Replicate. The plugin does not need one and does not bring
one. If one is connected and the user wants it:
- Use only models whose results may be used commercially. Read the model's terms before the
  first use.
- Tell the user what a run will cost before a big run.
- Never put a key into a file.
- Ask for no text, letters or numbers in pictures: the game writes texts itself, so they can be
  translated.

## 3. Made by you

Always yours: effects in code (fire, smoke, steam, sparks, light, shadow, the moving surface and
level of a liquid), sounds made with Web Audio, texts and numbers on things, and maths figures
drawn like chalk or ink on the picture of a thing.

Pictures of things and places you make yourself (SVG, canvas) come last, but they are allowed:
- when there is neither the library (no connection to the platform) nor a generator, or neither
  has what the game needs;
- when the user wants a drawn look (choice "Gezeichneter Stil" in `make-game`);
- as placeholders until the real pictures come.
Before you draw, offer the better sources once: the library comes with the connection to the
platform (skill `publish-game`, "Connect"), a generator with the user's own MCP server. If the
user goes on without them, draw the whole game in one style and make it look good
(`look-and-feel.md`, "Drawing your own"). Never mix drawn things into library pictures of
another style.

## Write down where each file came from

Put one line per file into `GAME.md` (or the game's picture log): `assets/<file>` → library
(`assetId`), generator (provider, model, prompt, link to the terms) or drawn.
