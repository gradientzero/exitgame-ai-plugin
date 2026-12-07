---
name: make-game
description: "Start here for every exit game or escape game for the Exit-Game Editor: make a new game (any subject and age; quick in one session, or the full process with storyboard, interactions, graded hints, images, build, review and publish), change or fix an existing game, or rebuild an old editor game. Leads through all other skills of this plugin."
---

# Spiel machen: der Einstieg für jedes Spiel (Arbeitsfassung v0.5.0)

Stand 07.12.2026. v0.5.0 (gradientzero): Dieser Skill (vorher `escape-game-gesamt`) ist der eine Einstieg für alle Spiele: drei Wege (Ändern, Schnellweg, ganzer Weg), jedes Fach und Alter, Wahlen je Spiel mit den gemeinsamen Vorgaben als Standard; die Technik liegt im Skill `game-kit` (vorher `make-game`). Ältere Stände: v0.4.0 (gradientzero): Spiele sind Code-Spiele im Exit-Game Editor (neue Anlage PLATTFORM.md, geht in Technik vor); Ordner ohne `dist/` und `geheim.json`; Testlink = hochgeladene, unveröffentlichte Version; nach Freigabe 3 veröffentlichen (Skill `publish-game`); Sprache des Auftraggebers; Bilder und Klänge auch aus der Bibliothek der Plattform, externe Generatoren freiwillig. v0.3.7: Auftragsfragen einzeln nacheinander (Team). v0.3.7: Auftragsfragen einzeln nacheinander (Team). v0.3.6: Vorschauvideo als Schritt 1a direkt nach dem Storyboard, vor der Probeseite; Schritt 5 entfällt (Team). v0.3.5: Auftrag durchschaubar abfragen, „Lieber Gestalter, im Folgenden gehen wir 10 Punkte durch.“ (Team). v0.3.4: Intro-Video als Schritt 8b nach dem ersten Bau, mit Spielmusik (Team-Entscheidung 19.11.2026). v0.3.3: Skillprüfung 18.11.2026: Halte 1b, 7b und 8a unter „Wer entscheidet“, Intro-Frage auch beim Auftrag, Schritt 7b mit Verweis auf den Skill video-making und Musik erst nach dem Bau, `bedienung.json` vor den Bestätigungsbildern, in den Anspielrunden auch kein Verratstest und keine Regelprobe, Kurzprüfungen nur nach der Vollprüfung, alte Player-Skills nur als Archiv im Repo. v0.3.2: Schritt 7b Intro-Video, wenn gewünscht (Team-Entscheidung). v0.3.1: Anspielen in Runden ohne Zwischenprüfungen, erst danach die Vollprüfung (Team-Entscheidung 18.11.2026). v0.3: neuer Schritt 1b, Skill escape-game-interaktion (Handlungen Schritt für Schritt, Probeseite, Team spielt an). v0.2.7: Team-Entscheidungen 17.11.2026 zu Inventar, Notizbuch und Hilfsmitteln, klaren Handlungen in den Anlagen. v0.2.6: Grundregel „Keine Texteinblendungen“ in den Anlagen. v0.2.5: Team-Entscheidung „Lebendige Welt“ in den Anlagen. v0.2.4: Team-Entscheidungen 16.11.2026 zu Mathezeichen und sichtbarer Lösung in den Anlagen. v0.2.3: Schritt 8a, das Team spielt nach dem Bau kurz an, bevor die erste Vollprüfung läuft (Team-Entscheidung 16.11.2026). v0.2.2: Schritt 2 mit Regelprobe und vollem Verratstest nach der letzten Änderung, Team-Entscheidungen vom 16.11.2026 in den Anlagen. v0.2.1: Anlage PROJEKT.md, interner Testlink vom Bau, Namen der Prüfordner, Konverter ohne Reste des Players, Team-Entscheidungen vom 15.11.2026. v0.2: Zuständigkeit nach der Team-Entscheidung vom 01.11.2026 (das Storyboard gibt der Hauptagent frei), Begriff „Hauptagent“, Ordner `spiele/<id>/`, Schritt 0 für Nachbauten, Rücksprünge, ausgeschlossene alte Skills, Anlagen. Dieser Skill enthält keine eigenen Regeln für Inhalt, Bilder, Bau oder Prüfung, außer dem Ablauf von Schritt 7b (Intro-Video), für den es keinen eigenen Escape-Game-Skill gibt. Er legt sonst nur fest, welcher Skill wann läuft, was er übergibt und wer wo entscheidet. Die Regeln stehen in den einzelnen Skills; lies jeden, bevor du seinen Schritt startest.

