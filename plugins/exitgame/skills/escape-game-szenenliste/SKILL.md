---
name: "escape-game-szenenliste"
description: "Schritt im Skill make-game (dort starten). Macht aus einem fertigen Escape-Game-Storyboard (jedes Fach, iPad) mit Abschnitt Hilfen die maschinenlesbare Szenenliste für den Bau, mit Widerspruchsprüfung, Festlegungen und Abgleich."
user-invocable: false
---

# Szenenliste zum Escape-Game-Storyboard (Arbeitsfassung v0.4.14)

Stand 19.11.2026. v0.4.14: Vorschauvideo vor der Szenenliste (Schritt 1a, Team). v0.4.13: Skillprüfung 18.11.2026: Schlüssel `intro`, `dinge` (ein Ding, eine Beschreibung) und `nahansicht_von`, Gegenstände als Objekte mit `mitnehmbar`, Feld `handlung` an Schritten und Fehlwegen, Rückmeldungen der helfenden Figur als wartende Sätze statt `text` mit Sprecher, kein Angebot im Auslöser, Kette mit Interaktion, Intro-Video und Anspielrunden, langer Spiegelstrich zum Format in Punkte geteilt. v0.4.12: Schritte, Fehlwege und `bewegung` aus `storyboard/INTERAKTION.md`. v0.4.11: Gegenstände mit `mitnehmbar`, Inventar höchstens 4 (Team-Entscheidung 17.11.2026). v0.4.10: Feld `sprecher`, keine Erzählertexte (Team-Entscheidung 16.11.2026). v0.4.9: Feld `bewegung` an Schritten und Fehlwegen (Team-Entscheidung „Lebendige Welt“, 16.11.2026). v0.4.8: Grundregeln der Hilfen als Pflichteinträge in `regeln`; Feld `bedingung` für Fassungen `-f<n>` (aus der unabhängigen Prüfung der Skills vom 16.11.2026). v0.4.7: `quelle` nur bei Nachbauten (Lücke aus der Szenenliste des Gegentranks). v0.4.6: Kennungszusatz `-f<n>` für Fassungen, die vom Spielzustand abhängen (aus dem Nachzug des Gegentranks). v0.4.5: Tor als Rätsel mit `ki_figur`, Zusatz der Hilfe-Kennung bei mehreren Fassungen, Textschlüssel der Fehlerhilfen, offene Fragen und Hänger an den Hauptagenten, Entscheidungen zu Fehlern des Originals beim Hauptagenten. v0.4.4: Kennungen für Bau und Prüfung; Pflichtschlüssel `sprache`, `loesungsstufe`, `antwortform`, `schaltet_frei`, `sammelschloss`, `braucht`, `stil.schriften` und `nachbau.originalbilder` im Beispiel; Freigabe neuer Inhalte beim Hauptagenten. v0.4.3: Vom eigenen Player gelöst: Spiele werden frei programmiert (Team-Entscheidung 02.11.2026, Bau-Skill escape-game-bau-frei). Vorher Stand 01.11.2026. v0.4.2: Feld `anzeigename` an Figuren, die sprechen oder chatten (Lücke L10 des Probebaus, Eingriffsprotokoll Nr. 6). v0.4.1: Pflichtschlüssel `titel`, `untertitel`, `spielart` und `finale.endtext` im Beispiel (Lücke L1 des Probebaus, Eingriffsprotokoll Nr. 4); der Bau nimmt Titel, Untertitel und Endtext nur von hier, ein leerer Text ist erlaubt, wenn das Storyboard keinen hat. v0.4 schließt die Lücken aus dem ersten Lauf (Pythagoras Kapitel 1, Eingriffsprotokoll Nr. 2). v0.3: Widersprüche aufgeräumt (offene Freigabepunkte, Lagen beim Nachbau, Zoom-Geste, Kennzeichen), Felder für Freischaltungen und Antwortform (Ausleseschutz, Team-Entscheidung 01.11.2026). Abgetrennt aus dem Skill „escape-game-vorschauvideo“ v0.3.1 (dort Schritte 1, 3 und 4, Format und beide Prüfaufträge). Grundlage sind zwei Läufe: „Der Gegentrank“ (Prozentrechnung, Klasse 7, mit Video; im Folgenden „der Pilot“) und „Cholera in Soho“ (Anteile, ohne Video). v0.2 ergänzt nach der Strategieentscheidung des Teams (nur noch Spiele aus Storyboards) die Schlüssel für Stilleitfaden, Bildschirme und Bilder, Figuren und Stimmung, je Rätsel die Lösung als Pflicht und für Nachbauten die Mathe-Tabelle.

## Zweck und Stelle in der Kette

Kette (ganze Kette: Skill make-game): escape-game-storyboard (Schritte 0–5) → escape-game-vorschauvideo (Schritt 1a, nur auf Wunsch) → escape-game-interaktion (Schritt 1b, Team spielt die Probeseite an) → escape-game-hilfen → Storyboard Schritt 6 (Freigabe 2) → **escape-game-szenenliste** → escape-game-bilder → escape-game-bau-frei → Intro-Video (Schritt 8b, nur wenn gewählt) → Anspielrunden (Schritt 8a) → escape-game-spielpruefung → Freigabe 3. Genaue Reihenfolge: Storyboard-Skill, Schritt 6.

Die Szenenliste bildet das Storyboard vollständig und maschinenlesbar ab. Sie ist die Übergabe an den Bau-Skill. Der Bau-Skill (escape-game-bau-frei) bekommt Storyboard und Szenenliste; bei Abweichungen gilt das Storyboard. Abgelegt wird alles in `szenenliste/` des Spielordners (Skill make-game). Nachbauten alter Spiele laufen über ein Nachbau-Storyboard (Storyboard-Skill, Abschnitt „Nachbau eines alten Editor-Spiels“) und dann ebenfalls über diesen Skill.

