# Plattform: Spiele als Code-Spiele im Exit-Game Editor

Stand 03.12.2026 (gradientzero). Diese Anlage verbindet die Escape-Game-Skills mit der Plattform
[Exit-Game Editor](https://exitgames-editor.com) und den technischen Skills dieses Plugins
(`game-kit`, `publish-game`). Die Punkte unter „Bitte bestätigen“ sind Vorschläge von
gradientzero, noch keine Team-Entscheidungen.

## Vorrang

- **Technik** (Paket, Hochladen, Ausleseschutz, Speichern, KI-Anbindung, Statistik, Testlink,
  Veröffentlichen): Diese Anlage geht ENTSCHEIDUNGEN.md, GEMEINSAME-VORGABEN.md und den
  technischen Teilen der Skills vor. Wo ein Skill noch von `dist/`, `dist-test/`, Prüfsummen,
  `geheim.json` oder einem Artifact als Testlink spricht, gilt die Tabelle unten.
- **Inhalt, Didaktik, Bedienung, Bilder, Ton, Prüfmaßstäbe:** unverändert nach den Skills, den
  gemeinsamen Vorgaben und den Team-Entscheidungen. Die Plattform ändert daran nichts.
- Der Eintrag vom 31.10.2026 „der Exit Game Editor wird nicht mehr genutzt“ meinte den
  Block-Editor. Code-Spiele sind frei programmiert (eigenes HTML/JS) und laufen auf der Plattform.

## Sprache

Die Skills sind deutsch. Sprich mit dem Auftraggeber in seiner Sprache (er schreibt Englisch →
du antwortest Englisch, auch die Fragen aus Schritt 0). Dateinamen, Schlüssel und Kennungen
bleiben wie in den Skills. Die Spielsprache steht in der Szenenliste (`sprache`); weitere
Sprachen fügt die Plattform später per KI-Übersetzung hinzu (`code-game-format.md`, „Add a
language“).

## Technische Grundlage

Ein Spiel ist ein **Code-Spiel im Format 2**. Format, SDK und Werkzeuge stehen im Skill
`game-kit` (`code-game-format.md`, `game-sdk.md`, Vorlage `template/`, Spiel-Doktor
`tools/doctor.mjs`, lokale Vorschau `tools/preview.mjs`). Lies beide Dokumente, bevor du baust
oder prüfst. Hochladen und Veröffentlichen: Skill `publish-game` (MCP-Server `exit-games`).

| Bisher (Skill escape-game-bau-frei bis v0.5.21) | Jetzt |
|---|---|
| `spiel/` als Quelle, `npm run build` → `dist/` | `spiel/` **ist** das Paket (Kopie von `template/`), ohne Build. Hochgeladen wird ein Zip seines Inhalts. `package.json` nur, wenn die Prüfskripte Pakete brauchen (etwa Playwright), und dann in `spiele/<id>/`, nie in `spiel/`. |
| `dist-test/` (Fassung mit Testhilfe) | Dieselben Dateien, gespielt im Modus `preview`: lokal mit `preview.mjs` oder auf der Plattform als Vorschau einer unveröffentlichten Version. Eine zweite Fassung gibt es nicht. |
| Hash über `dist/` und `dist-test/`, Bau-Kennung | Commit von `spiele/<id>/` und die `versionId` aus dem Bericht des Hochladens; im Spiel `game.context.versionId`. Lokal ist sie `local`. |
| `spiel/texte/<sprache>.json` | `spiel/texts/<sprache>.json`. Ein Textschlüssel mit Punkten (`bedienung.neu_starten`) wird verschachtelt abgelegt und mit `game.t('bedienung.neu_starten')` gelesen. Je Ebene nur Buchstaben, Ziffern, `_` und `-`. |
| `spiel/logik.js`, übriger Code | `spiel/src/logik.js`, Darstellung in `spiel/src/` (eine Datei je Szene unter `src/scenes/`). |
| `spiel/assets/` | `spiel/assets/`, geladen mit `game.asset(pfad)` (sonst geht es auf dem iPad ohne Netz nicht). |
| `pruefsummen.json`, `geheim.json`, Salz, AES je Freischaltung | Entfallen. Antworten stehen nur in `spiel/puzzles.json`; die Plattform liefert die Datei nie aus und prüft selbst (`game.puzzle.attempt`). Was eine richtige Antwort freischaltet (Texte, Daten), steht im `unlock` des Rätsels; es ist mit der Antwort verschlüsselt (nur bei genauen Antworten). |
| Hilfetexte im Spiel, verschlüsselt | Stufen nach Zech als `hints` des Rätsels in `puzzles.json` (Abschnitt „Hilfen“ unten). |
| `ki/rollen.json`, `config.json` mit `kiServer` | `spiel/characters.json` (wird nie ausgeliefert) und `game.ai.chat(figur, frage, { context })`. Die Plattform setzt Antwortsprache und Sicherheitsregeln. Kein Schlüssel, keine KI-Adresse im Code. |
| Spielstand im Gerät | `game.saveState()` / `game.loadState()`, höchstens 64 KB, nach jeder Aktion, mit der aktuellen Szene; beim Laden startet das Spiel in dieser Szene. Die Plattform speichert ihn mit dem Rätselfortschritt, in einer Klassensitzung auf dem Server. |
| „Neu starten“ im Menü | Nach der Nachfrage `game.restart()` (braucht Netz; ohne Netz lehnt die Plattform mit einer kurzen Meldung ab). |
| Abschluss | Gebrauchte Zeit zeigen, dann `game.finish()`. |
| Protokoll für die Lehrkraft | Die Plattform zählt ohne Code: Start, Versuche, gezeigte Hilfen, Szene, Neustarts, Abschluss, Leerlauf. Was das Protokoll darüber hinaus verlangt (Tipps und Ziehbewegungen bis zur Lösung, Sichtdauer je Rätsel), sendet das Spiel als eigene Ereignisse: in `manifest.json` `events` erklären, mit `game.track()` senden, nur Zahlen. |
| Testhilfe `window.__spiel` nur in `dist-test/` | `window.__spiel` nur, wenn `game.context.mode === 'preview'`. In `play` und `competition` fehlt sie. Sie enthält keine Antworten. |
| `spiel/testwerte.json` | `spiel/tests/testwerte.json` (`tests/` wird nie ausgeliefert). Dazu `spiel/tests/playthrough.json`: der Weg durch das ganze Spiel, den die Plattform nach jedem Hochladen im Browser nachspielt, mit einer Marke `{ "scene": "<szene>" }` je Szene (dort hält sie den Spielstand für den Szenensprung im KI-Studio fest). |
| `pruefung/` mit Prüfskripten | `spiele/<id>/pruefung/`, außerhalb des Pakets. |
| Interner Testlink (Artifact mit `sample`) | Die hochgeladene, **unveröffentlichte** Version: Vorschau auf der Verwaltungsseite des Spiels (`manageUrl`). Nur Mitglieder des Arbeitsbereichs öffnen sie; KI-Figuren antworten dort echt (auf das KI-Budget des Mitglieds). Jede Runde ist eine neue Version. Für Agenten ohne Anmeldung: lokale Vorschau. |
| Freigabe 3 → ausliefern | Nach Freigabe 3 veröffentlicht der Hauptagent die geprüfte Version mit `publish_version` (Skill `publish-game`). Darf die Verbindung nicht veröffentlichen, gibt er dem Team die `manageUrl`. |
| Bühne 1280 × 960 | `manifest.json` `"aspect": "4:3"`. Die Bühne bleibt 1280 × 960 Punkte und wird in den Rahmen skaliert; Mindestmaße wie bisher. |
| Wettbewerbsspiel | `game.context.mode === 'competition'`. Keine KI-Figuren, keine Lösungsstufe (wie bisher). |
| Vorschaubild | `spiel/assets/poster.webp`, 1200 × 900, ohne Lösung; `poster` in `manifest.json`. Das Team wählt Spiele daran aus. |
| Katalogangaben | `spiel/meta.json` (Titel, Beschreibung, Fach, Klassen, Spielzeit). |

## Hilfen auf der Plattform

- Jede Stufe eines Rätsels ist ein Eintrag in `hints` (Reihenfolge = Stufe, höchstens 20, Text
  höchstens 2000 Zeichen). Die Lösungsstufe ist der letzte Eintrag; `puzzles.json` wird nie
  ausgeliefert, der Text mit der Lösung liegt also nicht offen im Spiel.
- **Auslöser:** nach Zeit `afterSeconds` (zählt nur aktive Spielzeit an diesem Rätsel, hält
  also an, wenn das Spiel nicht sichtbar ist), nach Fehlversuchen `afterWrongAttempts`, beides
  zusammen = was zuerst eintritt. Ohne Schwelle ist eine Stufe frei, sobald die vorige frei ist.
  `autoShow` nie setzen: Freigegeben heißt bereit, gezeigt wird erst auf Frage.
- **Aktuelles Rätsel:** Ein Rätsel gibt nichts frei, bevor es gestartet ist. Das Spiel ruft
  `game.puzzle.start(id)` genau dann, wenn das Rätsel nach dem Hilfen-Skill aktuell wird, und
  `game.puzzle.hints(id)` nur für aktuelle Rätsel (der Aufruf startet es ebenfalls).
- **Zeigen:** Fragt das Team (Hilfe-Knopf, helfende Figur, ohne Netz „Hilfe zeigen“), holt das
  Spiel die freigegebenen Stufen mit `game.puzzle.hints(id)` und zeigt die nächste mit
  `game.puzzle.showHint(id)` (das zählt sie als gezeigt). Eine Benachrichtigung gibt es nicht:
  Hilfen in der Welt, die nach Zeit von selbst kommen, fragt das Spiel mit `hints(id)` ab
  (etwa alle 5 s, solange das Rätsel aktuell ist).
- **Träger:** Die Plattform kennt nur den Text je Stufe. Wer ihn sagt oder zeigt (Figur,
  Gegenstand in der Welt, Tipp-Knopf), legt das Spiel nach der Szenenliste fest. Eine Stufe
  ohne Worte (ein Zettel fällt) bekommt als Text den kurzen Satz, den „Hilfe zeigen“ ohne Netz
  zeigen soll.
- **KI-Figur:** Das Spiel gibt ihr die höchste freigegebene Stufe, die noch nicht gesagte
  Rückmeldung und den Spielzustand als `context` mit (höchstens 8 KB). Die Rollenbeschreibung
  steht zeichengleich als `instructions` in `characters.json`. Ohne Netz oder bei einem Fehler
  von `game.ai.chat` (`offline`, `budget`, `host-error`) öffnet das Fenster mit „Chat nicht
  verfügbar“ und „Hilfe zeigen“. Im lokalen Vorschau-Modus und im automatischen Durchspielen
  antwortet die KI mit einem festen Testsatz.
- **Rückmeldungen und Fehlmuster-Sätze** sind keine Stufen: Sie stehen in `texts/` (falsche
  Antworten sind kein Geheimnis). Das Spiel erkennt das Fehlmuster selbst an der Eingabe.

## Ausleseschutz auf der Plattform

Maßstab bleibt der Eintrag vom 01.11.2026: kein einfacher Weg an die Lösungen.
- **Antworten:** nur in `puzzles.json`. Der Spiel-Doktor und das Hochladen lehnen eine
  Text-Antwort in einer ausgelieferten Datei ab und warnen bei Zahlen.
- **Freischaltungen:** Inhalt hinter einem Rätsel mit genauer Antwort steht in dessen `unlock`.
  Ein **Sammelschloss** ist ein Rätsel mit einem Eingang je nötiger Lösung (`inputs`); das Spiel
  übergibt die gefundenen Antworten zusammen, `unlock` öffnet sich nur mit allen.
- **Hilfen:** Stufen eines Rätsels, das noch nicht gestartet ist, gibt die Plattform nicht
  heraus. Wer mit Entwicklerwerkzeugen ein späteres Rätsel startet, kann dessen freie Stufen
  lesen; das ist ein tiefer Angriff und nach dem Eintrag vom 01.11.2026 akzeptiert.
- **Dokumentierte Grenzen wie bisher:** Tor (Rätsel mit `solution.kind: "manual"`, gelöst
  durch `game.puzzle.report(id, true)` nach dem Urteil `ueberzeugt`), Handlungsrätsel
  (`manual`; was dahinter liegt, steht in `texts/`) und Rätsel mit Toleranz (kein `unlock`).
  `BERICHT.md` nennt sie mit den betroffenen Texten.

## Bilder, Ton und Videos: woher

In dieser Reihenfolge, je Bild oder Klang neu abgewogen:
1. **Bibliothek der Plattform** (kuratiert, für Spiele freigegeben): mit der MCP-Verbindung
   `exit-games` suchen und herunterladen (Skill `game-kit`, Abschnitt „Media“), nach
   `spiel/assets/` legen und in `spiel/meta.json` unter `libraryAssets` eintragen (Rückverweis,
   `game-kit/media.md`). Gut für Hintergründe, Gegenstände, Figuren und Stimmungsbilder in
   15 Zeichenstilen; Überblick nach Stil und Thema: `game-kit/library.md`. Klänge hat die
   Bibliothek noch nicht (Stand 07.12.2026).
2. **Externer Bild-, Ton- oder Videogenerator, wenn verbunden** (etwa fal.ai, Replicate oder
   ein anderer Anbieter als eigene MCP-Verbindung des Auftraggebers). Freiwillig: Fehlt er,
   läuft die Kette trotzdem. Bedingung wie bisher: gewerbliche Nutzung erlaubt, Bedingungen
   vor dem ersten Einsatz prüfen, Kosten schätzen.
3. **Selbst gezeichnet** (SVG) nur für Probeseiten und Platzhalter; im fertigen Spiel gilt
   „Nichts vom Programm gezeichnet außer Animationen“.

Was nicht verfügbar ist, meldest du dem Auftraggeber mit dem, was es kostet oder braucht.
Herkunft je Datei (Bibliothek mit Kennung, Modell mit Prompt und Link zu den Bedingungen) steht
im Bildprotokoll bzw. in `BERICHT.md`.

## Bitte bestätigen (Vorschläge von gradientzero)

1. **Neuer Stand, neues Spiel** (Eintrag 18.11.2026): Auf der Plattform behält ein Spiel nach
   einer neuen veröffentlichten Version Spielstand und Rätselfortschritt; die Spielenden sehen
   „neue Version“. Vorschlag: Die Regel gilt nur im Modus `preview` (Anspielrunden). Dort
   speichert das Spiel `game.context.versionId` im Stand und ruft beim Laden einmal
   `game.restart()`, wenn sie abweicht. In `play` übernimmt das Spiel den alten Stand
   (Migration über `game.context.gameVersion`), damit Klassen nicht mitten in der Stunde von
   vorn beginnen.
2. **Testlink nur für Mitglieder:** Die Vorschau einer unveröffentlichten Version öffnen nur
   angemeldete Mitglieder des Arbeitsbereichs. Wer im Team anspielen soll, braucht dort ein
   Konto.
3. **Protokoll für die Lehrkraft:** Die Statistik der Plattform ersetzt das eigene Protokoll;
   die Lehrkraft sieht sie in der Klassensitzung. Eigene Ereignisse nur für das, was die
   Plattform nicht zählt.