## Start: welcher Weg?

Jedes Spiel beginnt hier, auch eine kleine Änderung. Frag, wenn es nicht klar ist, in einem Satz und mit Empfehlung:

| Weg | Wann | Ablauf |
|---|---|---|
| **Ändern** | Es gibt das Spiel schon (Ordner, ZIP oder Spiel auf der Plattform) | Abschnitt „Spiel ändern“ unten |
| **Schnellweg** | Neues Spiel in einer Sitzung, ohne Team und ohne Halte zum Anspielen; Standard, wenn niemand den ganzen Weg will | `schnellweg.md` in diesem Ordner |
| **Ganzer Weg** | Neues Spiel oder Nachbau mit Storyboard, Probeseite, Hilfen nach Zech, Bilder-Schritt, Bau, unabhängiger Prüfung und Freigaben; Standard für Spiele des Content-Teams | Abschnitte ab „Anlagen“ unten |

Für alle drei Wege gelten dieselben Regeln: die gemeinsamen Vorgaben (`anlagen/GEMEINSAME-VORGABEN.md`) und die Team-Entscheidungen (`anlagen/ENTSCHEIDUNGEN.md`), abweichend nur nach den Wahlen unten. Die Technik (Format, SDK, Vorlage, Spiel-Doktor, Vorschau, Bibliothek) steht im Skill `game-kit`, Hochladen und Veröffentlichen im Skill `publish-game`.

**Jedes Fach, jedes Alter.** Die Skills sind für Mathe/MINT in der Sekundarstufe I entstanden; sie gelten für jedes Fach und Alter. Regeln, die nur für Mathematik gelten (Mathe-Tabelle, Mathezeichen, Mathe-Figuren wie Kreide, Nachrechnen per Code), gelten in anderen Fächern sinngemäß: Fachinhalte kommen aus Daten und werden fachlich geprüft. Lerngruppe, Spielzeit und Balance fragt Schritt 0 des Storyboards; bei Spielen ohne Schulbezug entfällt die Balance.

**Ohne Team.** Wo ein Skill „das Team“ entscheiden oder anspielen lässt und es kein Content-Team gibt, macht das der Auftraggeber; auf dem Schnellweg entfallen die Halte zum Anspielen (`schnellweg.md`).

### Wahlen je Spiel
Die gemeinsamen Vorgaben sind der Standard. Wo sie mit anderen Wünschen in Konflikt kommen, darf der Auftraggeber für sein Spiel abweichen. Frag die Wahlen auf dem ganzen Weg in Schritt 0 des Storyboards (Frage 7), auf dem Schnellweg beim Auftrag; schreib das Ergebnis ins Storyboard bzw. in `GAME.md`. Ohne Antwort gilt der Standard.

| Wahl | Standard (gemeinsame Vorgaben) | Abweichung |
|---|---|---|
| **Erzähltexte** | keine eingeblendeten Texte (Inhalt 10): Was passiert, zeigt die Welt; Sätze sagen nur Figuren | kurze Sätze eines Erzählers, etwa beim Betreten eines Raums oder nach einem Fehlversuch („Der Trank wird trüb. Zu viel Kraut?“); nie mehr Hinweis, als die Hilfen geben |
| **Hilfen** | gestuft nach Zech (Skill `escape-game-hilfen`): Fachrätsel 5 Stufen, Knobeleien 3; ob die letzte Stufe die Lösung zeigt, fragt Schritt 0 | 2–3 kurze Hilfen je Rätsel im Tipp-Knopf, letzte Stufe vor der Lösung |
| **Gezeichneter Stil** | alles im Bild ist ein Bild aus der Bibliothek der Plattform oder einem Generator; das Programm zeichnet nur Effekte, Texte und Fachfiguren | das ganze Spiel in einem einheitlichen, selbst gemachten Stil (SVG, Canvas, Web Audio). Erlaubt, aber erst nach den anderen Quellen: Ist die Plattform verbunden, schlag zuerst die Bibliothek vor (ohne Verbindung sag, dass sie mit der Verbindung nutzbar wäre, Skill `publish-game`, „Connect“). Ohne Bibliothek und ohne Generator ist das der Standard, damit das Spiel trotzdem gut aussieht (`game-kit/look-and-feel.md`, „Drawing your own“) |

