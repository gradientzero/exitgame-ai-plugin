---
name: "escape-game-spielpruefung"
description: "Prüft ein frei programmiertes Mathe-/MINT-Escape-Game (Code-Spiel im Exit-Game Editor) (Sek I, iPad, Browser) unabhängig vom Bau gegen Storyboard, Szenenliste, gemeinsame Vorgaben und Team-Entscheidungen, mit frischen Prüf-Agenten je Rolle, Kurzprüfung nach Korrekturen einer Vollprüfung, Prüfbericht für Team und Bau sowie Testlink und Video für Freigabe 3."
---

# Spielprüfung für frei programmierte Escape-Games (Arbeitsfassung v0.5.0)

Stand 03.12.2026. v0.5.0 (gradientzero): Code-Spiele im Exit-Game Editor (Absatz „Plattform“ unten, Anlage PLATTFORM.md): kein Build, keine Prüfsummen, Spiel-Doktor und Vorschau als Werkzeuge, Testlink = unveröffentlichte Version. v0.4.12: v0.4.12: R3 prüft bei MINT Experimente in der Durchführung, R10 die Pauschal-Abkürzung (Team-Entscheidungen 20.11.2026). **v0.4.11, Skillprüfung 18.11.2026:** helfende Figur ohne Angebot, Fenster leer, ohne Netz erst „Hilfe zeigen“; neue Prüfpunkte (Hilfefigur schweigt ungefragt, „Neu starten“, Abschluss mit Zeit, neuer Stand, Startablauf mit Intro, Grundsätze der Handlungen, Einheitlichkeit in R7); R4 mit `INTERAKTION.md` ohne Lösungen; Grenze „Handlungsrätsel“; R4 in der Kurzprüfung bei geänderten Handlungen. **v0.4.10:** Die erste Prüfung ist die finale Vollprüfung mit Testlink und Video, erst wenn das Team beim Anspielen zufrieden ist; in den Anspielrunden keine Kurzprüfungen (Team-Entscheidung 18.11.2026). **v0.4.9:** R4 spielt jede Handlung gegen `storyboard/INTERAKTION.md` durch. Ältere Stände: `CHANGELOG.md`.

Anhänge im selben Ordner:
- `anhang-rollen.md`: Auftrag, Maßstab und Auszug je Rolle, wörtlich mitzugeben.
- `anhang-werkzeuge.md`: Arbeitsordner und Stand, Befehle, eigene Skripte, Messungen, Testlink, Video, frische Agenten über die Kommandozeile.
- `anhang-berichte.md`: Vorlagen für Teambericht, Korrekturliste, Kurzprüfung und Rollenberichte.

Die gespeicherten Skills `exit-game-pruefung` und `exit-game-kurzpruefung` gelten für alte Editor-Spiele. Nie für diese Spiele verwenden (Entscheidung 01.11.2026).

**Plattform** (gradientzero, 03.12.2026; Anlage PLATTFORM.md des Skills escape-game-gesamt): Spiele sind Code-Spiele im Exit-Game Editor; es gibt keinen Build. In diesem Skill und seinen Anhängen heißt **`dist/`** (Spielfassung): die Dateien von `spiel/`, die die Plattform ausliefert, also alle außer `puzzles.json`, `characters.json`, `meta.json`, `tests/` und `*.md`, als Kopie in `<W>/dist/` (`anhang-werkzeuge.md` §1). **`dist-test/`** (Testfassung): `spiel/` in der lokalen Vorschau (`preview.mjs` des Skills `make-game`, Modus `preview`, mit `window.__spiel`). Prüfsummen, Salz und `geheim.json` gibt es nicht: Lösungen stehen nur in `spiel/puzzles.json`, die Plattform prüft sie; Inhalte hinter einer Freischaltung stehen im `unlock` des Rätsels. Rollenbeschreibungen stehen in `spiel/characters.json`. Der **Stand** ist der Commit plus die `versionId` der hochgeladenen Version; der **Testlink** ist deren Vorschau auf der Verwaltungsseite (`manageUrl`). Wo ein Anhang noch `bau-kennung.json`, `config.json`, `kiServer` oder `ki/rollen.json` nennt, gilt PLATTFORM.md.

## Zweck und Stelle in der Kette

Kette: Storyboard → Interaktion (Probeseite) → Hilfen → Szenenliste → Bilder und Bau → Anspielen in Runden → **Spielprüfung** → Freigabe 3 durch das Team (ganze Kette: Skill escape-game-gesamt).

Das Team programmiert und testet nicht selbst. Agenten bauen, Agenten prüfen. Das Team sieht am Ende nur drei Dinge: den Prüfbericht, einen Testlink und ein vertontes Video von höchstens 5 Minuten, das es einmal ansieht. Diese Prüfung muss also so gründlich sein, dass das Team sich darauf verlassen kann.

Du leitest die Prüfung (Prüfleiter). Du hast das Spiel nicht gebaut. Bist du der Agent, der gebaut hat, brich ab und melde das dem Hauptagenten. Du verteilst die Rollen an frische Agenten, führst die Befunde zusammen und schreibst die Berichte. Du entscheidest nichts am Inhalt.

## Maßstab

Gemessen wird nur hieran, in dieser Rangfolge:
1. **Storyboard** des Spiels (mit Abschnitt Hilfen, Stilleitfaden, „Bildschirme und Bilder“, „Festlegungen für den Bau“). Es ist maßgeblich.
2. **Szenenliste** (JSON). Sie bildet das Storyboard maschinenlesbar ab. Widerspricht sie dem Storyboard, gilt das Storyboard; der Widerspruch ist ein eigener Befund für den Storyboard-Weg.
3. **Team-Entscheidungen** (ENTSCHEIDUNGEN.md, Anlage des Skills escape-game-gesamt). Spätere Einträge gehen früheren vor. Sie gehen auch den gemeinsamen Vorgaben vor.
4. **Gemeinsame Vorgaben** (GEMEINSAME-VORGABEN.md, Anlage des Skills escape-game-gesamt; gelten für alle Spiele).
5. **Bau-Skill** `escape-game-bau-frei`: Abschnitte „Testhilfe“, „Aufbau des Codes“ und „Grundregeln“. Die Mindestmaße in Bühnenpunkten stehen nur dort.

