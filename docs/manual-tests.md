# Manual tests: skill pack (EGM-389)

CI builds both packs and checks that the pack's `SKILL.md` names no preview, MCP or
`publish-game`. It runs nothing from inside the packs (the doctor runs on the plugin's template),
and it cannot test the packs inside the AI tools: that needs paid accounts and a person. Run these before you tell
teachers about a new pack, and write the result (date, tool, plan, pass/fail, notes) in the
table at the end.

Not tested so far (2026-12-02): everything below. Nobody has run either pack in claude.ai or
ChatGPT yet.

## Claude (claude.ai, Pro)

- [ ] Settings → Capabilities: "Code execution and file creation" on.
- [ ] Customize → Skills → + → Create skill → Upload a skill: `exitgame-skill-pack-<v>.zip` is
      accepted without unpacking. The skill `make-game` shows in the list.
- [ ] New chat: "Bau mir ein Exit-Game über Brüche für Klasse 6, ein Raum, Deutsch. Gib mir die
      ZIP-Datei." Claude loads the skill (shows "make-game" in the tool use).
- [ ] Does `node` exist in the sandbox, and is it version 22 or newer? (`node --version`). If
      not: does Claude follow the fallback (check by hand, say so in one line)?
- [ ] `node <skill folder>/tools/doctor.mjs <game>` runs and says `ready to upload`.
- [ ] Claude does not offer the local preview link.
- [ ] The answer gives a zip to download; files sit at the zip root.
- [ ] Upload the zip in the editor as a new game: report is OK, the game can be won.
- [ ] Download that game as zip (Verwalten → download icon in the version row), attach it in a new chat, ask for a change
      ("mach das Rätsel leichter"). Upload the result as **Neue Version hochladen**: the old
      version is still in the list.
- [ ] Upload a broken zip on purpose (delete `puzzles.json`): the report is readable, without
      tech words. Paste it into the chat: Claude fixes it.
- [ ] Team/Enterprise plan: is "Upload a skill" there, or must an owner allow it?

## ChatGPT (Plus) and one more tool

- [ ] Project instructions accept the whole `INSTRUCTIONS.md` (limit unverified for projects;
      custom GPTs: 8000 characters, the build checks that).
- [ ] The four files attach: `code-game-format.md`, `game-sdk.md`, `look-and-feel.md`, `exitgame-files.zip`.
- [ ] Same new-game prompt as above. Does the sandbox unzip `exitgame-files.zip`?
- [ ] Does the sandbox have Node 22+ for `tools/doctor.mjs`? If not: does the AI check by hand
      and say so?
- [ ] The answer gives a zip; upload works; the game can be won.
- [ ] Change round trip (download, attach, change, upload as new version) as above.
- [ ] Repeat the new-game prompt in one more tool (for example Gemini or Mistral Le Chat) and
      note what breaks.

## Results

| Date | Tool and plan | Pack version | Result | Notes |
| --- | --- | --- | --- | --- |
| | | | | |