Was in allen Spielen gleich ist, steht in den gemeinsamen Vorgaben (GEMEINSAME-VORGABEN.md, Anlage des Skills make-game; Storyboard-Skill, Abschnitt „Gemeinsame Vorgaben“) und gehört nicht in die Szenenliste; bewusste Abweichungen davon stehen unter `festlegungen`. Die Szenenliste enthält, was je Spiel individuell ist.

Der zweite Zweck: Beim strengen Aufschreiben fallen Lücken und Widersprüche auf, die beim Lesen niemand bemerkt. Diese Befunde gehen zurück ins Storyboard (Skill „escape-game-storyboard“).

**Voraussetzung:** ein fertiges Storyboard mit Abschnitt „Hilfen“ (Skill „escape-game-hilfen“), ausgegeben in Schritt 6 des Storyboard-Skills. Dieser Abschnitt ist die Quelle aller Hilfetexte (Skill „escape-game-hilfen“, Abschnitt 7). Die Datei hilfen_<spiel>.md enthält nur Herleitung und Prüfnotiz.

## Ablauf

### 1. Storyboard auf Widersprüche prüfen

Die Widerspruchsprüfung läuft regulär in Schritt 6 des Storyboard-Skills, nach den Hilfen; ihre Regeln stehen hier. Lief sie seit der letzten Änderung am Storyboard nicht, holst du sie jetzt nach.

Storyboards werden oft mehrfach überarbeitet. Danach stehen alte Regeln und Zahlen leicht noch an anderen Stellen. Ein frischer Prüfer liest das ganze Storyboard und listet jede Stelle, die dem aktuellen Stand widerspricht (Prüfauftrag „Widersprüche“ unten). Die Befunde werden im Storyboard korrigiert, Zahlen danach per Code nachgerechnet. Im Pilot fand dieser Schritt 23 veraltete Stellen.

- **Umfang:** das Storyboard und die mitgelieferte Hilfedatei.
- **Testprotokolle** (etwa Antworten aus dem Verratstest) sind ausgenommen, weil sie einen früheren Stand festhalten. Ist ein Protokoll veraltet, etwa weil der Test mit alten Zahlen oder einem alten Prompt lief, vermerkst du das im Protokoll und im Bericht.
- Danach sucht ein Skript alte Zahlen und Texte in allen Dateien außer den Protokollen.

### 2. Szenenliste schreiben und dabei Hänger sammeln

Schreib die Szenenliste im Format unten. Sie ist vollständig: alle Räume, Rätsel, Gegenstände, Gesten mit Ergebnis, alle Fehlwege mit Folge und Zeitkosten, alle Hilfen und alle Bildschirmtexte wörtlich (die Hilfen im Format des Skills „escape-game-hilfen“, Abschnitt Ausgabe), nicht nur das, was das Video zeigt. Übernimm Räume, Gegenstände, Zahlen, Texte, Fehlerfolgen und Hilfen wörtlich aus dem Storyboard. Erfinde nichts. Was das Storyboard offenlässt, kommt unter „offen“ und wird nicht erfunden.

**Am besten erzeugt ein Skript die Liste aus dem bereinigten Storyboard** (Vorbild: baue_szenenliste.py im Cholera-Lauf; liegt nicht im Projekt, gilt nur als Beschreibung).
- Texte (Bildschirmtexte, Hilfen, Fehlwege, Fehlerhilfen, Prompts) liest das Skript aus dem Storyboard. Es schreibt sie nie selbst aus.
- Räume, Schritte und Regeln darf das Skript ausschreiben. Ihre Zitate prüft der Abgleich gegen das Storyboard.
- Ändert sich das Storyboard, läuft das Skript neu. Die Liste wird nicht von Hand nachgebessert.

**Hängefragen.** Prüfe außerdem bei jedem Schritt, was ein schwaches, unaufmerksames Team täte: Stelle die Fragen aus Prüfauftrag d des Storyboard-Skills.

**Festlegungen für den Bau.** Die offenen Punkte werden danach im Storyboard entschieden, in einem Abschnitt „Festlegungen für den Bau“: naheliegende Lösungen für Spielfragen, reine Umsetzungsfragen (Aussehen, Geschwindigkeit) ausdrücklich als „dem Bau überlassen“. **Wer entscheidet** (Team-Entscheidung 01.11.2026, „Zuständigkeit“): Fragen, die nur dieses Spiel betreffen, entscheidet der Hauptagent, der dich beauftragt hat – auch bei Nachbauten. Du selbst entscheidest nichts Inhaltliches: Du sammelst die Punkte unter `offen` und im Storyboard-Abschnitt „Offen nach der Szenenliste“, mit Vorschlag; der Hauptagent entscheidet, du arbeitest es ein. Fragen, die alle Spiele betreffen, gehen über den Hauptagenten ans Team. Reine Umsetzungsfragen sind „dem Bau überlassen“. Im Pilot ergab das strenge Aufschreiben 32 offene Fragen und einen Widerspruch, den sonst niemand bemerkt hatte.

- **Prüfsatz:** Eine Frage ist eine Festlegung, wenn die Antwort ändert, was das Team weiß, tun kann, als Rückmeldung oder Hilfe bekommt oder wie lange es dauert. Sonst ist sie dem Bau überlassen. Beispiel: „Reicht ein Antippen zum Finden?“ ist eine Festlegung, „Wo sitzt der Kartenknopf?“ ist dem Bau überlassen.
- Die Festlegungen zählen nicht zur Wortgrenze (Wortgrenze: siehe Storyboard-Skill, Schritt 4).
- Ändert eine Festlegung Bedienung oder Kosten, gilt die Regel zum Neurechnen im Storyboard-Skill (Raten gegen Denken).
- Was offen bleibt, bekommt einen Status: „offen“ oder „vorläufig umgesetzt als …“. Entschiedenes steht unter `festlegungen`, nicht unter `offen`.

### 3. Abgleich Szenenliste gegen Storyboard

Das Storyboard ist maßgeblich. Befunde werden in der Szenenliste korrigiert. Zeigt sich dabei eine Lücke im Storyboard selbst: Ist sie nur ein veralteter oder widersprüchlicher Stand, berichtigst du das Storyboard (jede Änderung in der Übergabenotiz); braucht sie eine inhaltliche Entscheidung, kommt sie unter `offen` (siehe „Wer entscheidet“). Der Abgleich hat zwei Teile.