Was nicht wählbar ist: Mindestgrößen, Lösungen nur in `puzzles.json`, keine Sackgassen, nicht durch Raten lösbar, keine Texte in Bildern, nichts leuchtet oder bewegt sich von selbst auf Rätseln und Klickflächen.

### Spiel ändern
1. Hol das Spiel: Ordner, angehängte ZIP oder von der Plattform (Skill `publish-game`). Lies `GAME.md` und `AGENTS.md`; gibt es `STAND.md` und `storyboard/`, ist es ein Spiel vom ganzen Weg.
2. **Spiel vom ganzen Weg:** Die Änderung geht an den Schritt, der sie betrifft (Storyboard, Szenenliste, Bilder oder Bau), wie bei Änderungswünschen unter „Rücksprünge“; danach die späteren Schritte für die betroffenen Teile und eine Kurzprüfung der geänderten Punkte.
3. **Anderes Spiel:** Ändere es nach den Regeln oben und den Wahlen in `GAME.md` (fehlen sie, gilt der Standard), mit dem Werkzeug aus `game-kit`. Eine Änderung, die Lösen leichter oder schwerer macht, sagst du dem Auftraggeber vorher.
4. Spiel-Doktor ohne Fehler, Vorschau, `tests/playthrough.json` auf dem Stand, Bildschirmfotos der geänderten Szenen ansehen; dann hochladen (Skill `publish-game`).

## Anlagen
- `anlagen/GEMEINSAME-VORGABEN.md`: Vorgaben für alle Spiele und Vorlage des Stilleitfadens.
- `anlagen/ENTSCHEIDUNGEN.md`: Team-Entscheidungen. Neuere Einträge gehen älteren vor, alle gehen den gemeinsamen Vorgaben vor.
- `anlagen/PROJEKT.md`: projektgebundene Angaben (etwa der Auftragssatz für das Bildwerkzeug); keine Regeln für Spiele.
- `anlagen/PLATTFORM.md`: wie ein Spiel als Code-Spiel auf die Plattform kommt (Paket, Hilfen, Ausleseschutz, Testlink, Veröffentlichen, woher Bilder und Klänge kommen). Geht in allen technischen Fragen den anderen Anlagen und den Skills vor.
- Technische Skills dieses Plugins: `game-kit` (Format, SDK, Vorlage, Spiel-Doktor, Vorschau, Bibliothek) und `publish-game` (Hochladen, Veröffentlichen).
- `skripte/convert_exitgame.py`: Konverter für Nachbauten (Schritt 0).

Die anderen Escape-Game-Skills verweisen darauf als „Anlage des Skills make-game“ (früher escape-game-gesamt). Gib die Anlagen jedem Agenten mit, der einen Schritt macht.

**Sprache:** Die Skills sind deutsch. Sprich mit dem Auftraggeber in seiner Sprache, auch bei den Fragen aus Schritt 0 und auf den Seiten fürs Team (PLATTFORM.md, „Sprache“).

## Hauptagent
Der Hauptagent bist du, wenn du diesen Skill ausführst. Wo ein anderer Skill „der Hauptagent“ sagt, bist du gemeint.
- Du steuerst die Kette und entscheidest alles, was nur dieses Spiel betrifft.
- Du startest je Schritt einen eigenen Agenten, mindestens für Bilder, Bau und jede Prüfung. Storyboard, Hilfen und Szenenliste darfst du selbst schreiben; ihre Prüfungen machen frische Agenten.
- Du baust und prüfst nie selbst.

**Archiv, nicht verwenden:** `escape-game-bau` (alter Bau für den Player aus .exitgame), `escape-game-bau-neu` und `escape-game-player-pruefung` gehören zum aufgegebenen Player-Weg. Sie liegen nur noch als Archiv im Repo, nicht im Plugin (Team-Entscheidung 18.11.2026); Spiele baut escape-game-bau-frei, prüft escape-game-spielpruefung. `exit-game-pruefung` und `exit-game-kurzpruefung` gelten nur für alte Spiele im Exit Game Editor, nie für diese Spiele.

