# Library index

`plugins/exitgame/skills/make-game/library.md` gives agents an overview of the platform
library: what each drawing style looks like and how many pictures each style has per theme.
Without it, an agent sees only opaque tags (`Stil1` … `Stil16`) and draws its own pictures.

The library syncs from outside, now and then, and is not in a local checkout. So the index is a
snapshot we refresh by hand.

## When

- After a library sync on prod (new styles, themes or many new pictures).
- Before a plugin release, when the snapshot is more than about two months old.

## Refresh the counts

1. On exitgames-editor.com, make a key: **Settings → Profile → Keys for your AI tools**.
2. Open any code game you own and copy its id from the URL (`/dashboard/games/<id>/code`).
3. In your own terminal (not in an AI chat, so the key stays out of transcripts):

   ```bash
   EXITGAMES_TOKEN=ege_pat_… node scripts/library-index.mjs --game <id>
   ```

   It makes about 1,000 read-only MCP calls (styles × themes), paced to the server limit of 60 a minute (about 17 minutes), and rewrites only the part of
   `library.md` between the `generated` markers. `--url` picks another platform (default prod;
   develop has other tag ids and labels, and fewer pictures). `--min-theme <n>` sets which
   themes get their own row (default 50 pictures).
4. Revoke the key if you do not need it any more.

## Refresh the style notes

The table "Drawing styles" is hand-written. When the script shows a new style, or a style's
strongest themes change, look at a few pictures of it (`list_assets` with the style tag, then
`view_asset`, or the style's `sample` URL from `list_asset_tags`) and write one line: the look in
plain words and the themes it fits.

Then bump the plugin version (patch) and release (`docs/release.md`).