**a) Skript** (zuerst; Vorbild: Abschnitt „Szenenliste“ in SB_cholera_check.py, liegt nicht im Projekt). Es prüft hart:
- gültiges JSON mit allen Pflichtschlüsseln; jede Raum-ID und jede Geste gibt es,
- jeder wörtliche Text (Textfelder, Zitate in „…“) steht so im Storyboard,
- Hilfen je Rätsel: Stufe, Art, Träger, Auslöser, Freigabe und Text wie in den Tabellen des Abschnitts Hilfen, verwiesene Fehlmuster-Sätze wie an ihrer Fundstelle; Takt je Rätsel wie im Abschnitt Hilfen; alle Freigaberegeln sind da,
- jedes Rätsel hat eine `loesung`; jeder Raum hat mindestens einen Bildschirm; jedes Ziel eines Schritts sitzt auf einem Bildschirm; jedes Bild hat eine gültige `art` (übernehmen, bearbeiten, neu), bei übernehmen und bearbeiten mit Quelle; Stimmungs-Elemente haben keinen Text und kommen in keinem Schritt vor,
- jedes `schritte[].ziel` ist eine `id` aus `bildschirme[].ziele`; jede `ki_figuren[].figur` ist eine `id` aus `figuren`; jedes Rätsel mit `ki_figur` verweist auf einen Eintrag in `ki_figuren` mit `rolle: tor`, hat `loesung.weg: ki_urteil` und keine `antwortform`, und jede Figur mit `rolle: tor` hat genau ein solches Rätsel; ist ein Rätsel mit `ki_figur` da, ist `spielart` nicht `wettbewerb`,
- bei Nachbauten: jede Zahl und jede Lösung gleich dem gültigen Wert der Mathe-Tabelle (bei Einträgen unter „Fehler des Originals“: die Entscheidung des Hauptagenten); jeder Text mit `quelle: original` steht bis auf Rechtschreibung und Zeichensetzung in `original/texte.json` (Textvergleich per Skript), jede Abweichung steht in der Liste „Rechtschreibkorrekturen“ der Änderungsseite; ein Element „Inhalt (neu, Freigabe nötig)“ steht unter `offen`, und bis zur Freigabe durch den Hauptagenten gilt das Original; das Skript bricht ab, wenn ein solches Element **nicht** unter `offen` steht,
- kein `schritte[].sprecher` und kein `fehlwege[].sprecher` ist eine Figur mit `rolle: helfer`; jeder `wartende_satz` gehört zu einer solchen Figur; jede Fehlerhilfe mit `text_aus` verweist auf einen vorhandenen Textschlüssel,
- `intro` und `einstieg.texte`: Ist `intro` gesetzt, ist `einstieg.texte` leer, und jeder Satz der Einstellungen steht wörtlich im Abschnitt „Start“ des Storyboards; ist `intro` `null`, gibt es keinen Abschnitt „Start“; haben beide Text, bricht das Skript ab,
- jedes Ding in mehr als einer Ansicht steht genau einmal in `dinge`, mit der Beschreibung wörtlich aus „Bildschirme und Bilder“, und kommt in allen genannten Ansichten als `ziele[].ding` oder in `sieht` vor; jede Nahansicht hat `nahansicht_von` mit einem Raum-Bildschirm und einem Ding aus `dinge`,
- jeder Gegenstand trägt `mitnehmbar`; jeder Schritt und Fehlweg, der aus `storyboard/INTERAKTION.md` stammt, trägt `handlung` mit einer Kennung `H<n>`, die es dort gibt,
- Prompts zeichengleich mit dem Storyboard,
- zentrale Zahlen gleich wie im Prüfskript des Storyboards; keine alte Zahl,
- Zeiten: die `zeit_min` von `einstieg`, `raetsel` und `finale` ergeben die Spalte der Spielkarte,
- jede genannte Festlegung gibt es im Storyboard,
- Felder sind nicht abgeschnitten: Satzanfang, Satzende, plausible Länge (kein „danach: .“).

Nach eigenen Korrekturen am Storyboard läuft die Widerspruchsprüfung (Schritt 1) einmal neu mit einem frischen Prüfer; danach genügen die Skripte, außer eine Korrektur ändert Inhalt.

**b) Frischer Prüfer.** Ein weiterer frischer Prüfer vergleicht beide Dateien (Prüfauftrag „Abgleich“ unten). Er bekommt die Ausgabe des Skripts und sucht vor allem Lücken, Erfindungen, Regeln und Grenzfälle.

Erst danach geht die Liste an den Bau oder an das Video.

**In den Anspielrunden** (Skill make-game, Schritt 8a) ändert ein Fund des Teams das Storyboard, und das Erzeugerskript macht die Liste neu. Widerspruchsprüfung, Abgleich und Hängeprüfung laufen dort nicht; alles prüft die finale Vollprüfung (Team-Entscheidung 18.11.2026, „Nichts dazwischen heißt nichts dazwischen“).

### 4. Hängeprüfung

Lass zusätzlich einen frischen Prüfer die Hängeprüfung (Prüfauftrag d im Storyboard-Skill) am Storyboard machen. Er bekommt den dort genannten Auszug (ohne Anker) und [Nicht gezeigt]. Sie ist Pflicht, auch ohne Video, wenn sie nicht schon nach den Hilfen am aktuellen Storyboard lief. Hänger der Stufe „stört stark“ werden vor der Abgabe im Storyboard behoben, wenn es nur ein veralteter oder widersprüchlicher Stand ist; braucht ein Hänger eine inhaltliche Entscheidung, legst du ihn mit Vorschlag dem Hauptagenten vor (siehe „Wer entscheidet“), bei Mitsprache „Begleitet“ zusätzlich dem Auftraggeber. Ändert das das Storyboard, laufen Erzeugerskript und Abgleichskript neu. Hänger und offene Fragen, die der Skill „escape-game-vorschauvideo“ zurückgibt, behandelst du ebenso: Festlegung im Storyboard, Liste neu erzeugen, Abgleich neu.