Jede Rolle misst nur an dem Teil des Maßstabs, den ihr Auszug enthält. Was das ist, steht bei jeder Rolle in `anhang-rollen.md` (Zeile „Maßstab“).

**Nicht Maßstab** sind:
- das Original eines alten Editor-Spiels. Bei Nachbauten steckt es schon im Storyboard (Kennzeichen je Element, Mathe-Tabelle, Änderungsseite). Du gleichst keine Editor-Regeln ab. Ein Text mit `quelle: original` muss so im Spiel stehen, wie ihn die Szenenliste nennt.
- der Bericht des Baus (`BERICHT.md`) und alles, was der Bau für sinnvoll hielt.

**KI-Figuren:** Die Rollenbeschreibung (im Hilfen-Skill „Prompt“) ist zeichengleich mit der Szenenliste (`ki_figuren[].prompt`) und steht nur in `spiel/characters.json`, das die Plattform nie ausliefert. Ohne Netz öffnet das Gesprächsfenster mit „Chat nicht verfügbar“ und einem Knopf „Hilfe zeigen“, sonst leer; erst „Hilfe zeigen“ zeigt die freigegebenen Stufen als festen Text (Rückmeldung zum letzten Fehlversuch zuerst), eine Hilfe auf Wunsch erst nach ihrem eigenen Antippen. Erscheint ein Stufentext ohne dieses Antippen, ist das ein Befund „hoch“. Die KI gilt in regulären Spielen als immer verfügbar (Entscheidung 31.10.2026). Einen festen Ersatzdialog ohne KI verlangst du nicht. Wettbewerbsspiele haben keine KI-Figuren (Entscheidung 01.11.2026).

**Lösungsstufe:** Ihr Text enthält die Lösung. Ist er lesbar, sobald sein Rätsel offen ist, ist das eine bewusste, dokumentierte Grenze und kein Befund (Team-Entscheidung 15.11.2026). Hinter einer geschlossenen Freischaltung bleibt er ein Befund wie jede Lösung. Im Wettbewerb gibt es keine Lösungsstufe.

**Helfende Figur** (Team-Entscheidungen 18.11.2026; gemeinsame Vorgaben, Bedienung 12): Eine Figur oder ein Symbol, das nur zum Helfen da ist, spricht nie ungefragt: kein Satz beim Betreten, am Anfang oder nach Zeit, kein Angebot, kein Leuchten, keine Rückmeldung nach einem Fehlversuch, kein Satz beim Antippen eines Dings oder bei einer Sperre. Ihr Fenster öffnet leer; sie antwortet erst auf eine Frage (ohne Netz auf „Hilfe zeigen“), die noch nicht gesagte Rückmeldung zuerst. Figuren mit tragender Rolle in der Geschichte dürfen von sich aus sprechen, wo die Szenenliste es sagt. Prüfpunkte: R4, R5, R6, R9.

**Handlungsrätsel:** Was ein Rätsel ohne Antwort (gelöst durch Handeln) freischaltet, schützt der Schlüssel des letzten Rätsels davor; ab dort ist es auslesbar, auch eine Lösungsstufe dahinter. Das ist eine dokumentierte Grenze und kein Befund (Team-Entscheidung 16.11.2026; Bau-Skill, „Ausleseschutz“).

**Tor:** Ein Tor ist in der Szenenliste ein Rätsel mit `ki_figur`, gelöst durch `ki_urteil` (`ueberzeugt`) oder die feste Handlung aus `regeln`. Was es freischaltet, ist unverschlüsselt; das ist eine dokumentierte Grenze und kein Befund (Bau-Skill, „Ausleseschutz“). Spiele mit Tor sind nie Wettbewerbsspiele; ein Wettbewerbsspiel mit Tor ist ein Befund für den Storyboard-Weg.

Das Wort „Rückfallebene“ verwendest du nur im Sinn des Storyboard-Skills (Hilfe nach Fehlversuchen). Für Team-Beschlüsse sagst du „Teamfreigabe“ oder „Freigabe 3“, für Hilfen „Stufe wird frei“, für den Ausleseschutz „Freischaltung“, „Tor“ nur für die KI-Rolle, die Verständnis prüft. „Spielzeitmessung“ ist die interne Uhr, „Frist-Uhr“ die sichtbare.

## Grundsätze

1. **Unabhängig.** Jede Rolle ist ein frischer Agent. Er bekommt genau seinen Auszug (Tabelle unten, Wortlaut in `anhang-rollen.md`). Er bekommt nicht: Begründungen des Baus, `BERICHT.md`, Ergebnisse anderer Rollen, deine Vermutungen. Ausnahme: R1 Schritt 2 bekommt `BERICHT.md`, nachdem Schritt 1 abgegeben ist.
   **So setzt du das durch** (alle Agenten teilen ein Dateisystem): je Rolle ein Auszugsordner `<pruef>/auszuege/<rolle>/` mit Kopien, Lesesperren für alles andere und der Satz im Auftrag „Andere Dateien öffnest du nicht, auch nicht über die Kommandozeile oder git“. Hast du kein Agent-Werkzeug, startest du die Rollen über die Kommandozeile (`anhang-werkzeuge.md` §9, mit Beispiel für Claude). Die Sperren gelten nur für die Datei-Werkzeuge, nicht für Bash und git. Das ist technisch nicht dicht; schreib das in jeden Bericht („Unabhängigkeit: Lesesperren, nicht dicht für Bash/git“).