## Auftrag aufnehmen
- Kläre mit dem **Auftraggeber** (der Person, die das Spiel bestellt) alle Fragen aus Schritt 0 des Skills escape-game-storyboard, bei Nachbauten nur die dort für Nachbauten genannten: einzeln nacheinander, eine Frage pro Nachricht, angekündigt mit „Lieber Gestalter, im Folgenden stelle ich dir 10 Fragen.“ (beim Nachbau 4), jede mit Nummer, Erklärung in Alltagssprache, Möglichkeiten und Standard, am Ende eine kurze Zusammenfassung (Team-Entscheidungen 19.11.2026). Dazu gehören Spielart (regulär oder Wettbewerb), ob die letzte Hilfestufe die Lösung zeigt und ob das Spiel ein Intro-Video bekommt (beides wird immer gefragt, auch beim Nachbau), Vorschauvideo und Mitsprache.
- **Nachbau:** die Exportdatei (.exitgame) des alten Spiels und welcher Teil (ganzes Spiel oder Kapitel).
- Lege `spiele/<id>/` an (unten), mache es zum git-Repository und lege `STAND.md` an. Prüfe, ob die MCP-Verbindung `exit-games` steht (Skill `publish-game`, „Connect“) und ob ein Bild-, Ton- oder Videogenerator verbunden ist; schreib beides in `STAND.md`. Fehlt die Verbindung zur Plattform, bitte den Auftraggeber, sie einzurichten (Testlink und Bibliothek brauchen sie); fehlt ein Generator, geht es ohne (PLATTFORM.md, „Bilder, Ton und Videos: woher“).

## Ordner eines Spiels
`spiele/<id>/` ist die git-Wurzel des Spiels. Alle Pfade in den Escape-Game-Skills sind relativ dazu.

| Ordner / Datei | Inhalt | Schritt |
|---|---|---|
| `original/`, `paket/` | nur Nachbau: Ausgabe des Konverters (`original/`: Texte, Lösungen, Szenen, KI-Figuren; `paket/`: Bilder, `layout.json`, `assets/manifest.json`) | 0 |
| `storyboard/` | Storyboard, Hilfedatei, Prüfskript, bei Nachbau Mathe-Tabelle und Änderungsseite; `INTERAKTION.md` und `probeseite/` | 1–3 |
| `szenenliste/` | Szenenliste (JSON), Erzeuger- und Abgleichskript, Übergabenotiz | 4 |
| `bilder/` | `probebilder/`, `roh/`, `skripte/`, `pruefung/`, `fertig/` (WebP fürs Spiel), `flaechen.json`, `bildprotokoll.md` | 6–7 |
| `spiel/` | das Code-Spiel (Paket nach Skill `game-kit`), darin `bedienung.json`, `manifest.json`, `meta.json`, `puzzles.json`, `characters.json`, `texts/`, `src/logik.js`, `assets/`, `tests/` | 8 |
| `pruefung/` | Prüfskripte des Baus und `BEFEHLE.md` (gehört dem Bau) | 8 |
| `BERICHT.md`, bei Bedarf `package.json` und `package-lock.json` der Prüfskripte | vom Bau | 8 |
| `spielpruefung/` | dauerhafte Ablage der Prüfberichte, je Prüfung `<id>-<JJJJ-MM-DD>/` (Kurzprüfung `<id>-<JJJJ-MM-DD>-kurz/`; weitere am selben Tag mit `-2`, `-3`) | 9–10 |
| `STAND.md` | Stand (unten) | alle |