### 5. Abgabe und Übergabenotiz

Gib ab:
- die Szenenliste (JSON) und das Erzeugerskript,
- das Storyboard mit den Korrekturen und dem Abschnitt „Festlegungen für den Bau“,
- den Abgleich: Ausgabe des Skripts und Tabelle des Prüfers, je Fund mit „erledigt“ oder Grund,
- die Hängebefunde mit dem, was im Storyboard geändert wurde,
- die offenen Fragen an den Hauptagenten (bei Mitsprache „Begleitet“ auch an den Auftraggeber).

Sag ehrlich, was nicht geprüft wurde. Steht der Wunsch nach einem Video noch nicht fest (Storyboard-Skill, Schritt 0), frag danach.

**Übergabenotiz an den Bau** (wenige Zeilen, am Anfang der Abgabe oder als eigene Datei):
- Dateien mit Stand; das Storyboard ist maßgeblich.
- Welche Punkte offen oder nur vorläufig umgesetzt sind.
- Was dem Bau überlassen ist.
- Prompts zeichengleich übernehmen, nicht kürzen.
- Welche Prüfungen nicht unabhängig liefen.

### Ohne frische Agenten

Kann der Lauf keine frischen Agenten starten, prüfst du selbst, sicherst mit Skript ab und kennzeichnest die Prüfung im Bericht als „nicht unabhängig“ (wie im Storyboard-Skill, Schritt 2).

## Format der Szenenliste

Eine JSON-Datei. Sie ist die Übergabe an den späteren Bau-Skill. Deshalb stehen darin Zustände und Regeln, nicht nur Bilder. Erlaubte Gesten: antippen, ziehen (Gegenstand auf Ziel), halten, wischen, kreisen (rühren), zoomen (zwei Finger), tippen (Text eingeben). Die Liste nennt nur die Gesten, die im Spiel vorkommen.

**Pflichtschlüssel:**

```json
{
  "spiel": "Name des Spiels",
  "titel": "Spieltitel in der Spielsprache, wörtlich (Titelbild)",
  "untertitel": "wörtlich oder \"\" (kein Untertitel)",
  "spielart": "regulaer",
  "sprache": "de",
  "loesungsstufe": false,
  "frist": null,
  "intro": null,
  "einstieg": { "texte": ["wörtlich"], "zeit_min": 1.5 },
  "raeume": [{ "id": "praxis", "name": "…", "verbindungen": ["…"], "gegenstaende": [{ "id": "rezept", "name": "…", "mitnehmbar": true }] }],
  "dinge": [{ "id": "elemente_tuer", "beschreibung": "wörtlich aus „Bildschirme und Bilder“", "zustaende": ["zu", "offen"], "ansichten": ["halle", "halle_tuer_nah"] }],
  "raetsel": [{
    "nr": "1a", "titel": "…", "raum": "praxis",
    "voraussetzung": ["…"],
    "schritte": [{ "handlung": "H3", "geste": "antippen", "ziel": "…", "bedingung": "…", "ergebnis": "…", "bewegung": "…", "sprecher": null, "text": null, "wartender_satz": null }],
    "fehlwege": [{ "handlung": "H3", "fehlweg": "…", "bedingung": "…", "fehlversuch": true, "folge": "…", "bewegung": "…", "kosten": "…", "sprecher": null, "text": null, "wartender_satz": { "figur": "portraet", "text": "wörtlich" } }],
    "hilfen": [{ "stufe": 1, "art": "Richtung", "traeger": "…", "ausloeser": "Zeit", "text": "wörtlich", "freigabe": "…", "bedingung": null }],
    "fehlerhilfen": [{ "nach": "…", "gibt_frei": "Stufe 2", "traeger": "portraet", "text_aus": "1a.fehlwege.1.wartender_satz" }],
    "takt_min": 3.0,
    "zeit_min": 2.0,
    "loesung": { "wert": "…", "schreibweisen": ["…"], "toleranz": "…" },
    "antwortform": "Dezimalzahl mit einer Nachkommastelle, Komma oder Punkt",
    "schaltet_frei": ["keller", "2a"],
    "sammelschloss": false,
    "braucht": [],
    "quelle": "original"
  }],
  "regeln": ["…"],
  "ki_figuren": [{ "figur": "…", "rolle": "helfer", "prompt": "wörtlich", "spielzustand_braucht": ["…"] }],
  "stil": { "bildstil": "…", "farbwelt_licht": "…", "ort_zeit": "…", "stilvorlagen": ["…"], "musik_klaenge": "…", "materialien": "…", "schriften": [{ "textart": "Notiz", "schrift": "Handschrift, dunkelblau, zart" }] },
  "figuren": [{ "id": "katze", "name": "…", "anzeigename": "…", "rolle": "stimmung", "merkmale": ["groß und deutlich"], "bewegt": true }],
  "bildschirme": [{
    "id": "koffer", "raum": "dachboden", "sieht": "…", "nahansicht_von": null,
    "bild": { "art": "bearbeiten", "quelle": "Bild-ID oder null", "aenderung": "…" },
    "ziele": [{ "id": "kofferschloss", "ding": "koffer", "was": "…", "raetsel": "1a", "im_bild": true }],
    "stimmung": [{ "figur": "katze", "verhalten": "…" }]
  }],
  "leiste": {},
  "finale": { "raum": "…", "voraussetzung": ["…"], "schritte": [], "endtext": "wörtlich oder \"\" (Abschlusskarte ohne eigenen Text)", "zeit_min": 2 },
  "nachbau": { "original": "<id>", "mathe_tabelle": "storyboard/<Datei>", "aenderungsseite": "storyboard/<Datei>", "originalbilder": "paket/assets/img/" },
  "festlegungen": [{ "nr": 1, "text": "…" }],
  "offen": [{ "frage": "…", "an": "Hauptagent", "status": "offen" }],
  "dem_bau_ueberlassen": ["…"]
}
```