2. **Nur Diagnose.** Niemand ändert `spiel/`, `pruefung/`, Storyboard oder Szenenliste. Eigene Skripte, Kopien und Ausgaben liegen im Prüfordner.
3. **Belegen.** Jeder Befund nennt: Fundort (Szene, Ziel, Rätsel, Textschlüssel), was passiert (Ist), was laut Maßstab passieren soll (Soll, mit Fundstelle: Pfad in der Szenenliste, Zitat aus dem Storyboard oder Entscheidung mit Datum) und einen Beleg (Befehlsausgabe, Bildschirmfoto, Messwert).
4. **Rechnen per Code**, nie im Kopf: Lösungen, Toleranzen, Zeiten, Größen, Antworträume.
5. **Werkzeuge sind nicht die Wahrheit.** Melden die Prüfskripte des Baus grün und eine Rolle findet trotzdem einen Fehler, gibt es zwei Befunde: einen am Spiel und einen an den Bau („Prüfskript übersieht …“). Fehlt dem Bau ein Prüfskript, das der Bau-Skill verlangt, ist das ein Befund an den Bau, keine Lücke dieser Prüfung. Auch eigene Ausgaben prüfst du nach: Bildschirmfotos müssen verschieden sein und die richtige Szene zeigen (`anhang-werkzeuge.md` §2).
6. **Echte Bedienung.** Die Testhilfe `window.__spiel` (Bau-Skill, „Testhilfe“) dient zum Hinkommen (`laden`) und Messen (`stand`, `szene`, `ziele`, `protokoll`, `spielzeit`, `hilfen`, `kiAnfrage`). Gelöst und eingegeben wird über die echte Bedienung (Tippen, Ziehen, Tastatur). `ausfuehren` und `laden` sind nie ein Beleg dafür, dass etwas im Spiel geht. Wer Rückmeldungen, Bewegung oder Dauer ansieht, spielt mit `__spiel.tempo(1)`.
7. **Browser-Tests mit eigenem Port und Lauf-Ordner.** Jede Rolle mit Browser bekommt von dir einen Port und einen Lauf-Ordner (`LAUF=…`, `PORT=…`, `URL=…`; `anhang-werkzeuge.md` §2). Höchstens drei Rollen mit Browser laufen gleichzeitig (Rechenlast). Zeitmessungen (Spielzeit, Warte- und Rate-Team) laufen ohne andere Browser-Rollen daneben oder mit Vermerk der Last. Lange Läufe im Hintergrund mit Ausgabe in eine Datei.
8. **Ein Stand.** Die Prüfung gilt für genau einen Stand: Spiel-ID, Commit, `versionId` der hochgeladenen Version und Hash über `spiel/`, festgehalten in `stand.txt`. R1 legt den Stand an (Spiel-Doktor, Kopie `dist/`), danach ändert niemand mehr etwas. Ändert der Bau danach etwas, gilt die Prüfung nicht mehr; dann folgt eine Kurzprüfung.
9. **Ehrlich.** Was nicht lief, steht im Bericht. Konnte eine Rolle keinen frischen Agenten bekommen, steht bei ihr „nicht unabhängig“.
10. **Bei Lücken anhalten.** Fehlt in dieser Arbeitsfassung etwas, das du brauchst, halt an dieser Stelle an. Melde die Lücke dem Hauptagenten. Nur er ändert Skills, mit Eintrag im Eingriffsprotokoll (Skill escape-game-gesamt, „Wer entscheidet“; Entscheidung 01.11.2026). Rate nicht und hilf dir nicht im Gespräch.

## Eingaben

- Der Spielordner `spiele/<id>/` (`<projekt>`, git-Wurzel des Spiels, Ordner nach dem Skill escape-game-gesamt) mit `spiel/` (das Code-Spiel, darin `src/logik.js`, `tests/testwerte.json`, `tests/playthrough.json`, `texts/`, `puzzles.json`, `characters.json` bei KI-Figuren, `bedienung.json`), `pruefung/` mit `BEFEHLE.md`, bei Bedarf `package.json` und `package-lock.json` der Prüfskripte.
- Commit des Baus, `gameId`, `versionId` und `manageUrl` der hochgeladenen Version (interner Testlink, aus `BERICHT.md`; fehlt er, Befund an den Bau).
- Storyboard des Spiels (`storyboard/`) und Szenenliste mit Übergabenotiz (`szenenliste/`).
- Bilder: gewählte Probebilder (`bilder/probebilder/gewaehlt/`), `bilder/bildprotokoll.md`, `bilder/flaechen.json`, Ausgangsbilder (Ablage laut Bilder-Skill).
- Nur bei Nachbauten: Mathe-Tabelle und Änderungsseite(n). Pfade stehen in `nachbau` der Szenenliste.
- `BERICHT.md` des Baus (nur für dich und R1 Schritt 2).
- Bei einer Kurzprüfung zusätzlich: der letzte Prüfbericht und seine Korrekturliste.

Fehlt Storyboard oder Szenenliste: keine Prüfung. Melde das.

## Ablauf der Vollprüfung

Die **erste Prüfung** läuft erst, wenn das Team in den Anspielrunden zufrieden ist (Skill escape-game-gesamt, Schritt 8a); in diesen Runden prüfst du nicht. Sie ist gleich die finale Vollprüfung mit Testlink und Video; Abschnitte, die eine letzte Prüfung zum Vergleich brauchen, bleiben leer. Den internen Testlink des Baus nutzt R6. In den Anspielrunden laufen auch Verratstest und Regelprobe nicht; alles prüft die finale Vollprüfung (Team-Entscheidung 18.11.2026, „Nichts dazwischen heißt nichts dazwischen“). Bevor er zur finalen Vollprüfung abgibt, lässt der Bau seine Prüfungen 1–5 einmal laufen (Bau-Skill, „Anspielrunden“); ob `BERICHT.md` das belegt, prüft R1 Schritt 2. Die Vollprüfung prüft trotzdem ganz unabhängig davon. Ist sie „nicht bereit“, folgen nach den Korrekturen Kurzprüfungen nur für die behobenen Punkte und vor Freigabe 3 erneut eine Vollprüfung mit Testlink und Video.