## Ablauf
| Schritt | Skill | Ergebnis | Halt |
|---|---|---|---|
| 0 | nur Nachbau: Export umwandeln mit `skripte/convert_exitgame.py` | `original/`, `paket/` | – |
| 1 | escape-game-storyboard, Schritte 0–5 (Nachbau: N1–N4, Prüfungen beim Nachbau) | Storyboard; bei Nachbau Mathe-Tabelle mit Fehlerliste (Freigabe 1 durch dich) | optional, je nach Mitsprache: Auftraggeber wählt die Idee (Schritt 2), gibt die Spielkarte frei (Schritt 3) |
| 1a | escape-game-vorschauvideo, nur wenn der Auftraggeber es will: aus dem Storyboard, vor der Probeseite | gezeichnetes, vertontes Vorschauvideo; Hänger gehen ins Storyboard zurück | Auftraggeber sieht das Video an (Stiltest-Frame und Video); bei Mitsprache „Durchlauf“ entscheidest du |
| 1b | escape-game-interaktion | `storyboard/INTERAKTION.md` (jede Handlung Schritt für Schritt mit Sonderfällen), geprüft von einem frischen Agenten; Probeseite mit allen Handlungen, erst durchspielbar ans Team (Team-Entscheidungen 17.11.2026) | **Team spielt die Probeseite an**, nachbessern in Runden (weiter, wenn es zufrieden ist, auch mit „passt so“) |
| 2 | escape-game-hilfen | Abschnitt Hilfen im Storyboard, Rollenbeschreibungen (Prompts) der KI-Figuren; Regelprobe und voller Verratstest nach der letzten Änderung (Hilfen-Skill Abschnitt 6) | – |
| 3 | escape-game-storyboard, Schritt 6 (Nachbau: dazu N5) | Widerspruchsprüfung, Freigabeseite bzw. Änderungsseite | **Hauptagent gibt das Storyboard frei** (Freigabe 2; bei Nachbau samt Fehlern des Originals); optional zusätzlich der Auftraggeber bei Mitsprache „Begleitet“ |
| 4 | escape-game-szenenliste | Szenenliste mit Abgleich und Hängeprüfung | – |
| 5 | entfällt: Das Vorschauvideo ist seit 19.11.2026 Schritt 1a (Team-Entscheidung) | – | – |
| 6 | escape-game-bilder, Probebilder | 2–3 Stilrichtungen (neues Spiel) bzw. Stil nach dem Original (Nachbau) | **Team wählt den Stil** (nur neue Spiele; bei Nachbau wählst du) |
| 7 | escape-game-bilder | alle Bilder in `bilder/fertig/`, Figuren, `bilder/flaechen.json` | – |
| 8 | escape-game-bau-frei | Code-Spiel in `spiel/`, Spiel-Doktor ohne Fehler, Prüfskripte, `BERICHT.md`, hochgeladene, unveröffentlichte Version als interner Testlink | – |
| 8b | Intro-Video (nur wenn in Schritt 0 des Storyboard-Skills gewünscht), nach der ersten Abgabe des Baus und vor dem ersten Anspielen: Machart nach dem Ablauf „Schritt 8b“ unten und dem Skill `anthropic-skills:video-making`; Plan im Abschnitt „Start“ des Storyboards, Texte aus `intro` der Szenenliste | `bilder/fertig/intro.mp4` (4:3, unter 12 MB) mit der Spielmusik aus dem Bau, `intro_poster.webp`, `intro.de.vtt`; der Bau baut es danach ein | **Team sieht das Video an**, bevor es eingebaut wird |
| 8a | Anspielen in Runden: das Team spielt das ganze Spiel über den internen Testlink, du sammelst, der Bau baut gebündelt um, bis das Team zufrieden ist; keine Prüfungen dazwischen | Funde des Teams und deine Zuordnung in `STAND.md`, je Runde ein neuer Stand des Testlinks | **Team spielt an**, bis es zufrieden ist (weiter auch mit „passt so“) |
| 9 | escape-game-spielpruefung: finale Vollprüfung mit Testlink und Video, erst wenn das Team beim Anspielen zufrieden ist | Teambericht, Korrekturliste, Testlink, Video (höchstens 5 Minuten, mit Sprecher) | – (bei „nicht bereit“ siehe Rücksprünge) |
| 10 | Freigabe 3: das Team sieht Teambericht, Testlink und Video der bestandenen Vollprüfung | – | **Team gibt das Spiel frei** (Freigabe 3) |
| 11 | Veröffentlichen (Skill `publish-game`, Schritt 6): genau die geprüfte Version (`versionId` aus dem Teambericht) | veröffentlichte Version, `playUrl` in `STAND.md` | – (darf die Verbindung nicht veröffentlichen: `manageUrl` ans Team) |