**Beispiel mit Intro-Video** (nur die Schlüssel, die sich ändern):

```json
{
  "intro": {
    "dauer_s": 50,
    "einstellungen": [
      { "nr": 1, "bild": "Turmzimmer bei Nacht, Kerzenlicht", "sprecher": "erzaehlerin", "text": "wörtlich aus dem Abschnitt „Start“" },
      { "nr": 2, "bild": "Porträt des Alchemisten, die beiden von hinten", "sprecher": "portraet", "text": "wörtlich" }
    ]
  },
  "einstieg": { "texte": [], "zeit_min": 1.0 },
  "bildschirme": [{ "id": "halle_tuer_nah", "raum": "halle", "sieht": "…", "nahansicht_von": { "bildschirm": "halle", "ding": "elemente_tuer" }, "ziele": [{ "id": "steinkreis", "ding": "elemente_tuer", "was": "…", "raetsel": "3", "im_bild": true }] }]
}
```

- `frist`: `null` nur, wenn das Storyboard ausdrücklich keine Frist vorsieht; sonst Start, Ende und Kosten je Fehler. Sagt das Storyboard nichts dazu, kommt der Punkt unter `offen`.
- `fehlwege`: `fehlversuch` sagt, ob der Fehlweg ein Versuch ist und Hilfen freigibt (leere Eingaben etwa nicht). `bedingung` sagt, wann die Rückmeldung kommt (bei der helfenden Figur: wann ihr wartender Satz bereitliegt).
- `regeln`: zuerst die Grundregeln für alle Spiele aus Abschnitt 3 des Skills escape-game-hilfen (Liste „Grundregeln für alle Spiele“, auch „Kein Angebot“, „Die Hilfefigur schweigt ungefragt“, „Fenster öffnet leer“, „Antwort auf eine Frage“ und „Ohne Netz erst auf „Hilfe zeigen““), je Regel ein Eintrag, wörtlich und mit „Grundregel: “ davor; weicht das Storyboard ab, steht dort seine Abweichung. Sie gelten, auch wenn das Storyboard sie nicht nennt, und kommen nie nach `offen`. Danach die Regeln des Spiels.
- `ki_figuren`: eine Liste aller KI-Figuren, `rolle` ist `helfer` oder `tor` (in älteren Listen hieß der Schlüssel `begleiter`). Für ein Tor gehört die feste Handlung nach der letzten Stufe (ohne KI-Urteil) in `regeln`.
- **Tor als Rätsel:** Jedes Tor ist zusätzlich ein Eintrag in `raetsel` mit `nr`, `ki_figur` (Kennung der Figur aus `ki_figuren`), `loesung: { "weg": "ki_urteil" }` (gelöst durch das Urteil `ueberzeugt` der Figur oder durch die feste Handlung aus `regeln`), `schaltet_frei`, `sammelschloss` und `braucht` wie bei jedem Rätsel, ohne `antwortform`. Hilfen, Fehlwege und `zeit_min` stehen dort wie bei anderen Rätseln. Was ein Tor freischaltet, verschlüsselt der Bau nicht (dokumentierte Grenze, Skill escape-game-bau-frei). Spiele mit Tor sind nie Wettbewerbsspiele.
- `ausloeser`: „Wunsch“, „Zeit“ oder „Fehlversuch“ wie im Abschnitt Hilfen; wie die Hilfe erscheint, steht in Klammern dahinter (etwa „Zeit (Zettel fällt)“, „Zeit (bereit, auf Frage)“). Ein Angebot der helfenden Figur gibt es nicht (gemeinsame Vorgaben, Bedienung 12). Dazu `ausloeser_tabelle` mit dem Wortlaut der Tabelle und, wo es eine Zeit gibt, `zeit_s`.
- `takt_min`: Takt T je Rätsel wie im Abschnitt Hilfen; nennt das Storyboard keinen (nur feste Zeiten), `null` mit Zitat der festen Zeiten.
- `zeit_min` als Zahl oder Spanne `{von, bis}`, nur für `einstieg`, `finale`, Rätsel und `stationen` (Zeilen der Spielkarte ohne Rätsel, etwa „Karte öffnen“), die eine eigene Zeile in der Spielkarte haben. Ereignisse ohne Zeile (etwa ein Bote) bekommen `null` und einen Hinweis, in welchem Rätsel ihre Zeit steckt.
- `loesung` je Rätsel ist Pflicht, auch für Knobeleien: der genaue Wert oder die genaue Anordnung, mit erlaubten Schreibweisen und Toleranz (Ausnahme Tor: `{ "weg": "ki_urteil" }`, siehe oben). Ohne sie kann der Bau nicht prüfen. Die Schreibweisen ergeben eine eindeutige Antwortform, die als `antwortform` je Rätsel mit Eingabe Pflicht ist (etwa „Dezimalzahl mit einer Nachkommastelle, Komma oder Punkt“), denn das Spiel speichert Lösungen nur als Prüfsumme; der Bau normalisiert danach, die Prüfung rechnet daraus den Antwortraum.
- **Freischaltungen** je Rätsel: `schaltet_frei` (Kennungen dessen, was es öffnet: Räume, Rätsel, Gegenstände, Bildschirme, Textschlüssel) und `sammelschloss` (`true`, wenn erst mehrere Lösungen zusammen öffnen; dann `braucht` mit den Rätsel-Kennungen, sonst `[]`). Spiele dürfen offene Raumstrukturen haben. Daraus verschlüsselt der Bau alles hinter einer Freischaltung (Ausleseschutz). Spielweit: `loesungsstufe` (`true`/`false`, wie in Schritt 0 des Storyboards entschieden), `spielart` (`regulaer` oder `wettbewerb`; Wettbewerb heißt: keine KI-Figuren, keine Lösungsstufe) und `sprache` (Sprache des Spiels als Kürzel, etwa `de` oder `en`; weitere Sprachen kommen später als Übersetzung).
- **Kennungen** (gelten für Bau und Prüfung): Raum = `raeume[].id`, Szene = `bildschirme[].id`, Ziel = `bildschirme[].ziele[].id`, Rätsel = `raetsel[].nr`, Hilfe = `<nr>-h<stufe>` (etwa `1a-h3`, Doppelstufen `1a-h5a`), Figur = `figuren[].id`. Hat eine Stufe mehrere Fassungen, bekommt jede einen Zusatz: je Teil `-t<teil>` (etwa `1a-h4-t2`), je Träger `-<träger>` mit der Figur-Kennung bzw. `welt` oder `tipp` (etwa `1a-h2-welt`); beides zusammen in dieser Reihenfolge (`1a-h4-t2-welt`). Hängt eine Fassung vom Spielzustand ab (etwa ein Ersatztext, wenn ein Gegenstand schon gefunden ist), bekommt sie zuletzt `-f<n>`, nummeriert nach der Reihenfolge im Storyboard ab 1 (`2-h5a-f2`); wann sie gilt, steht im Feld `bedingung` der Hilfe (etwa „Spiegel im Inventar“). Das Feld `kennung` an der Hilfe nennt die Kennung ausdrücklich, sobald es einen Zusatz gibt. **Textschlüssel** bilden sich aus Kennung, Feld und laufender Nummer ab 1: etwa `titel`, `einstieg.texte.1`, `intro.einstellungen.1.text`, `1a.schritte.2.text`, `1a.fehlwege.1.text`, `1a.fehlwege.1.wartender_satz`, `1a-h3` (Hilfetext), `1a.fehlerhilfen.1.text`, `finale.endtext`. Bedienelemente und ihre Texte heißen `bedienung.<name>`; sie legt der Bau fest.
- **Herkunft von `stil`, `figuren`, `bildschirme`:** `stil` und `figuren` kommen aus dem Stilleitfaden (`stil.schriften` aus dem Feld „Schriften“, je Textart), `bildschirme` aus der Tabelle „Bildschirme und Bilder“ des Storyboards. Lage und Koordinaten stehen nicht in der Liste: Die Bild-KI gestaltet frei, der Bau misst danach nach. Ausnahme Nachbau: Gelten für ein Ziel die alten Lagen (Storyboard-Skill N4), trägt es `layout` mit dem Schlüssel aus der alten `layout.json`. `im_bild` sagt, ob ein Rätsel im Bild sitzen soll (ein Schloss am Koffer) statt auf einer Tafel.
- **`anzeigename`** ist der Name, den das Spiel über Sprechblasen und in der Kopfzeile eines Chats zeigt, in der Sprache des Spiels (`sprache`). Pflicht für jede Figur, die spricht oder eine KI-Figur ist; aus dem Storyboard bzw. beim Nachbau aus dem Original (Name des Chats bzw. Sprechers). Hat die Figur dort keinen Namen, steht `""` (der Bau zeigt dann keinen Namen). `name` bleibt der Arbeitsname.
- **`rolle` einer Figur** ist `stimmung`, `helfer`, `tor`, `erzaehler` (erzählt die Geschichte und gibt dabei eine Auskunft, etwa einen Code) oder `handlung`. Stimmungs-Figuren tragen keinen Inhalt; eine Antipp-Reaktion (Ton, kleine Bewegung) steht als Feld `reaktion` an der Figur, nicht als Schritt. `stimmung` kennt auch Elemente ohne Figur (Staub, Wellen) mit `figur: null`.
- **`handlung`:** Schritte und Fehlwege jeder Handlung übernimmst du aus `storyboard/INTERAKTION.md` (Skill escape-game-interaktion), Zeile für Zeile, mit der Kennung `H<n>` im Feld `handlung`; Sonderfälle dort werden Fehlwege oder Schritte. Widerspricht die Tabelle dem Storyboard, gilt die Tabelle für das Wie, das Storyboard für Inhalt und Mathe; melde den Widerspruch.
- **`bewegung`** an einem Schritt (und an einem Fehlweg, wenn sich dort etwas bewegt) beschreibt aus Tabelle und Storyboard, was sich wie bewegt: die Teile (etwa Ständer, Balken, zwei Schalen), die Physik (etwa „kippt nach dem Hebelgesetz, schwingt nach, schwerere Schale setzt auf dem Tisch auf“), die Dauer und was danach liegen bleibt. Daraus macht der Bilder-Schritt die Teile und der Bau die Bewegung. Fehlt im Storyboard die Bewegung für ein Ding, das sich in echt bewegen würde, ist das ein Hänger an den Hauptagenten. `ergebnis` des Schritts, der ein Rätsel löst, sagt, was man danach sieht (ohne Ton eindeutig, gemeinsame Vorgaben, Bedienung 5).
- **`sprecher` und `text`:** Ein `text` an einem Schritt oder Fehlweg braucht `sprecher` (die Figur, die ihn sagt) oder steht auf einem Ding (dann ist `ziel` das Ding); Erzählertexte gibt es nicht (gemeinsame Vorgaben, Inhalt 10). `sprecher` ist nie eine Figur mit `rolle: helfer`; von sich aus sprechen nur Figuren mit tragender Rolle in der Geschichte. Steht im Storyboard ein Satz ohne Sprecher, ist das ein Hänger an den Hauptagenten.
- **`wartender_satz`:** Sätze der helfenden Figur (`rolle: helfer`) zu einem Schritt oder Fehlweg, etwa die Rückmeldung nach einem Fehlversuch oder ein Satz zu einem angetippten Ding, stehen nie als `text` mit `sprecher`, sondern als `wartender_satz: { "figur": "<id>", "text": "wörtlich" }` (Textschlüssel etwa `1a.fehlwege.1.wartender_satz`). Der Bau zeigt ihn beim Fehlversuch bzw. Antippen nicht, sondern legt ihn im Spielzustand als „noch nicht gesagt“ ab; die Figur sagt ihn bei der nächsten Frage zuerst, ohne Netz nach „Hilfe zeigen“ (gemeinsame Vorgaben, Bedienung 12; Skill escape-game-hilfen, Abschnitt 3). Im Storyboard steht ein solcher Satz mit dem Vermerk „auf Nachfrage“.
- **`fehlerhilfen`:** `traeger` ist die Figur (oder `tipp`, `welt`), die die Fehlerhilfe gibt. Ist sie wörtlich der wartende Satz eines Fehlwegs (Fehlmuster-Satz im Storyboard), steht der Text nur einmal: am Fehlweg, und die Fehlerhilfe trägt statt `text` den Verweis `text_aus` mit dessen Textschlüssel. Eine eigene Fassung (etwa mit Platzhalter `{Menge}`) trägt `text`.
- **`mitnehmbar`:** Jeder Gegenstand in `raeume[].gegenstaende` ist ein Objekt mit `id`, `name` und `mitnehmbar: true|false`; mitnehmbar ist nur, was in einem anderen Raum gebraucht wird. Rechne in der Hängeprüfung nach, dass nie mehr als 4 mitnehmbare Dinge zugleich im Inventar sein können; sonst Hänger.
- **`dinge` (ein Ding, eine Beschreibung):** Jedes Ding, das in mehr als einer Ansicht vorkommt (Raum, Nahansicht, Leseansicht, Inventar, Abschluss), steht genau einmal in `dinge`, mit seiner Kennung und Beschreibung wörtlich aus „Bildschirme und Bilder“, seinen Zuständen und den Bildschirmen, in denen es vorkommt (Team-Entscheidung 18.11.2026, „Einheitlichkeit von Anfang an“). `bildschirme[].ziele[].ding` verweist darauf. Ist ein Gegenstand zugleich ein solches Ding, hat er dieselbe `id`. Bilder und Bau lesen die Beschreibung von hier.
- **`nahansicht_von`:** Eine Nahansicht nennt den Raum-Bildschirm und das Ding, das sie vergrößert zeigt (`{ "bildschirm": "<raum-bildschirm>", "ding": "<ding-id>" }`); sonst `null` (Team-Entscheidung 18.11.2026, „Nahansicht und Raum zeigen dasselbe“). Liegen alle Handlungen eines Raums in einer Arbeitsansicht, ist sie der Bildschirm des Raums, ohne vorgeschaltetes Raumbild.
- **`intro`** ist `null`, wenn in Schritt 0 des Storyboard-Skills kein Intro-Video gewählt wurde. Sonst ist `einstieg.texte` leer (`[]`), und die Einstellungen aus dem Abschnitt „Start“ des Storyboards stehen in `intro.einstellungen` (je Einstellung `nr`, `bild`, `sprecher` als Figur-Kennung und `text` wörtlich), dazu `dauer_s` (40–60). Textschlüssel `intro.einstellungen.<nr>.text`; sie sind die Quelle der Untertitel des Intro-Videos (Skill make-game, Schritt 8b). `einstieg.zeit_min` bleibt für die Zeile „Einstieg“ der Spielkarte.
- Notizbuch, dauerhaft sichtbares Material und Frist stehen in `leiste` bzw. `frist` (`leiste` meint nicht die Bedienleiste; die legt der Bau in `spiel/bedienung.json` fest), wie der Steckbrief des Storyboards sie festlegt; einen Standard gibt es nicht. Sagt das Storyboard nichts dazu, kommt der Punkt unter `offen`.
- **Nachbau:** `nachbau` ist dann ein Objekt wie im Beispiel oben, mit `original`, `mathe_tabelle`, `aenderungsseite` und `originalbilder` (Ordner der Originalbilder; Pfade relativ zu `spiele/<id>/`); bei Nachbauten trägt jedes Element (Rätsel, Schritt, Text, Hilfe, Fehlweg, Bildschirm) `quelle`: `original`, `inszenierung`, `stimmung` oder `inhalt_neu`. Bei neuen Spielen ist `nachbau` `null`, und die Elemente tragen kein `quelle` (im Beispiel oben gilt `quelle` nur für Nachbauten). Zuordnung der Kennzeichen des Storyboards: „Inszenierung (neu)“ → `inszenierung`; „Inszenierung (neu, Grauzone)“ → `inszenierung` mit `grauzone` (Nummer, etwa `"G1"`); „Inhalt (neu, freigegeben)“ → `inhalt_neu` mit `freigabe` (etwa `"Freigabe 2"`). Elemente mit `inhalt_neu` kommen nur in die Liste, wenn der Hauptagent sie mit Freigabe 2 freigegeben hat (Team-Entscheidung 01.11.2026, Zuständigkeit). Bildschirme mit Text oder Mathe im alten Bild tragen `"text_im_bild": true`.
- Weitere Schlüssel sind erlaubt (etwa `steckbrief`, `rahmen`, `inventar_start`, `zeitschaetzung`, je Rätsel `liefert`). Bewährt (Pythagoras Kap. 1): `nebenhandlungen` (Schritte außerhalb von Rätseln, etwa Aufräumen), `naechster_ort` (Hinweise, wenn kein Rätsel aktuell ist), `hilfe_bedienung` (wie Hilfeblasen geöffnet werden), `entfallen` und `hilfen_entfallen` (was bewusst nicht übernommen wird, mit Grund). Neue Ansichten, die die Bildschirm-Tabelle nur in der Zeile eines anderen Bildschirms nennt (etwa eine Nahansicht), bekommen einen eigenen Bildschirm.
- **Nachbau, besondere Texte:** Originaltext an neuer Zeit oder neuem Ort → `quelle: inhalt_neu` mit `freigabe` und `schluessel` (Text wird gegen texte.json geprüft); Text, der nur im alten Bild steht → `aus_bild: true`; Auszug aus einem Originaltext → `auszug: true` (als Teilstück geprüft). Die Entscheidungen zu Fehlern des Originals können im Kopf der Mathe-Tabelle oder auf der Änderungsseite stehen; lies beide.
- **Videofelder** gehören nicht in die Szenenliste: Das Vorschauvideo entsteht vorher aus dem Storyboard (Schritt 1a, Team-Entscheidung 19.11.2026) und hat eine eigene Datei (Skill „escape-game-vorschauvideo“). Abgleich und Erzeugerskript berühren sie nicht. Der Bau braucht sie nicht.