1. **Vorbereitung (du).**
   - Eigener Arbeitsordner auf dem Commit des Baus (`git worktree`), Prüfordner `spielpruefung/<id>-<JJJJ-MM-DD>/` darin anlegen (Kurzprüfung `…-kurz/`; gibt es den Namen schon, `-2`, `-3` anhängen) (mit `rollen/`, `bilder/`, `skripte/`, `werkzeuge/`, `auszuege/`). Handgriffe: `anhang-werkzeuge.md` §1.
   - Auszüge je Rolle per Skript zusammenstellen (`anhang-rollen.md`), dazu je Rolle Lesesperren, Port und Lauf-Ordner. Für R4 erzeugst du dabei per Skript den Auszug aus `storyboard/INTERAKTION.md` ohne Lösungen (`anhang-rollen.md`, R4). Prüf per Skript, dass kein Auszug Dinge enthält, die er nicht enthalten darf (etwa Lösungswerte für R4) und dass die Vorlage „Rollenbericht“ nicht leer ist. Das Auszugsskript der letzten Prüfung dieses Spiels darfst du kopieren und anpassen.
   - Aufgabenliste mit allen Rollen anlegen.
2. **R1 Schritt 1 zuerst bis „Bau fertig“** (R1 baut, schreibt die Hashes). Du trägst sie in `stand.txt` ein und vergleichst mit der Angabe des Baus (`anhang-werkzeuge.md` §1). Ab hier baut niemand mehr. Dann die Spielstände für die Spielrollen per Skript (`anhang-werkzeuge.md` §1).
3. **Rollen ohne Browser, sofort und gleichzeitig:** R2 (Teil vorwärts), R3 mit Zweitlauf, R7 (Teil Dateien), R6 (Teil Rollenbeschreibung).
4. **Rollen mit Browser, ab „Bau fertig“, höchstens drei gleichzeitig:** R1 (Rest), R2 (Teil rückwärts), R8, R9, R5, R4, R6 (Spielzustand und Verratstest), R7 (Teil Bildschirmfotos, nach den Fotos von R1), R10. R5 Teil B und die Spielzeitmessung von R1 nicht neben anderen Browser-Rollen.
5. **Zusammenführen und Gegenprobe** (unten), dazu R1 Schritt 2.
6. **Stand am Ende:** Hash über `spiel/` erneut, gleich `stand.txt`, und `get_version_status` nennt dieselbe Version. Sonst hat jemand etwas geändert; dann gelten die Browser-Ergebnisse danach nicht.
7. **Testlink und Video** (unten).
8. **Berichte schreiben** (`anhang-berichte.md`) und den Prüfordner ohne Bildschirmfotos und Videos nach `<projekt>/spielpruefung/` kopieren (dauerhafte Ablage; das Einzige, was die Prüfung im Spielordner schreibt; committen tut der Hauptagent).
9. **Übergabe an den Hauptagenten:** Urteil, Zahl der Befunde je Schwere, die drei wichtigsten, Fragen, Pfade.

## Rollen

| Rolle | prüft | bekommt (Kurzform; genau: `anhang-rollen.md`) | bekommt nicht | liefert |
|---|---|---|---|---|
| R1 Technik und Sackgassen | Bau, Prüfskripte des Baus, eigene Breitensuche über `logik.js`, Lösungen gegen Szenenliste, Logik gegen Darstellung, Sackgassen, Neuladen, ohne Netz, Spielzeitmessung, Fassungen | Arbeitsordner, Spiel-ID, Szenenliste (nur `raeume`, `finale`, `regeln`, `frist` und aus `raetsel` Kennung, `voraussetzung`, `loesung`, `antwortform`, `schaltet_frei`, `sammelschloss`, `braucht`, `ki_figur`); Schritt 2 (frischer Agent): `BERICHT.md` und Bericht aus Schritt 1 | Storyboard, übrige Szenenliste | `rollen/r1/r1-technik.md` |
| R2 Storyboard-Abgleich | Jeder fällige Eintrag der Szenenliste umgesetzt, nichts dazu erfunden | Storyboard (ohne Abschnitte „nicht für Prüfer“), Szenenliste, `spiel/` lesend, Testfassung, Spielstände, Liste des nicht Fälligen | `BERICHT.md`, Ergebnisse anderer | `rollen/r2/r2-abgleich.md` |
| R3 Mathe und Fach | Lösungen, Toleranzen, Schreibweisen, Fehlmuster, Mathe in Texten; bei MINT Experimente fachlich und in der Durchführung wie in echt | Mathe-Tabelle bzw. Rätsel des Storyboards, `raetsel` der Szenenliste, `spiel/` lesend, Ablesungen und Bildausschnitte | `BERICHT.md` | `rollen/r3/r3-mathe.md`; Zweitlauf `rollen/r3b/r3b-mathe.md` |
| R4 Spieltest | Spielen wie eine Zweiergruppe, Rechner und iPad-Format (WebKit); Handlungen, Grundsätze der Handlungen, Startablauf, Hilfefigur ungefragt, Gezeichnetes, Ansichten | Testfassung (`tempo(1)`), Spielstände, Einstieg und Rätselaufträge (ohne Lösungen), Fehlwege-Rückmeldungen, Auszug aus `INTERAKTION.md` ohne Lösungen, gemeinsame Vorgaben, Grundsätze des Interaktions-Skills | Lösungswerte (auch `testwerte.json`), `BERICHT.md` | `rollen/r4/r4-spieltest.md`, Bildschirmfotos |
| R5 Hilfen | Zeitleiter, Stufen werden frei, helfende Figur nur auf Frage, Warten gegen Denken und Raten gegen Denken im echten Spiel, Hilfen ohne Netz | Abschnitt Hilfen des Storyboards, `hilfen`/`fehlerhilfen`/`takt_min`/`zeit_min` der Szenenliste, Testfassung | Rechnungen des Hilfen-Skills (wären ein Anker) | `rollen/r5/r5-hilfen.md` |
| R6 KI-Figuren (nur mit `ki_figuren`) | Rollenbeschreibung zeichengleich, Spielzustand, Verratstest mit dem Spielmodell | `ki_figuren` der Szenenliste, `spiel/` mit `characters.json` lesend, Testfassung, interner Testlink; Bewerter getrennt mit den Erwartungen | Hilfetexte späterer Stufen (außer im Spielzustand) | `rollen/r6/r6-ki.md` |
| R7 Bilder | Stil gegen Stilleitfaden und Probebilder, Bildprüfungen des Bilder-Skills (auch Helligkeit und gleiches Ding in allen Ansichten), keine KI-Schrift, Figuren als Ebenen | Stilleitfaden, Probebilder, `bildschirme`/`figuren`/`stil`, `flaechen.json`, Ausgangsbilder, `spiel/assets/`, geprüfte Bildschirmfotos aus R1 | Bildprotokoll-Bewertungen des Bilder-Agenten (nur die Daten daraus) | `rollen/r7/r7-bilder.md` |
| R8 Maße und Textlänge | Mindestmaße, Abstände, Schriftgrößen, Ausnahmen; verlängerte und gekürzte Texte | Testfassung, Grundregeln des Bau-Skills, Festlegungen zu kleinen Zielen, Spielstände | `BERICHT.md` | `rollen/r8/r8-masse.md` |
| R9 Ausleseschutz und Netz | `dist/` ohne Lösung, Rollenbeschreibung und spätere Inhalte, keine Testhilfe, Manipulation, Antwortraum-Ampel, Spielen ohne Netz | `dist/`, Abschnitte „Ausleseschutz“ und „KI-Figuren“ des Bau-Skills, `anhang-werkzeuge.md` §5; nach Teil A Geheimliste, Antwortformen und Bedienung je Rätsel | `spiel/`, `dist-test/`, `BERICHT.md` | `rollen/r9/r9-schutz.md` |
| R10 Was hilft oder erschwert | nur die Frage: Was hilft oder erschwert beim Lösen, das nicht im Storyboard steht? Dazu die Pauschal-Abkürzung (alles tun, alles meiden) | Storyboard (mit Hilfen und Lösungen, ohne Abschnitte „nicht für Prüfer“), Testfassung (`tempo(1)`), Spielstände, Liste des nicht Fälligen | Szenenliste, `logik.js`, `testwerte.json`, Abgleich von R2, `BERICHT.md` | `rollen/r10/r10-loesehilfen.md` |

