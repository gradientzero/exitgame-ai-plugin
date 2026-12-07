# Skills

Every skill sits in its own folder here (`<name>/SKILL.md`), so every agent tool finds it.
Technical skills (gradientzero): `make-game` (with `template/` and `tools/`) and `publish-game`.
All `escape-game-*` skills belong to the content team.

## Content skills

The `escape-game-*` skills design escape games for maths and
science (lower secondary school, iPad, teams of two): from the brief to the storyboard, the
interactions, graded hints, the scene list, the images, the build and an independent review.
They build each game as a code game for the Exit-Game Editor, with the technical skills
`make-game` and `publish-game`.

Authors: Prof. Dr. Daniel Thurm and team, Universität Siegen (plugin `mathe-escape-games`
0.3.9, imported 2026-12-03). Adapted to the platform by gradientzero.

The skills are written in German. The AI talks to each user in the user's own language.

| Skill | What it does |
|---|---|
| `escape-game-gesamt` | Start here. Runs the whole chain, stops for decisions, keeps `STAND.md` per game. Attachments: shared rules (`GEMEINSAME-VORGABEN.md`), team decisions (`ENTSCHEIDUNGEN.md`), project data (`PROJEKT.md`), the platform mapping (`PLATTFORM.md`), and a converter for old editor exports. |
| `escape-game-storyboard` | From the idea to the finished storyboard; also rebuilds of old editor games. |
| `escape-game-vorschauvideo` | Optional: a drawn preview video with a voice, right after the storyboard. |
| `escape-game-interaktion` | Every action with things, step by step, and a test page the team plays. |
| `escape-game-hilfen` | Graded hints (after Zech) and the instructions of AI characters, with leak tests. |
| `escape-game-szenenliste` | The machine-readable build list, checked against the storyboard. |
| `escape-game-bilder` | Images: from the platform library and, if the user connected one, an image generator (for example fal.ai). |
| `escape-game-bau-frei` | Builds the code game: separate, testable game logic; game doctor; preview; upload as an unpublished version. |
| `escape-game-spielpruefung` | Independent review by fresh agents, with a test link and a video for the team's release. |

## How they meet the platform

`escape-game-gesamt/anlagen/PLATTFORM.md` maps the content process to the platform: package
format, hints in `puzzles.json`, answer protection, AI characters, statistics, test link
(unpublished version), publishing, and where images and sounds come from. It wins in technical
questions. The content rules (didactics, interaction, images, review) are unchanged.

A media generator is optional. Without one, images and sounds come from the platform library;
an intro video then is not possible.

## Add or change a skill

One folder per skill with a `SKILL.md` inside. CI checks the name and description
(`scripts/check-skills.mjs`). How to add a skill: see `docs/anleitung.md` in the repository root.