Das ausführliche Beispiel ist die Szenenliste zum Gegentrank (szenenliste_gegentrank.json; liegt nicht im Projekt, die Beschreibung hier genügt); dort sind Rätsel statt Szenen die Einheit, mit Schlüsseln wie raeume, raetsel (schritte, fehlwege, hilfen, voraussetzung), regeln, frist, begleiter, leiste, finale, offen und dem_bau_ueberlassen. Das zweite Beispiel ist szenenliste_cholera.json. Beide sind älter als dieses Schema: Sie führen die KI-Figur als `begleiter` (einzelnes Objekt statt `ki_figuren`), Cholera die zweite KI-Figur als `tor_figur` und das Entschiedene als `entschieden`; `einstieg`, `intro`, `dinge` und `wartender_satz` fehlen beiden, und Sätze des Porträts stehen dort noch als `text` mit Sprecher.

## Prüfauftrag „Widersprüche“

> Lies das Storyboard vollständig. Gültig ist der aktuelle Stand; Änderungsabschnitte am Ende gehen älteren Formulierungen vor. Finde jede Stelle, die dem aktuellen Stand widerspricht oder in sich widersprüchlich ist: alte Zahlen, Uhrzeiten, Regeln, Fehlerfolgen, Gesten, Zeitsummen. Rechne Zahlen nach. Ändere nichts. Antworte als Tabelle: Nr | Stelle (Zitat) | Widerspruch | Korrekturvorschlag (neuer Wortlaut). Historische Notizen, die ausdrücklich frühere Fassungen beschreiben, lässt du außen vor.
>
> Lies auch die mitgelieferte Hilfedatei. Testprotokolle prüfst du nicht auf Widersprüche. Lief ein Test mit einem älteren Stand (alte Zahlen, alter Prompt), nennst du das in einer eigenen Zeile.