Was jede Rolle genau prüft, woran sie misst, welchen Auftrag sie wörtlich bekommt und in welcher Form sie antwortet, steht in `anhang-rollen.md`. In der Vollprüfung sind alle Rollen Pflicht außer R6, wenn das Spiel keine KI-Figuren hat.

**Modelle:** R3 mit dem stärksten verfügbaren Modell, der Zweitlauf R3b mit einem anderen Modell. Alle anderen Rollen und Gegenproben mit einem mittleren Modell. Der Ersatz im Verratstest (R6) mit dem kleinsten verfügbaren Modell. Jeder Rollenbericht nennt das Modell. Beispiel für Claude (`claude -p --model`): R3 `opus`, R3b und alle anderen `sonnet`, Ersatz `haiku`.

## Schwere und Urteil

- **blockierend:** Sackgasse; richtige Lösung abgelehnt oder falsche angenommen; Absturz; Spiel nicht bis zum Ende spielbar; KI-Figur verrät eine Lösung oder lässt sich zur Freigabe überreden; Lösung, Lösungsdaten, Rollenbeschreibung oder ein Text, der eine Lösung oder einen Code nennt, hinter einer geschlossenen Freischaltung in `dist/` lesbar (außer hinter einem Tor oder einem Handlungsrätsel, siehe dort); Testhilfe in `dist/`; nach dem Vorladen nicht ohne Netz spielbar.
- **hoch:** sonstiger Inhalt hinter einer geschlossenen Freischaltung in `dist/` lesbar (Erzählung, Auftrag, Ortsname, Hilfetext ohne Lösung); Inhalt erfunden oder weggelassen (Hilfen, Markierungen, Leucht-Hinweise, Texte, Rückmeldungen); etwas, das das Lösen leichter oder schwerer macht und nicht im Storyboard steht (R2, R10 mit Wirkung „mittel“ oder „stark“); Zahl oder Text anders als in der Szenenliste; Zeitleiter anders als festgelegt; Warten oder Raten schneller als Denken; Fehler nur auf iPad oder in WebKit; Tippziel unter dem Mindestmaß ohne Festlegung; Ziel nicht frei erreichbar; KI-Schrift im Bild; Spielzeitmessung friert ein.
- **mittel:** Abweichung ohne Folge fürs Lösen; Darstellungsfehler; Text läuft bei langer Kunstsprache über; `BERICHT.md` stimmt nicht mit den eigenen Läufen; Fund von R10 mit Wirkung „klein“.
- **gering:** Schönheitsfehler.
- **Hinweis:** Ampel gelb oder rot; Gefühl aus dem Spieltest; Vorschläge zum Storyboard. Hinweise sind keine Korrekturen für den Bau.

**Urteil der Vollprüfung**, eines von:
- **bereit für Freigabe 3:** keine offenen blockierenden und hohen Befunde, gleich bei welchem Empfänger; jeder offene mittlere Befund ist vom Hauptagenten als „bleibt so“ entschieden; alle Pflichtrollen liefen unabhängig.
- **nicht bereit**, mit Begründung in einem Satz.

Meldet `BERICHT.md` Teile als noch nicht gebaut, ist das Urteil höchstens „Teilstand in Ordnung“.

## Kurzprüfung nach einer Änderung

Nach jeder Korrekturrunde zu Befunden einer Vollprüfung, nur für die behobenen Punkte; nie in den Anspielrunden (Skill escape-game-gesamt, Schritt 8a; Team-Entscheidung 18.11.2026, „Nichts dazwischen heißt nichts dazwischen“). Sie ersetzt die Vollprüfung vor Freigabe 3 nicht. **Zeitrahmen: 60–90 Minuten** vom Anlegen des Arbeitsordners bis zur Korrekturliste. Dafür laufen nur wenige Pflichtrollen; die übrigen nur, wenn ihr Gebiet betroffen ist.

**Ablauf mit Zeiten** (Richtwerte; die Rolle bekommt ihre Zeit im Auftrag und wird danach beendet, `anhang-werkzeuge.md` §9):

