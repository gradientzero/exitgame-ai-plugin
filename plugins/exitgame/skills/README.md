# Skills

Every skill sits in its own folder here (`<name>/SKILL.md`), so every agent tool finds it.

**`make-game` is the one entry point** for every game: a new game or a change to an existing one.

- **Content (Universität Siegen):** `make-game`. A tutor that helps a teacher, student or pupil
  develop their own game (from notes and sketches, a rough idea or from scratch), gives feedback
  and ideas on request, and keeps the plan in `GAME.md` (template: `make-game/spielplan-vorlage.md`).
  Then it builds, checks and uploads the game. Standards for whatever the person left open:
  `make-game/anlagen/BAUVORGABEN.md`. Building movement and real physics:
  `make-game/anlagen/bewegung.md` with examples in `make-game/beispiele/`.
- **Technique (gradientzero):** `game-kit` (package format, SDK, `template/`, `tools/` with the
  game doctor and preview, platform library, media) and `publish-game` (upload, publish). They
  hold no design rules.

The content skill is written in German. The AI talks to each user in the user's own language.

| Skill | What it does |
|---|---|
| `make-game` | Start here, for every game. Tutor for developing the game, then build, check and upload. Also for changing a game. |
| `game-kit` | Technique for code games: package format, SDK, template, game doctor, preview, platform library and media. |
| `publish-game` | Upload and publish through the `exit-games` connection. |

## Add or change a skill

One folder per skill with a `SKILL.md` inside. CI checks the name and description
(`scripts/check-skills.mjs`). How to add a skill: see `docs/anleitung.md` in the repository root.