## Prüfauftrag „Abgleich“

> Du bekommst das Storyboard (maßgeblich) und die Szenenliste (soll es vollständig und maschinenlesbar abbilden). Suche Widersprüche (andere Zahl, anderer Text, andere Regel, andere Kosten), Lücken (steht im Storyboard, fehlt in der Liste) und Erfindungen (steht in der Liste, nicht im Storyboard). Prüfe besonders Zahlen, Fehlwege mit Folgen und Kosten, Hilfen je Rätsel mit ihren Freigaberegeln (auch Grenzfälle, etwa was eine KI-Figur wann im Spielzustand bekommt), Frist, Helfer und Prompts, Finale und Voraussetzungen. Ändere nichts. Antworte als Tabelle: Nr | Art | Stelle in der Liste | Stelle im Storyboard (Zitat) | Korrektur. Nenne auch Ungereimtheiten im Storyboard selbst. Schließe mit einem Satz, ob die Liste als Bauanleitung taugt.
>
> Die Ausgabe des Abgleichskripts liegt bei; was es schon hart prüft, musst du nicht wiederholen. Prüfe zusätzlich: welche Fassung einer Doppelstufe die KI-Figur bekommt; ob eine Kombination typischer Fehlwege zufällig die richtige Lösung ergibt (das Prüfskript des Storyboards rechnet alle Kombinationen; prüfe, ob es alle Fehlwege der Liste kennt); ob Felder abgeschnitten wirken; ob jede Geste und jeder Knopf einen Schritt hat.