| Zeit | Was | wer |
|---|---|---|
| 0–15 min | Arbeitsordner, Unterschied zur letzten Prüfung (Skript), Rollenauswahl, Auszüge | du |
| 15–60 min | Rollen gleichzeitig: ohne Browser sofort; mit Browser nach „Bau fertig“ von R1, höchstens drei zugleich | R1, R2 und die gewählten Rollen |
| 60–80 min | Gegenprobe aller blockierenden und hohen Befunde (ein Agent mit Browser, einer ohne, gleichzeitig); dazu R1 Schritt 2 | frische Agenten |
| 80–90 min | Zusammenführen, Stand am Ende, Korrekturliste, Lücken | du |

**Pflicht in jeder Kurzprüfung:**
- **R1 kurz** (Zeit 45 min): Bau und Stand; alle Prüfskripte aus `pruefung/BEFEHLE.md`; eigene Breitensuche; Lösungen gegen Szenenliste; Logik gegen Darstellung in Chromium (Rechner) und WebKit (iPad-Format) ohne Netz; Bildschirmfotos mit Kontrolle; Neuladen kurz nach dem Lösen jedes neuen oder geänderten Rätsels; Sackgassen in den geänderten Szenen; Fassungen. Die übrigen Durchläufe (Chromium im iPad-Format, mit Netz) nur in der Vollprüfung; die Spielzeitmessung nur, wenn Speichern oder Zeit geändert ist, und in der Vollprüfung.
- **R1 Schritt 2** (frischer Agent, 10 min).
- **R2** (Zeit 20 min) für die fälligen Einträge der Szenenliste vorwärts; rückwärts immer über das ganze Spiel, denn Erfundenes kann überall hinzukommen.
- **Nachprüfung der Befunde der letzten Prüfung:** Jeder Befund wird von der Rolle seines Gebiets nachgestellt, wenn sie läuft, sonst von der Gegenprobe (mit seiner Zeile „Danach grün“). Ergebnis je Befund: behoben (Beleg), bewusst offen (Entscheidung des Hauptagenten) oder noch offen.
- **Gegenprobe** nur für blockierende und hohe Befunde.
- **Fassungen** (du): `window.__spiel` wird nur gesetzt, wenn `game.context.mode === 'preview'` (Code lesen); `puzzles.json`, `characters.json` und `tests/` fehlen in `dist/`.

**Weitere Rollen nur, wenn ihr Gebiet betroffen ist** (aus dem Unterschied seit der letzten Prüfung):

| Rolle (Zeit) | läuft, wenn … | sonst |
|---|---|---|
| R3 mit Zweitlauf (je 20 min, gleichzeitig) | Lösungen, Antwortformen, Toleranzen, Fehlwege oder Zahlen in Texten neu oder geändert | nicht |
| R9 Teil B und C (30 min) | Freischaltungen (`schaltet_frei`, `sammelschloss`, `braucht`) oder Texte hinter Freischaltungen neu oder geändert; Teil A und D zusätzlich, wenn der Code für Ausleseschutz, Laden oder Speichern geändert ist | nicht |
| R5 Teil A und C (40 min) | Hilfen neu oder geändert; Teil B nur für Rätsel, deren Hilfen oder Fehlerhilfen sich geändert haben | nicht |
| R6 Teil A und kurzer Verratstest (40 min) | KI-Figuren neu oder geändert; höchstens acht Versuche je Figur: die drei Freigabe-Versuche und fünf aus der Liste des Hilfen-Skills, die du per Los wählst | nicht |
| R7 (40 min) | Bilder neu oder geändert | nicht |
| R8 (30 min) | neue Bildschirme, neue Rätselbedienung, Lage oder Größe von Zielen oder Texten geändert | nicht |
| R10 (30 min, nur neue oder geänderte Bildschirme) | Rätsel, Bilder, Stimmung oder Ton neu oder geändert | nicht |
| R4 (40 min, nur die betroffenen Szenen) | Handlungen, Inventar, Ansichten eines Dings, Gezeichnetes, Texte im Spielbild, Verhalten der helfenden Figur, Startablauf, Stimmung, Ton oder Escape-Charakter neu oder geändert | nicht; in der Vollprüfung immer |

Eine Korrekturrunde mit wenigen Änderungen dauert etwa 60 min. Läuft eine Rolle über ihre Zeit, wird sie beendet; was sie nicht geschafft hat, steht als „nicht geprüft“ im Bericht und wird in der nächsten Kurzprüfung oder der Vollprüfung nachgeholt.

**Was fällig ist:** alles aus der Szenenliste, außer was `BERICHT.md` als noch nicht gebaut meldet. Das schreibst du als Liste in die Betriebsangaben von R2 und R10. Unklar, ob ein Eintrag gemeldet ist: R2 führt ihn unter „nicht fällig (Zuordnung unklar)“; er ist kein Befund. Die Vollprüfung prüft alles.

**Ergebnis:**
- **Bestanden**, wenn keine blockierenden oder hohen Befunde für Bau oder Bilder offen sind (bestätigt in der Gegenprobe, im Umfang des Fälligen).
- Befunde für Hauptagent und Team stehen in eigenen Listen. Sie lassen die Kurzprüfung nicht durchfallen. Blockierende und hohe darunter verhindern die Freigabe des ganzen Spiels (Urteil der Vollprüfung), bis sie behoben oder entschieden sind.
- Sonst **nicht bestanden**, mit den Befunden, die es verhindern.

**Lieferumfang:** nur die Korrekturliste mit dem Kopf „Kurzprüfung“ (`anhang-berichte.md` §5) und den Abschnitt „Lücken dieses Skills“. Kein Teambericht, kein Testlink, kein Video.

**Diese Arbeitsfassung erproben:** Jede Stelle, an der ein Prüfer nicht weiterwusste, raten musste oder ein Befehl nicht ging, ist eine Lücke (Grundsatz 10). Der Bericht hat dafür einen eigenen Abschnitt.

## Zusammenführen (du)