- **Schritt 0:** `python3 convert_exitgame.py <export>.exitgame spiele/<id>/`. `original/funktionen.md` dient nur als Liste der Editor-Funktionen des Originals (Skill escape-game-storyboard, „Eingang“).
- Vor den Bestätigungsbildern in Schritt 6 (bei Nachbauten vor den Probebildern) liefert der Bau `spiel/bedienung.json` (Bedienleiste), damit die Bilder diese Flächen freihalten. Logik und Prüfskripte darf der Bau schon während Schritt 7 bauen; die Darstellung wartet auf die Bilder.
- **Schritt 8b, Intro-Video** (Ablauf hier; Handwerk für Schnitt, Ton und Ausgabe im Skill `anthropic-skills:video-making`, vor dem Start lesen): Ein eigener Agent macht das Video aus dem Abschnitt „Start“ des Storyboards und `intro` der Szenenliste. Startbilder aus den fertigen Spielbildern ableiten (gleiche Figuren, gleiches Licht), mehrere Bild-zu-Video-Modelle mit derselben Probeszene vergleichen und das beste nehmen (nur kommerziell nutzbare Modelle), sprechende Figuren lippensynchron, Erzählstimme und Figurenstimmen per Text-zu-Sprache (ebenfalls gewerblich nutzbar), Untertitel als WebVTT mit Sprecherangabe, Wortlaut aus `intro.einstellungen[].text`; jede Einstellung an Einzelbildern prüfen (keine Schrift, keine verformten Figuren). Erfahrung Gegentrank: Kling 4 mit Start- und Endbild, etwa 11 € für 48 s. Ist kein Video- oder Sprachgenerator verbunden, gibt es kein Intro-Video: du sagst es dem Auftraggeber schon bei der Frage in Schritt 0, und der Bau baut den Start ohne Video. Das Video gehört zu den Spieldateien und wird vorgeladen. Im Testlink werden `.vtt`-Dateien mit contentType `text/plain` veröffentlicht.
  - **Reihenfolge** (Team-Entscheidung 19.11.2026): Das Intro entsteht erst nach der ersten Abgabe des Baus, weil dann die Spielmusik und der Startablauf schon da sind; es nimmt die Spielmusik aus `spiel/assets` gleich mit. Der Bau baut bei der ersten Abgabe einen Start mit Platzhalter („Spiel beginnen“ führt direkt in den ersten Raum) und setzt das Intro nach dem Ansehen durch das Team ein, vor dem ersten Anspielen. Ändert das Team beim Anspielen die Musik, wird die Tonspur des Intros neu gemischt (Stimmen und Geräusche liegen dafür getrennt in `bilder/fertig/`).
  - **Prüfung:** Bevor das Team das Video ansieht, prüft ein frischer Agent Länge (40–60 s), Größe (unter 12 MB), Einzelbilder je Einstellung und die Untertitel gegen `intro` der Szenenliste. 
- **Schritt 8a:** Das ist kein Test. Das Team sagt formlos, was ihm auffällt (Spaß, Geschichte, was stört, auch Fehler). Gib ihm den internen Testlink mit dem Hinweis nach „Links an das Team“. Es geht in Runden: Das Team schickt seine Funde, wann immer sie ihm auffallen; du sammelst sie in `STAND.md`, ordnest jeden zu wie Änderungswünsche bei Freigabe 3 (unten) und gibst sie gebündelt an Bau und Bilder, sobald das Team die Runde abschließt. Der Bau baut um, du aktualisierst den Testlink, das Team spielt weiter. Zwischen den Runden laufen keine Prüfungen: keine Kurzprüfung, keine Prüf-Agenten, auch kein Verratstest und keine Regelprobe, wenn sich Hilfen oder die Rolle einer KI-Figur ändern; im Bau nur der Start-Check (Skill escape-game-bau-frei, „Anspielrunden“). Ändert ein Fund Storyboard oder Hilfen, schreibst du die Änderung ein, und das Erzeugerskript macht die Szenenliste neu; geprüft wird alles einmal am Ende in der finalen Vollprüfung (Team-Entscheidung 18.11.2026, „Nichts dazwischen heißt nichts dazwischen“). Nur was das Team am Weiterspielen hindert, behebst du sofort einzeln. Schritt 9 startet, wenn das Team sagt, es ist zufrieden.
- Jede Prüfung macht ein frischer Agent, der den geprüften Schritt nicht gemacht hat. Wer baut, prüft nie „unabhängig“ sich selbst.
- Ein Befund geht an den Schritt, der ihn verursacht hat (Storyboard, Szenenliste, Bilder oder Bau). Danach laufen alle späteren Schritte, die davon abhängen, für die betroffenen Teile erneut; in den Anspielrunden (8a) ohne ihre Prüfungen (oben).