## Was die Läufe gezeigt haben

**Gegentrank** (mit Video):
- Die Widerspruchsprüfung fand 23 veraltete Stellen.
- Die vollständige Szenenliste deckte weitere Lücken auf: 32 offene Fragen (etwa was um Mitternacht passiert, wenn das Team den Keller noch nicht erreicht hat) und einen Widerspruch (Glut unter dem Kessel, obwohl es im Turm kein Feuer gibt). Der anschließende Abgleich fand noch sieben kleinere Abweichungen.

**Cholera in Soho** (ohne Video, Liste per Skript):
- Das Abgleichskript fand sofort eine fehlende Freigaberegel, die anders formatiert war und beim Lesen durchging.
- Erst der Abgleich zeigte, dass das Storyboard nicht sagte, welche Fassung einer Doppelstufe die KI bekommt (danach zwei neue Festlegungen).
- Der unabhängige Abgleich fand 28 Punkte, darunter zwei Fehlwege, die zusammen genau die richtige Tafel ergaben, abgeschnittene Felder und im Skript ausgeschriebene Texte, die vom Storyboard abwichen.
- Ein Bote hatte eigene Minuten, die schon in einem Rätsel steckten. Daher `zeit_min` nur für Zeilen der Spielkarte.
- Vorläufig entschiedene Fragen standen noch als offen in der Liste. Daher der Status.
- Widerspruchsprüfung und erster Abgleich liefen ohne frische Agenten und waren nicht unabhängig.

## Offene Lücken

- Erst zwei Läufe, beide Sek I.
- Der Bau-Skill escape-game-bau-frei nutzt dieses Format; zusammen erprobt am Gegentrank (gebaut, vom Team angespielt), noch ohne Spieltest mit Schülerinnen und Schülern. Die Schlüssel `stil`, `figuren`, `bildschirme` und `nachbau` (v0.2) sind noch an keinem Spiel erprobt; erster Testfall ist der Nachbau von Pythagoras, Kapitel 1.
- Erzeuger- und Abgleichskript werden je Spiel neu geschrieben; ein allgemeines Skript fehlt.
- Die beiden Beispiele folgen dem Schema noch nicht ganz.
- v0.4.4 nimmt `sprache`, `loesungsstufe`, `antwortform`, `schaltet_frei`, `sammelschloss`, `braucht`, `stil.schriften` und `nachbau.originalbilder` in die Pflichtschlüssel auf. Abgleichskripte früherer Läufe prüfen sie noch nicht; der Hauptagent ergänzt das beim nächsten Lauf.