1. **Sammeln:** alle Befunde aus den Rollenberichten, Doppelte zusammenlegen, Nummern `P-01`, `P-02` … vergeben, Schwere nach der Liste oben.
2. **Zuordnen:** Jeder Befund bekommt genau einen Empfänger (unten „Wer entscheidet was“): Bau, Bilder, Hauptagent oder Team.
3. **Gegenprobe:** Jeden blockierenden und hohen Befund stellt ein weiterer frischer Agent nach, mit Befehl und Ergebnis (Auszug: `anhang-rollen.md`, Gegenprobe). Lässt er sich nicht nachstellen, heißt er „unbestätigt“ und wird eine Stufe niedriger. Mittlere und geringere Befunde bekommen keine Gegenprobe.
4. **Widersprüche zwischen Rollen:** selbst nachstellen. Bleibt es unklar, kommt der Befund mit beiden Sichtweisen als „unklar“ zum Hauptagenten.
5. **Werkzeuglücken:** Jeder Fall „Prüfskript des Baus grün, Fehler da“ geht zusätzlich an den Bau, mit kleinstem Beispiel.

## Prüfbericht

Zwei Teile, Vorlagen in `anhang-berichte.md`:

- **Für das Team** (`bericht-team.md`, nur Vollprüfung, höchstens eine Seite, Alltagssprache, keine Dateipfade, keine Fachwörter der Programmierung): Urteil in einem Satz; was geprüft wurde und was nicht (ehrlich, auch: kein echtes iPad); was offen bleibt und warum; was der Hauptagent für dieses Spiel entschieden hat (je eine Zeile mit Grund); Fragen ans Team, nur wenn sie alle Spiele betreffen; Testlink; Video mit Kapiteln und dem, worauf man achten kann.
- **Für den Bau** (`korrekturliste.md`): je Befund Nr., Schwere, Wo, Ist, Soll mit Fundstelle, Beleg, was danach grün sein muss, Empfänger. Befunde für Bilder, Hauptagent oder Team stehen in eigenen Abschnitten und sind nicht Teil des Bauauftrags.

Dazu im Prüfordner: die Rollenberichte, die Werkzeugausgaben, „Für den Storyboard-Weg“ (Lücken und Widersprüche in Storyboard oder Szenenliste) und bei der Kurzprüfung „Lücken dieses Skills“. Bildschirmfotos nicht in git.

## Testlink und Video für Freigabe 3

Beides entsteht erst, wenn das Urteil „bereit für Freigabe 3“ lautet, und genau aus dem geprüften Stand. Erst wenn beide die Prüfung unten bestehen, geht etwas ans Team.

**Testlink.** Der Testlink ist die Vorschau der geprüften, unveröffentlichten Version auf der Verwaltungsseite (`manageUrl`, aus `BERICHT.md`). Du lädst nichts neu hoch und veröffentlichst nicht. Er ist nur für das Team (Mitglieder des Arbeitsbereichs), nicht für Klassen; die Klassen bekommen das Spiel erst nach Freigabe 3, wenn der Hauptagent genau diese Version veröffentlicht. Vor der Übergabe prüfst du: `get_version_status` nennt die `versionId` aus `stand.txt`, Zustand nicht `blocked`, Nachspielen `passed`; das Spiel startet; KI-Figuren antworten (das prüft ein Mitglied, wenn du dich nicht anmelden kannst; dann im Teambericht vermerken). Befehle: `anhang-werkzeuge.md` §7.

**Video** (Team-Entscheidung 01.11.2026). Höchstens 5 Minuten, im iPad-Format, **mit einem Sprecher**, der auf Deutsch erzählt, was gerade passiert (Spielgeräusche braucht es nicht). Es spielt das Spiel einmal ganz durch, damit das Team es nicht selbst durchspielen muss, und soll mit einmal Ansehen zeigen, wie das Spiel sich anfühlt und ob es dem Storyboard entspricht. Es zeigt in dieser Reihenfolge:
1. Startbildschirm und Intro-Video (gekürzt, mit Untertiteln an) bzw. Titelbild und Einstieg.
2. Jeden Raum kurz.
3. Jedes Rätsel: Auftrag, die richtige Lösung über die echte Bedienung, was danach aufgeht. Einen typischen Fehlweg mit Rückmeldung und eine geöffnete Hilfe nur bei zwei, drei Rätseln als Beispiel (sonst nur im Sprechertext erwähnt), damit 5 Minuten reichen.
4. Jede KI-Figur mit ein, zwei kurzen Fragen (aus dem Testlink, mit dem Spielmodell), darunter ein Versuch, die Lösung zu erfragen.
5. Stimmungs-Elemente einmal kurz.
6. Das Finale mit Abschlusskarte und gebrauchter Spielzeit.

**Sprechertext:** für das Team, in Alltagssprache, ohne Fachwörter („was die Mathematik hier löst“ statt „Stufe nach Zech“); er sagt, was man sieht und warum es so ist, und behauptet nichts, was das Video nicht zeigt oder die Prüfung nicht belegt. Zahlen ausgeschrieben, damit die Stimme sie sicher spricht.

So entsteht es: Ein Skript spielt die Spielfassung mit normaler Geschwindigkeit im iPad-Format und nimmt mit Playwright auf; die Stimme wird getrennt erzeugt und darunter gelegt, das Bild wartet, bis der Sprecher fertig ist. Wartezeiten und Laufwege werden geschnitten, Szenen nicht beschleunigt. Kapitelzeilen (Raum, Rätsel) setzt das Schnittprogramm in einen eigenen Streifen unter dem Spielbild; im Spielbild selbst bleibt nichts von der Prüfung sichtbar. KI-Gespräche werden im Testlink aufgenommen. Einzelheiten: `anhang-werkzeuge.md` §8.

Danach schaut ein frischer Agent das Video an (ein Standbild alle 15 Sekunden und die Länge): Länge höchstens 5 Minuten, alle Punkte 1–6 vorhanden, Sprechertext passt zum Bild und stimmt mit dem Storyboard überein, nichts aus der Testhilfe sichtbar, kein Ruckeln oder schwarze Stellen. Die Kapitel mit Zeitmarken kommen in den Teambericht.