**Rücksprünge**
- **Vollprüfung „nicht bereit“:** Befunde an ihre Schritte, gebündelt eingebaut, danach Kurzprüfung(en) nur für die behobenen Punkte (Team-Entscheidung 18.11.2026), dann erneut eine Vollprüfung mit Testlink und Video (Skill escape-game-spielpruefung).
- **Änderungswünsche des Teams bei Freigabe 3:** Du ordnest jeden Wunsch zu. Betrifft er nur dieses Spiel, legst du ihn im Storyboard fest (Schritt 3). Gilt er für alle Spiele, wird er eine Team-Entscheidung (ENTSCHEIDUNGEN.md). Dann ab dem betroffenen Schritt neu, Kurzprüfung nur für die geänderten Punkte, Vollprüfung und erneut Freigabe 3.

## Wer entscheidet
- **Team** entscheidet nur: was für alle Spiele gilt (gemeinsame Vorgaben, neue spielübergreifende Regeln, Prüfmaßstäbe), die Stilwahl der Probebilder bei neuen Spielen und Freigabe 3. An drei weiteren Halten gibt das Team Eindrücke: Es spielt die Probeseite an (Schritt 1b), sieht das Intro-Video an (Schritt 8b, nach dem ersten Bau) und spielt das gebaute Spiel in Runden an (Schritt 8a). Die Kette geht dort weiter, wenn es zufrieden ist (auch mit „passt so“); was aus seinen Eindrücken folgt, entscheidest du wie bei Änderungswünschen. Fragen an das Team sammelst du und stellst sie gebündelt, in Alltagssprache, mit deiner Empfehlung.
- **Auftraggeber:** die Antworten aus Schritt 0 des Storyboard-Skills; mit der Mitsprache, die er wählt, die optionalen Halte (Ideenwahl, Spielkarte, Storyboard).
- **Hauptagent:** alles, was nur dieses Spiel betrifft, auch die Freigabe des Storyboards (Freigabe 2), bei Nachbauten Mathe-Tabelle (Freigabe 1) und Fehler des Originals, Punkte unter `offen` und Befunde, die laut Skill bei dir landen. Jede Entscheidung mit Grund in `STAND.md`. Erfinde dabei keinen Inhalt: Was das Storyboard nicht hergibt, wird eine Frage, keine Annahme.
- **Skills** ändert nur der Hauptagent, mit Eintrag im Eingriffsprotokoll (`EINGRIFFSPROTOKOLL.md` im Ordner der Skills; fehlt es, legst du es dort an). Neue spielübergreifende Regeln und Prüfmaßstäbe beschließt das Team.

## Wenn ein Skill etwas nicht regelt
Anhalten, die Stelle melden (welcher Skill, welcher Schritt, was fehlt, dein Vorschlag), in `STAND.md` unter „Offen“ eintragen. Betrifft es nur dieses Spiel, entscheidest du; gilt es für alle Spiele, fragst du das Team. Weiter erst mit einer Antwort. Wird der Skill daraufhin geändert, gilt die neue Fassung ab dem betroffenen Schritt.

## Links an das Team
Bevor das Team einen Link oder ein Zwischenergebnis ansieht, sagst du dazu, was dort noch vorläufig ist (fehlende Bilder, Platzhalter, noch nicht gebaute Teile), damit es nicht Dinge bewertet, die ohnehin noch kommen. Sag auch, was es zum Bedienen wissen muss (etwa: Ton startet nach dem ersten Tippen). Der Testlink ist die Vorschau der hochgeladenen Version auf der Verwaltungsseite (`manageUrl`): Öffnen geht nur mit einem Konto im Arbeitsbereich des Spiels; die KI-Figuren kosten dort das KI-Budget dessen, der spielt; nichts wird gespeichert oder gezählt.

## STAND.md
Je Spiel eine Datei, immer aktuell, so dass jemand nach einer Pause oder eine andere KI dort weitermachen kann:
- **Stand:** zuletzt fertiger Schritt, laufender Schritt, Version bzw. Commit der Ergebnisse
- **Halte:** Datum und Ergebnis jeder Entscheidung von Team, Auftraggeber und dir an einem Halt
- **Entschieden:** eigene Entscheidungen mit Grund (eine Zeile je Punkt)
- **Offen:** Lücken, Fragen ans Team, offene Befunde mit Empfänger
- **Dateien:** Abweichungen von der Ordnerliste oben, `gameId`, Testlink (`manageUrl`, `versionId` je Runde), nach Schritt 11 `playUrl`, letzte Prüfberichte
- **Zeiten:** Dauer je Schritt (für den Vergleich zwischen Spielen)