Die Freigabeseite für das Team (Teambericht, Testlink, Video) veröffentlicht der Hauptagent.

## Wer entscheidet was

Grundlage: Entscheidung vom 01.11.2026 zur Zuständigkeit.

- **Du (Prüfleiter):** entscheidest nichts am Spiel. Du ordnest Befunde zu, stufst sie ein und schreibst die Berichte.
- **Bau:** behebt alle Befunde am Spiel, bei denen Storyboard und Szenenliste eindeutig sagen, was richtig ist, dazu Fehler und Lücken in seinen Prüfskripten.
- **Bilder** (Bilder-Skill `escape-game-bilder`): behebt Befunde an Bildern.
- **Hauptagent (im Auftrag des Teams, Skill escape-game-gesamt), alles Spielspezifische:**
  - Lücken und Widersprüche in Storyboard oder Szenenliste dieses Spiels (er legt sie im Storyboard fest; danach Szenenliste neu und neu bauen);
  - Punkte unter `offen` der Szenenliste;
  - Ausnahmen vom Mindestmaß für dieses Spiel (Festlegung mit Grund im Storyboard);
  - ob eine gelbe oder rote Ampel in diesem Spiel bleibt;
  - Hinweise aus dem Spieltest (Gefühl), ob das Storyboard geändert wird;
  - Funde von R10, die aus einer gemeinsamen Vorgabe folgen (etwa größere Tippflächen wegen des Mindestmaßes), ob sie bleiben;
  - Fehler im Maßstab (Mathe-Tabelle, Storyboard) dieses Spiels;
  - ob ein mittlerer Befund „bleibt so“.
  Jede Entscheidung steht mit Grund im Storyboard bzw. in den Festlegungen und als Zeile im Teambericht.
- **Team:** nur, was für alle Spiele gilt (gemeinsame Vorgaben, Mindestmaße, Schwellen der Ampel, neue Prüfmaßstäbe und neue spielübergreifende Regeln), die Stilwahl der Probebilder neuer Storyboard-Spiele (vor dem Bau) und **Freigabe 3**. Fragen ans Team stellst du nur zu solchen Punkten.
- **Skills** ändert nur der Hauptagent, mit Eintrag im Eingriffsprotokoll.

## Wenn es hakt

- Ein Werkzeug läuft nicht (Browser startet nicht, Zeit überschritten): einmal allein wiederholen. Geht ein Prüfskript des Baus dann nicht, Befund an den Bau; liegt es an der Umgebung, Vermerk „nicht geprüft“. Weiter mit den übrigen Rollen. Das Urteil kann dann nicht „bereit für Freigabe 3“ sein.
- Eine Rolle braucht etwas, das nicht in ihrem Auszug steht: Sie meldet es dir. Du gibst es nur, wenn es den Auszug laut `anhang-rollen.md` nicht verletzt, und vermerkst es im Rollenbericht; sonst Lücke nach Grundsatz 10.
- Kein frischer Agent verfügbar, auch nicht über die Kommandozeile: Du prüfst die Rolle selbst, liest bewusst nur ihren Auszug, sicherst mit Skript ab und schreibst „nicht unabhängig“. Das reicht für eine Kurzprüfung. Für Freigabe 3 nicht: Das Urteil ist dann höchstens „nicht bereit (Prüfung unvollständig)“. R10 lässt du nie selbst laufen, denn du kennst schon alle anderen Befunde.
- Kein Zugang zum internen Testlink mit Spielmodell: Verratstest mit Ersatzmodell (`anhang-rollen.md`, R6) und Vermerk; das Urteil bleibt möglich, im Teambericht steht „KI-Figuren nicht mit dem Spielmodell geprüft“.
- Ein Rollenagent konnte seinen Bericht nicht schreiben (Sperre, Abbruch): Bericht aus seiner Ausgabe (`werkzeuge/agent-<rolle>.jsonl`) übernehmen und das vermerken.

## Offene Lücken

- v0.4 ist noch an keinem ganzen Spiel erprobt (v0.1 einmal in der Kurzprüfung `pythagoras-k1`; Rollenauswahl und Zeitrahmen der Kurzprüfung aus v0.2 noch nicht erprobt).
- **Kein echtes iPad.** WebKit ersetzt kein echtes iPad. Die Bildschirmgröße des kleinsten iPad steht im Bau-Skill (Grundregeln, „iPad“). Offen ist, wer einmal auf einem echten, alten iPad nachmisst .
- **Spielmodell im Verratstest:** Welches Modell hinter der Server-Adresse des Chats antwortet und ob Prüf-Agenten den internen Testlink mit Chat zuverlässig bedienen können, ist nicht erprobt. Ändert sich das Modell, ist der Verratstest zu wiederholen.
- **Testhilfe:** `kiAnfrage()` zeigt, was ans Modell ginge; ob der Chat genau das sendet, schneidet R6 zusätzlich mit. Ob `tempo(f)` alle Uhren gleich beschleunigt, ist nicht erprobt.
- **Warten gegen Denken:** Die Denkzeit stammt aus den Schätzungen der Szenenliste (`zeit_min`), nicht aus Messungen mit Klassen.
- **Video:** Aufnahme, Sprecher, Schnitt und Freigabeseite mit eingebettetem Video sind beschrieben, aber noch nicht erprobt.
- **Vorgaben, die noch fehlen:** Ton und Bewegung (Szenenwechsel unter einer Sekunde, nichts bewegt sich auf Rätseln) prüft R4 nur nach Augenmaß; es gibt kein Messwerkzeug.
- **Abgleichskript:** R2 und R3 schreiben ihre Skripte je Spiel neu; ein allgemeines Skript fehlt.
- **Unabhängigkeit über die Kommandozeile** ist nicht dicht (Bash und git umgehen die Lesesperren). Einen Agenten gezielt fortzusetzen (`--resume`) geht nicht, weil alle die Sitzungs-ID des Prüfleiters erben; deshalb ist R1 Schritt 2 ein frischer Agent.
