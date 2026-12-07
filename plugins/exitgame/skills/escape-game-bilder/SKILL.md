---
name: "escape-game-bilder"
description: "Schritt im Skill make-game (dort starten). Erzeugt, wählt und bearbeitet die Bilder eines Escape-Games für Code-Spiele im Exit-Game Editor (iPad, 4:3) nach Storyboard und Szenenliste: aus der Bibliothek der Plattform und, wenn verbunden, mit einem Bildgenerator (etwa fal.ai). Probebilder, Hintergründe, freigestellte Figuren, Rätsel im Bild, Nachmessen der Flächen und automatische Bildprüfungen. Images for the game from the platform library or an optional image generator."
user-invocable: false
---

# Bilder für Escape Games (Arbeitsfassung v0.6.0)

Stand 03.12.2026. v0.6.0 (gradientzero): Abschnitt „Woher die Bilder kommen“: Bibliothek der Plattform über die MCP-Verbindung, Bildgeneratoren freiwillig (Anlage PLATTFORM.md). v0.5.15: v0.5.15: Kette mit Vorschauvideo vor der Probeseite (Team). **v0.5.14, Skillprüfung 18.11.2026:** eine Liste „Was das Programm im Spielbild zeichnen darf“ (gleich lautend mit Bau und Spielprüfung, mit Mathe-Figuren wie Kreide), Felder als Bildteile, Helligkeit mit Ausnahme für echte Dunkelheit. **v0.5.13:** Pflichtprüfung „Gleiches Ding in allen Ansichten“, größte Ansicht zuerst (Team). **v0.5.12:** Nahansicht und Raum zeigen dasselbe Ding (Team-Entscheidung). Ältere Stände: `CHANGELOG.md`.

## Zweck und Stelle in der Kette

Kette: Storyboard → (Vorschauvideo) → Interaktion (Probeseite) → Hilfen → Freigabe Storyboard → Szenenliste → **Probebilder → Bilder → (Intro-Video)** → Bau → Anspielen in Runden → Spielprüfung → Freigabe 3 (ganze Kette: Skill make-game). Vor den Bestätigungsbildern des gewählten Stils (Schritt 1; bei Nachbauten vor den Probebildern) liefert der Bau `spiel/bedienung.json`; Logik und Prüfskripte darf er bauen, während die Bilder entstehen.

Der Skill liefert alles Bildliche, das der Bau braucht: Hintergründe im Bühnenformat, freigestellte Figuren und Tiere als eigene Ebenen, leere Rätselflächen im Bild (Schloss, Tafel, Schild) und eine Datei mit den nachgemessenen Flächen. Er zeichnet nie Mathematik und nie Text. Was das Programm des Spiels selbst zeichnen darf und was deshalb ein Bild aus diesem Schritt sein muss, steht in der Liste in Abschnitt 5b. Er erfindet keine Inhalte: Was ein Bild zeigt, steht im Storyboard (Tabelle „Bildschirme und Bilder“, Stilleitfaden) und in der Szenenliste (`bildschirme`, `ziele`, `im_bild`, `figuren`, `stil`).

Ein Teil läuft vor allen anderen Bildern: die Probebilder (Schritt 1).

## Woher die Bilder kommen

Prüfe zu Beginn, was verbunden ist, und schreib es ins Bildprotokoll (Anlage PLATTFORM.md, „Bilder, Ton und Videos: woher“):
- **Bibliothek der Plattform** (MCP-Verbindung `exit-games`, Skill `game-kit`, Abschnitt „Media“): kuratierte Bilder, Videos und Klänge, für Spiele auf der Plattform freigegeben, mit Schlagworten, darunter Zeichenstile. Suchen mit `list_assets`, ansehen mit `view_asset`, herunterladen mit `get_asset_file` nach `bilder/roh/bibliothek/`, Kennung (`assetId`) ins Bildprotokoll. Bibliotheksbilder dürfen Ausgangsbild sein (übernehmen oder bearbeiten wie ein Originalbild bei Nachbauten).
- **Bildgenerator, wenn verbunden** (etwa fal.ai, Replicate oder ein anderer Anbieter als eigene MCP-Verbindung des Auftraggebers). Er ist freiwillig. Die Modelle in den Regeln unten sind erprobte Beispiele; nimm, was der verbundene Anbieter hat und Regel 7 erfüllt.

**Mit Generator:** der Ablauf unten, wie beschrieben; die Bibliothek liefert Stilvorlagen, Klänge und, wo sie passen, fertige Dinge.

**Ohne Generator** (der Ablauf unten mit diesen Änderungen):
- **Probebilder (Schritt 1):** 2–3 Stilrichtungen aus den Zeichenstilen der Bibliothek (`list_asset_tags`, Gruppe Zeichenstil), je Richtung ein typisches Bild und die Hauptfigur aus diesem Stil. Bei Nachbauten bleibt der Stil der Originalbilder.
- **Alle Bilder (Schritte 2–5):** je Bildschirm und Ding das passendste Bibliotheksbild im gewählten Stil. Bearbeiten nur ohne KI (zuschneiden, skalieren, Farbe angleichen, Flächen füllen; Regel 1). Nachmessen ohne SAM: Flächen am Bild selbst messen (Kanten, Farbe, Unterschied zu einer Kopie ohne das Ding) und jede Messung an einem Bild mit eingezeichneten Vierecken prüfen. Freistellen: Bibliotheksbilder mit Transparenz direkt, sonst `skripte/teile_freistellen.py` auf ruhigem Grund.
- **Lücken:** Fehlt ein Bild, das Storyboard oder Szenenliste verlangen (eine bestimmte Figur in mehreren Posen, ein Ding in Raum und Nahansicht in derselben Gestalt, ein Rätsel im Bild), nimmst du kein unpassendes Bild. Du meldest es als „offen“ an den Hauptagenten, mit den Wegen: Generator verbinden (mit Kostenschätzung), ein anderes Bibliotheksbild mit Änderung im Storyboard, oder ein Kasten statt Rätsel im Bild, wo das Storyboard es zulässt (gemeinsame Vorgaben, Bedienung 3).

## Was du liest

- Storyboard: Abschnitte Stilleitfaden und „Bildschirme und Bilder“; bei Nachbauten die Kennzeichen.
- Szenenliste (wenn schon da): `stil`, `figuren`, `bildschirme`.
- GEMEINSAME-VORGABEN.md und ENTSCHEIDUNGEN.md (Anlage des Skills make-game; die Entscheidungen gehen vor).
- `spiel/bedienung.json` des Baus: Rechtecke der Bedienleiste und der Gegenstandsleiste in Bühnenpunkten. Fehlt die Datei, hältst du vor den Bestätigungsbildern (Schritt 1; bei Nachbauten vor den Probebildern) an und meldest es dem Hauptagenten.
- Bau-Skill escape-game-bau-frei: Bühnengröße (1280 × 960) und Mindestmaße. Was das Programm zeichnet, steht in der Liste in Abschnitt 5b (gleich lautend im Bau-Skill).
- `skripte/` dieses Skills: `schloss.py` (Felder in eine vorgegebene Platte einpassen) und `schloss_frei.py` (frei gezeichnete Fenster aus SAM-Masken messen) aus Bildtest A. Es sind Beispiele mit festen Dateinamen des Bildtests (etwa `basis_4zu3.jpg`, `sam/m*.png`); vor Gebrauch anpassen. Sie ordnen die Ecken nach Schritt 4.3. Die Zeichen, die sie mit Pillow einzeichnen, sind nur eine Vorschau zum Prüfen der Lage; ins fertige Bild kommen sie nicht, im Spiel setzt sie das Programm (Regel 1).
- Bei Nachbauten: Originalbilder (`nachbau.originalbilder` der Szenenliste, sonst `paket/assets/img/`), `paket/layout.json` und `paket/assets/manifest.json` aus dem Konverter, und die Änderungsseite (was freigegeben ist).

**Ablage** (alles in `bilder/` des Spielordners, Skill make-game): Probebilder in `bilder/probebilder/`, Arbeitsdateien als PNG oder JPG, Rohdaten in `bilder/roh/` (steht in `.gitignore`; das Bildprotokoll hält Prompt, Seed und Anfrage-Kennung fest, damit sich ein Rohbild wiederfinden lässt), Skripte in `bilder/skripte/`, Prüfwerte in `bilder/pruefung/` (nicht im Ordner `pruefung/` des Baus). Was ins Spiel geht, als WebP in `bilder/fertig/`; der Bau übernimmt es nach `spiel/assets/`.

## Feste Regeln

1. **Keine Mathe, kein Text von der Bild-KI.** Kleine Reparaturen ohne KI (etwa eine Fläche aus der Umgebung füllen) sind erlaubt und kommen ins Protokoll.
    Zahlen, Buchstaben, Formeln, Rechenzeichen, Maße und Beschriftungen zeichnet das Programm aus Daten, ebenso Mathe-Figuren, Skalen und Zahlenstrahle, deren genaue Maße zum Rätsel gehören (Liste in 5b, Punkt 3); das Ding darunter (Tafel, Pergament, Becher, Scheibe) lieferst du als Bild ohne sie. Ein Prompt verlangt ausdrücklich „no text, no letters, no numbers“. Mathe und Text in übernommenen Bildern bleiben Originalpixel; die KI verändert diese Bereiche nie.
2. **Nur die Zielfläche übernehmen.** Bearbeitungsmodelle ändern auch Stellen, die sie nicht ändern sollen (Bildtest A: im Mittel 6,5–7,7 von 255). Deshalb wird aus dem Ergebnis nur die Zielfläche übernommen (Maske mit weichem Rand); der Rest bleibt Ausgangsbild.
3. **Figuren und Tiere nie ins Hintergrundbild.** Sie entstehen einzeln, werden freigestellt und vom Programm des Spiels gesetzt und bewegt (Bildtest B: die KI legte eine Katze aufs Schloss). Jede Figur hat ein Referenzbild und große, deutliche Merkmale; kleine Merkmale gehen verloren.
4. **Die KI gestaltet frei, das Programm misst nach.** Wo eine Rätselfläche sitzt, gibt der Prompt nur grob vor (welches Objekt, wie viele Fenster, Platz für Zeichen). Danach werden die Flächen gemessen und die Felder vom Programm eingepasst. Eine geplante Pixel-Lage wird nicht erzwungen (Ausnahme Nachbau, siehe Anhang).
5. **Groß genug ist Pflicht, der Weg ist frei.** Mindestgrößen auf dem kleinsten iPad (iPad mini): Tippziele ≥ 1 × 1 cm, Eingabefelder und Tasten besser 1,5 cm, ≥ 2 mm Abstand; Zeichen in Rätseln ≥ 24 pt, Lesetext ≥ 17 pt. Umrechnung bei Bühne 1280 × 960 auf dem iPad mini mit Safari-Leisten: 1 cm = 98, 1,5 cm = 146, 2 mm = 20, 17 pt = 26, 24 pt = 37 Bühnenpunkte (dieselben Werte wie im Bau-Skill). Ist eine Fläche im Gesamtbild zu klein, gehe in dieser Reihenfolge vor: (1) das Objekt größer machen (es füllt die verfügbare Fläche aus, schmale Ränder, Abstände zwischen Feldern nur so groß wie nötig); (2) Tippflächen größer als das sichtbare Feld anlegen, solange der Abstand zwischen Tippflächen die Mindestgröße hält; (3) eine Nahansicht oder ein Heranzoomen beim Antippen, wenn das Storyboard es zulässt. **Messen:** Bei schrägen Vierecken zählt die Höhe senkrecht zur Zeilenrichtung und die Breite längs der Zeile, nicht die kürzeste Kante. Mindestgrößen gelten dort, wo eingegeben wird (bei Weg 3 also im Zoom); ist die Eingabe nur im Zoom möglich, genügt dort die Größe. **Was du lieferst:** bei Weg 2 die Tippflächen als eigene Vierecke (`tippflaechen`, getrennt von den sichtbaren Feldern); bei Weg 3 Zoomfaktor und Ausschnitt in Bühnenpixeln und die Rätselfläche zusätzlich in so hoher Auflösung, dass sie im Zoom scharf ist (eigene Ebene). Geht keiner dieser Wege, ohne dem Storyboard zu widersprechen, hältst du an und meldest den Punkt als „offen“ mit den möglichen Wegen; der Hauptagent entscheidet.
6. **Stimmung ohne Hinweis.** Stimmungs-Elemente stehen nicht auf, an oder in Richtung von Rätseln und Tippzielen und tragen nichts, was wie ein Hinweis aussieht (Abstände und Regeln aus dem Stilleitfaden).
7. **Modelle** (nur mit verbundenem Generator): jeder Anbieter, wenn die gewerbliche Nutzung der Ergebnisse erlaubt ist (vor dem ersten Einsatz in den Bedingungen nachsehen und mit Link ins Bildprotokoll). Bewährt (jeweils oder gleichwertig mit gewerblicher Nutzung): **Nano Banana 2.1 Edit** für passgenaue Bearbeitung und Erweiterung (erste Wahl), **Seedream 5 Pro Edit** als zweites Modell. GPT Image verschob in Bildtest A den Ausschnitt und änderte die Größe – nicht für Bearbeitungen, bei denen etwas passen muss. Zum Nachmessen: **SAM 3** mit Text-Beschreibung (bei fal: fal-ai/sam-3/image) oder gleichwertig. Zum Freistellen: ein Freistell-Modell (z. B. BiRefNet) mit Sichtprüfung der Kanten. Prüfe vor dem ersten Einsatz auf der Modellseite, ob gewerbliche Nutzung erlaubt ist, und notiere den Link.
8. **Kosten und Aufrufe:** Die Antworten der Bildwerkzeuge sind lang (jede Anfrage samt Prompt kommt zurück); bei großen Läufen Ergebnisse per Skript holen und nur Kennungen und Prüfwerte ins Gespräch nehmen. Vor jedem größeren Lauf die Kosten schätzen und ins Bildprotokoll schreiben (liefert das Preiswerkzeug keinen brauchbaren Preis, den Preis der Modellseite nehmen und vermerken). Verlangt dein Bildwerkzeug den Auftrag im Wortlaut (bei fal das Feld `user_intent`), nimm den wörtlichen Auftragssatz des Auftraggebers. Steht für das Projekt einer in PROJEKT.md (Anlage des Skills make-game), nimm den; nennt dein Auftrag einen anderen, den aus dem Auftrag. Kein API-Schlüssel landet in Dateien des Projekts.
9. **Keine echten Personen, keine geschützten Figuren oder Marken** (auch keine Aufschriften wie Herstellernamen – im Zweifel entfernen, wie es das Storyboard vorsieht).

## Ablauf

### 1. Probebilder (einmal je Spiel, bevor alle Bilder entstehen)

Wer entscheidet (Team-Entscheidung 01.11.2026):
- **Neue Storyboard-Spiele:** Das Team. Es sieht die Probebilder einmal und wählt zwischen Stilen.
- **Nachbauten:** der Hauptagent. Der Stil folgt dem Original; das Team sieht die Probebilder nicht.

**Neue Spiele:** Erzeuge 2–3 Stilrichtungen, die zur Welt und zu den Vorschlägen im Stilleitfaden passen (etwa „fotografisch-warm“, „gemalt“, „Comic“). Je Richtung dasselbe Motiv: ein typisches Bild des Spiels und die Hauptfigur darin (gibt es keine, die wichtigste Figur oder das wichtigste Tier). Im Probebild darf die Figur fest im Bild stehen, weil es nur eine Stilprobe ist; Regel 3 gilt ab Schritt 3. Je Richtung zwei Varianten; die bessere wählst du vor und begründest sie im Bildprotokoll (Vorauswahl). Den Satz je Richtung fürs Team (Alltagssprache, ohne Fachwörter) legst du in `bilder/probebilder/vorlage_team.md` ab. Lege sie dem Team auf **einer** Seite vor: je Richtung ein großes Bild, ein Satz dazu, die Frage „Welcher Stil?“ und Platz für Wünsche. Die gewählte Richtung wird mit 1–2 weiteren Probebildern (ein Rätsel im Bild, eine Figur als freigestellte Ebene) bestätigt; das legt der Hauptagent fest, ohne neue Teamrunde. Dafür braucht es schon `spiel/bedienung.json`. Je Motiv zwei Varianten; bringen drei Runden kein Ergebnis, das alle Prüfungen besteht, hältst du an und meldest den Punkt mit Vorschlag.

**Nachbauten:** 2–3 Bilder, die die schwierigsten Arten zeigen: ein stark bearbeitetes oder erweitertes Bild, ein Rätsel im Bild, eine Figur oder ein Tier als freigestellte Ebene in einer Szene. Je Probebild zwei bis drei Varianten; besteht ein Bild aus zwei KI-Teilen (Hintergrund und Figur), variiere einen Teil, während der andere fest bleibt. Der Hauptagent wählt und hält die Wahl mit Grund im Bildprotokoll fest.

Erst danach entstehen alle Bilder. Erst die Wahl des Teams (bei Nachbauten des Hauptagenten) bestimmt, was nach `bilder/probebilder/gewaehlt/` kommt; die Vorauswahl je Richtung zählt dafür nicht. Die gewählten Probebilder kopierst du nach `bilder/probebilder/gewaehlt/` und nennst sie mit Wahl, Wählendem und Datum im Bildprotokoll; sie sind ab dann Stilvorlage (zusammen mit den Stilvorlagen aus dem Stilleitfaden).

### 2. Bildliste aufstellen

Aus „Bildschirme und Bilder“ bzw. `bildschirme` je Bildschirm: Art (übernehmen / bearbeiten / neu), Quelle, was sich ändert, welche Ziele darauf liegen, welche davon im Bild sitzen (`im_bild`), welche Figuren auftreten, Text/Mathe im Bild. Dazu je Figur und Tier: Referenz, Posen, Szenen. Widerspricht die Liste dem Stilleitfaden oder den gemeinsamen Vorgaben, entscheidest du nicht selbst: Punkt unter „offen“.

### 3. Hintergründe ins Bühnenformat

- **übernehmen:** Ist das Ausgangsbild größer als der sichtbare Ausschnitt, auf 4:3 zuschneiden (ohne KI). Sonst wie „erweitern“.
- **erweitern** (oben/unten oder seitlich): Edit-Modell mit dem Auftrag, nur die neuen Ränder zu ergänzen; danach die alte Fläche wieder mit Originalpixeln überdecken (Regel 2). Der weiche Übergang liegt innerhalb der alten Fläche (etwa 24 px breit). Prüfe die Naht: Helligkeitssprung über die Naht nicht größer als zwischen zwei normalen Nachbarzeilen.
- **Ebenen, die in mehreren Bildschirmen vorkommen** (etwa der Koffer im Raum und in der Nahansicht): in der Szene bearbeiten, in der man das Ergebnis am besten sieht, die Zielfläche in die Ebene zurückrechnen; eine Datei für alle Bildschirme.
- **Unscharfe, stark vergrößerte Originale:** neue Ränder und Flächen auf die Auflösung des Originals bringen (weichzeichnen), sonst fallen sie als zu scharf auf.
- **bearbeiten:** Prompt nur für diese Änderung, mehrere Varianten, nur die Zielfläche übernehmen. Die Zielfläche findest du am sichersten aus dem Unterschied zwischen Ergebnis und Ausgangsbild (Schwelle, kleine Lücken schließen, größte zusammenhängende Fläche, weicher Rand); eine Text-Erkennung des Objekts (SAM) traf im ersten Lauf oft Nachbarteile. Löcher in der Maske (wo die neue Farbe zufällig der alten gleicht) mit der konvexen Hülle schließen. Zeichnet die KI das ganze Objekt neu (etwa ein Telefon mit neuen Ziffern), taugt der Unterschied nicht: dann die Zielfläche aus dem bestimmen, was weg soll (z. B. Textboxen der Texterkennung am Original).
- **neu:** mit Stilvorlagen und Probebildern als Referenzbildern; Prompt aus Stilleitfaden (Bildstil, Farbwelt und Licht, Ort und Zeit, Materialien). Einen anderen Blickpunkt oder Ausschnitt (etwa höher, damit alles Wichtige zwischen die Bänder der Bedienleiste passt) erreichst du am sichersten durch Verkleinern und Erweitern wie oben, nicht über den Prompt.
- **Leseansichten** (aufgerollte Schriftrolle, Zettel, Buchseite, Anleitung) sind Bilder im Stil der Welt mit leerer Schreibfläche, auf die das Programm den Text setzt; keine vom Programm gezeichnete Rolle oder Fläche (Team-Entscheidung 18.11.2026, Anlass: Schriftrolle am Gegentrank wirkte aufgesetzt). Die Schreibfläche misst du als Textfläche.
- **Nahansicht und Raum zeigen dasselbe Ding** (Team-Entscheidung 18.11.2026): Was eine Nahansicht zeigt (Tür mit Inschrift, Steinkreis und Steinkasten), ist im Raumbild schon in derselben Gestalt zu sehen, nur kleiner und in der Perspektive des Raums; Antippen wirkt wie Heranzoomen. Kein schlichter Platzhalter im Raum, keine andere Tür. Zustände (eingelegte Steine, offene Tür) zeigt der Bau in beiden Ansichten. Prüfe jede Nahansicht gegen ihren Raum, Seite an Seite.
- **Nahansichten** sind eigene Bühnenbilder (1280 × 960), nicht nur ein Ausschnitt; in `flaechen.json` stehen dazu das auslösende Ziel und die Textflächen.

Ergebnis immer genau in Bühnengröße (1280 × 960, Bau-Skill). Modelle liefern oft andere Größen und verschieben um einige Pixel (Nano Banana 2.1: 2400 × 1792, etwa 2 px versetzt). Bearbeitungen deshalb erst am Ausgangsbild ausrichten (Versatz messen, z. B. Phasenkorrelation), dann auf Bühnengröße bringen; neue Bilder auf 4:3 zuschneiden und skalieren (2400 × 1792 ist nicht genau 4:3: links und rechts gleich viel abschneiden).

**Farben mit Inhalt** (etwa farbige Zeilenstreifen, die im Rätsel eine Rolle spielen) muss die KI nicht genau treffen: Das Programm färbt die betreffende Fläche nach (ohne KI) und prüft den Abstand zur Sollfarbe (RGB-Abstand höchstens 20).

### 4. Rätsel im Bild

1. Die KI zeichnet das **leere** Objekt (etwa eine Messingplatte mit neun leeren Fenstern und Lücken für Rechenzeichen), eingebaut in die Szene, ohne Zeichen.
2. Flächen nachmessen mit SAM 3 (Text-Beschreibung der Fläche, z. B. „square window opening in the brass plate“). Prüfe die Zahl der gefundenen Flächen und ihre Sicherheit; Farb- oder Pixelregeln allein waren unzuverlässig. Liefert SAM die ganze Platte statt der Fenster oder die falsche Zahl, versuche eine zweite, genauere Beschreibung (z. B. „black square hole“). Stimmt die Zahl dann noch nicht, scheidet die Variante aus.
3. Jede Fläche wird ein Viereck mit vier Ecken in Bühnenpixeln. **Zeilenrichtung:** je Fenster die waagrechtere der Kanten nehmen, über alle Fenster den Median der Richtung bilden. **Ecken ordnen:** nach Winkel um den Mittelpunkt sortieren, dann mit der Kante beginnen, die am stärksten in Zeilenrichtung zeigt (oben links, oben rechts, unten rechts, unten links). Sortieren nach Summe/Differenz der Koordinaten ergab in Bildtest A falsche Ecken; andere naheliegende Wege vertauschten bei schräger Platte Zeilen und Spalten. Prüfe das Ergebnis immer an einer Vorschau mit Nummern.
4. Gewölbte Flächen: je Fenster und je Lücke ein eigenes Viereck, nicht eine Ebene für alles.
   - **Zählbare Einzelflächen:** Lass die KI jedes Feld als eigene, abgegrenzte Fläche zeichnen (Mulde, Fenster), nicht als Boden eines gemeinsamen Fachs; sonst findet SAM nur das Ganze.
   - **Textflächen** (Inschrift, Etikett, Zettel) misst du wie Felder. Prüfe, ob der Wortlaut aus der Szenenliste in Lesegröße hineinpasst (Regel 5). Wenn nicht: Nahansicht nach Regel 5, Weg 3, sofern das Storyboard sie zulässt, sonst „offen“.
   - Findet SAM eine Fläche mit Text-Beschreibung nicht, hilft eine grobe Rechteck-Vorgabe (bei fal: `box_prompts`). Bei mehreren Rechtecken liefert SAM die Ergebnisse nach Sicherheit sortiert, nicht in der Reihenfolge der Vorgaben: Ordne jedes Ergebnis über die Überdeckung mit den Rechtecken zu.
   - **Zu viele kleine Felder:** Halten frei gezeichnete Felder nach zwei Runden die Mindestgröße nicht ein, zeichnet die KI nur die leere Platte bzw. den leeren Kasten in ausreichender Größe. Hält sie auch die Größe der Platte nicht ein, gib eine Skizze der Anordnung als **einziges** Eingangsbild (Stil im Prompt beschreiben, Farben danach ohne KI angleichen); mit Skizze als zweitem Bild hält die KI am ersten fest. Die Felder (Fenster, Mulden) entstehen dann als eigene Bildteile im Stil der Platte, eines je Sorte (Abschnitt 5b), die das Programm in die gemessene Fläche setzt (wie `schloss.py`); gezeichnet werden sie nicht. Das ist keine geplante Pixel-Lage im Sinn von Regel 4: Die KI gestaltet die Platte frei, gemessen wird danach.
5. Zeilen und Spalten aus den Mittelpunkten bilden, Rechenzeichen in die Lücken setzen (Vierecke aus den Nachbarfenstern ableiten).
6. Ergebnis in die Flächen-Datei (Schritt 7). Zeichen und Zahlen setzt später das Programm des Spiels in diese Vierecke.

### 5. Figuren und Tiere

Referenzbild erzeugen (oder aus dem Original übernehmen; neu erzeugt auf ruhigem, einfarbigem Grund, nicht auf Stoff oder Muster, sonst bleiben Reste an den Kanten), freistellen, Kanten prüfen. Weitere Posen und Szenen immer mit dem Referenzbild als Vorlage. Blickwinkel und Licht trifft man am sichersten, wenn man die Figur in der Szene erzeugt und dann freistellt (SAM-Maske der Figur mit Text-Beschreibung ∩ Freistellung; der Unterschied zum Hintergrund taugt dafür nicht, weil die KI Nachbarflächen mitverändert). Reaktionen (Laufen, Ohrzucken, Blinzeln) bekommen je ein eigenes Bild; laufen genügt mit zwei Bildern. Bei jedem Zusatzbild nur die geänderte Fläche übernehmen (Regel 2 gilt auch für Figuren), sonst flimmert das Fell. Je Szene eine eigene Datei, die Blickwinkel (etwa „liegt auf einem Balken, von unten gesehen“) und Licht der Szene trifft; die Helligkeit wird im Bild angepasst, nicht im Programm des Spiels. Je Figur: Bilddateien mit transparentem Hintergrund, Ankerpunkt (Füße), Größe je Szene (aus der Perspektive des Hintergrunds) und erlaubte Bereiche zum Stehen und Laufen, die keinen Tippzielen und Rätseln nahekommen (Abstände aus dem Stilleitfaden). Bewegung macht das Programm des Spiels; du lieferst nur Posen und Bereiche. Verdeckt eine Figur in perspektivisch richtiger Größe im erlaubten Bereich Tippziele, verkleinere sie leicht oder kürze den Weg und schreib es ins Protokoll; reicht das nicht, Punkt unter „offen“. Überschneidet ein erlaubter Bereich aus dem Stilleitfaden die Bedienleiste (Rechtecke in `spiel/bedienung.json`), gilt die Bedienleiste: Bereich verkleinern und im Protokoll vermerken.

### 5a. Bewegliche Dinge (Teile wie bei einer Gliederpuppe)
Für jedes Ding mit `bewegung` in der Szenenliste lieferst du statt eines festen Bildes Teile (welche, steht je Handlung unter „Teile für Bilder“ in `storyboard/INTERAKTION.md`), die der Bau bewegt (Bau-Skill, `anhang-bewegung.md`). Vorbild: Probeseite des Gegentranks (Waage: Ständer, Balken, zwei Schalen mit Ketten; Buch: Deckel, Pergament, leeres Lesepult).
1. **Hintergrund ohne das Ding:** Nano Banana 2.1 Edit mit „Remove the … completely, including its shadow … Change nothing else“. Übernimm nur die Fläche des Dings mit weichem Rand in den bisherigen Hintergrund (Regel 2), sonst verschiebt sich der Rest der Szene.
2. **Je Teil ein Bild:** Szene als Vorlage, Prompt „Product photo of only the … of the … in the reference image, WITHOUT …, same material and lighting as in the reference, straight front view, centered, whole object visible with margin, on a perfectly plain flat uniform neutral gray background (#808080), no shadow, no text“. Waagrechte Teile (Balken) im Format 21:9, hängende oder stehende 3:4. Flache Dinge, die sich drehen (Buchdeckel, Seiten), formatfüllend und frontal ohne Hintergrund.
3. **Freistellen:** `skripte/teile_freistellen.py` (Farbabstand zum grauen Grund in Lab, weicher Rand); es erhält feine Ketten und Löcher besser als ein Freistell-Modell. Kanten auf farbigem Grund ansehen. Graue oder silbrige Dinge (Zinn, Stahl, graue Kleidung, helle Gesichter im Studiolicht) trennt der Farbabstand nicht vom grauen Grund: dann eine SAM-Maske mit Textbeschreibung (etwa „pewter cup“, „boy“) oder gleich einen Grund in Gegenfarbe wählen. Danach Löcher in der Maske füllen (beim vollen Becher schnitt SAM die silberne Flüssigkeit mit aus). Freigestellte Figuren und Dinge an das Licht der Szene angleichen (Helligkeit, Sättigung, Farbton) und auf dem Hintergrund ansehen; ein Junge im Studiolicht wirkte in der mondhellen Halle aufgeklebt.
4. **Messen und übergeben:** in `flaechen.json` unter `teile` je Teil Datei, Größe auf der Bühne, Drehpunkt und Anker in Teil-Pixeln (Balken: Drehpunkt in der Mitte, Haken an beiden Enden; Schale: Ring oben, Höhe der Mulde; Ständer: Drehpunkt im Kopf, Fuß), dazu die Lage des Ganzen in Ruhe und die Anschläge (wo eine Schale auf dem Tisch aufsetzt). Setz die Teile zur Probe in Ruhelage zusammen, leg sie über den alten Hintergrund und sieh nach, ob Größe, Licht und Perspektive passen.

### 5b. Dinge zum Anfassen (Steine, Kacheln, Tasten, Rädchen)
Alles im Spielbild ist ein Bild aus diesem Schritt, nicht nur, was man anfasst (gemeinsame Vorgaben, Bilder und Figuren). Es gilt diese Liste:

**Was das Programm im Spielbild zeichnen darf** (einzige Liste, gleich lautend im Bau-, Bilder- und Spielprüfungs-Skill; Team-Entscheidungen 18.11.2026 „Nichts vom Programm gezeichnet außer Animationen“ und „Mathe-Figuren wie Kreide“):
1. **Animationen und Effekte, die sich ständig ändern:** Feuer, Glut, Funken, Rauch, Dampf, Glitzer, Licht und Schatten, die bewegte Oberfläche und der Pegel einer Flüssigkeit.
2. **Texte, Zahlen und Zeichen auf Dingen**, so wie sie dort aussähen (eingraviert, gemalt, geschrieben); Text und Mathe zeichnet nie die Bild-KI.
3. **Mathe-Figuren wie Kreide:** Figuren, Skalen und Zahlenstrahle, deren genaue Maße zum Rätsel gehören, auf einem Ding, das ein Bild ist (Tafel, Pergament, Becher, Scheibe), wie mit Kreide, Tinte oder eingeritzt, im Stil des Dings.

Sonst bewegt, dreht und verdeckt das Programm nur Bilder. Alles andere im Spielbild ist ein Bild aus dem Bilder-Schritt (Hintergrund oder freigestellte Ebene), auch Gefäße, Messbecher, Scheiben, Ringe, Kacheln, Rollen und Rahmen; fehlt eines, wird es beim Bilder-Schritt bestellt, nie gezeichnet. Ausgenommen sind nur die Bedienleiste mit ihren Fenstern und Probeseiten, solange es keine Bilder im Stil des Spiels gibt (dort Platzhalter).

Für dich heißt das: Liefere jedes solche Ding als Bild. Trägt es eine Mathe-Figur oder Skala nach Punkt 3 (Messbecher mit Skala, Tafel mit Dreieck), lieferst du es ohne diese, mit einer leeren, messbaren Fläche dafür (wie eine Textfläche, Schritt 4). Dinge, die einen Effekt tragen (Fackel, Kessel), sind Bilder; den Effekt zeichnet das Programm. Jedes Ding, das man im Spielbild anfasst, bekommt ein eigenes Bild in Material, Alter und Licht der Szene (gemeinsame Vorgaben, „Alles im Bild gehört zur Welt“): Szene als Vorlage, je Sorte ein Bild auf flachem grauem Grund, freistellen wie Teile (5a). Gleiche Dinge in verschiedenen Größen (Steine mit 2 bis 9 Zacken) entstehen aus einem Bild je Sorte, das der Bau skaliert oder zuschneidet; Zahlen und Zeichen setzt das Programm darauf (eingraviert). Prüfung: das Ding auf den Hintergrund gelegt ansehen; wirkt es aufgeklebt oder zu glatt, neu.

### 6. Automatische Prüfungen je Bild

Ein Skript prüft jede Variante; eine Variante, die eine Prüfung nicht besteht, scheidet aus.
- **Format:** genau Bühnengröße.
- **Ausschnitt unverändert:** außerhalb der Zielfläche gleich dem Ausgangsbild (nach Regel 2 exakt; sonst mittlere Abweichung klein, Wert ins Protokoll).
- **Felder auf der Fläche:** jedes Feld liegt zu mindestens 95 % auf seiner Fläche (Bildtest A: ein Feld nur 14 % → verworfen). Miss dafür unabhängig: die Platte aus dem Unterschied zum Ausgangsbild, die Felder und Lücken für Rechenzeichen mit SAM; werden beide aus derselben Maske gewonnen, besteht die Prüfung immer.
- **Nichts verdeckt Tippziele:** keine Figur, kein Stimmungs-Element, keine Bedienleiste über einem Ziel.
- **Mindestgröße** nach Regel 5 für jedes Feld, jede Taste, jedes Zeichen.
- **Kein Text, keine Zahlen von der KI:** Texterkennung über neue und bearbeitete Flächen (bewährt: RapidOCR; Tesseract meldete Holzmaserung als Text). Vorher an Originalbildern mit bekanntem Text eichen; gibt es keine (neues Spiel), Prüftext in drei Größen (etwa 14, 22 und 36 px) in eine Kopie des Bildes setzen und prüfen, dass die Erkennung ihn findet. Einzelne Buchstaben findet die Erkennung oft nicht; deshalb zusätzlich in der Sichtprüfung gezielt danach suchen. Jeder Fund scheidet aus.
- **Helligkeit:** Fundstücke und Tippziele heben sich ab. Miss L* der Zielfläche gegen ihre Umgebung. Schwellen (gesetzt, nicht am iPad gemessen): L* der Fläche mindestens 30 oder mindestens 10 heller als die Umgebung, das ganze Bild im Mittel mindestens 23. Bei dunklem Stil heben sich Fundstücke durch Material und Lage ab (glänzendes Material, heller Untergrund), nicht durch einen eigenen Lichtstrahl; eigenes Licht nur, wenn das Storyboard es vorsieht, sonst wäre es ein Hinweis. **Ausnahme echte Dunkelheit:** Muss man in einem Raum Licht machen (Skill escape-game-interaktion, „Licht als Rätsel braucht echte Dunkelheit“), ist sein dunkler Zustand ein eigenes Bild: Ecken fast schwarz, nur das Nötige im schwachen Licht, und was das Licht später zeigt, ist als Umriss zu erahnen („Versteckt ja, aus dem Nichts nein“). Für dieses Bild gelten die Schwellen nicht, und es wird nicht aufgehellt; der helle Zustand nach dem Lichtmachen besteht sie, und der Unterschied ist groß. Nachbessern ohne neue KI-Bilder: eine Tonkurve auf L* fürs ganze Bild, dann nur die Ziele weich anheben, die noch nicht bestehen. Ebenen bekommen dieselbe Tonkurve wie ihr Hintergrund und werden auf ihm gemessen. Was das Storyboard absichtlich versteckt, misst du nicht; das steht dann im Protokoll.
- **Bedienleiste frei:** nichts Wichtiges des Bildes und keine Figur in den Rechtecken von `spiel/bedienung.json` (Bedienleiste und Gegenstandsleiste).
- **Gleiches Ding in allen Ansichten** (Pflicht, Team-Entscheidung 18.11.2026): Für jedes Ding, das in mehr als einer Ansicht vorkommt (Raum, Nahansicht, Leseansicht, Inventar, Abschluss), ein Seite-an-Seite-Bild und eine Liste: Gestalt, Material, Farbe und Licht, Anzahl, Lage, Zustand (etwa offen am Ende). Jede Abweichung wird behoben, bevor die Bilder an den Bau gehen. Damit es gar nicht erst abweicht: Leg zuerst das Ding in seiner größten Ansicht fest und leite die anderen daraus ab (verkleinern, in die Perspektive setzen, umfärben), statt jede Ansicht frei zu erzeugen. Das Abschlussbild zeigt den Endzustand aller Dinge (offene Türen, gelöste Rätsel).
- Texterkennung bei Ebenen mit Transparenz: auf neutralen Grund legen; kleine Bilder 2–3-fach vergrößern.

Danach wählst du je Bild die beste Variante, die alles besteht, und schaust sie dir selbst an (Bild öffnen): Stil wie Stilvorlagen und Probebilder, Licht und Perspektive stimmig, keine Fehler wie Eselsohren, verdoppelte Gegenstände oder Hinweise, die nicht im Storyboard stehen. Was dir auffällt, kommt ins Protokoll; im Zweifel neue Varianten.

### 7. Übergabe an den Bau

- **Bilder** im Ordner `bilder/fertig/` (der Bau übernimmt sie nach `spiel/assets/`), Dateinamen nach Bildschirm-ID bzw. Figur-ID; ein Hintergrund für mehrere Bildschirme nach dem ersten benannt; bearbeitete Ebenen, die eine Original-Ebene ersetzen, unter neuem Namen mit Zuordnung in `flaechen.json` (`bilder.ersetzt`, `weglassen`).
- **Flächen-Datei** `bilder/flaechen.json` mit den Abschnitten `ausschnitt` (Umrechnung alter Lagen je Bildschirm), `bilder`, `ziele`, `raetsel_im_bild` (Felder, Tippflächen, Rechenzeichen, Zoom) und `figuren`; in `ziele` je Bildschirm-ID je Ziel-ID die gemessene Fläche als Viereck `[[x,y],[x,y],[x,y],[x,y]]` (Ecken geordnet) oder Rechteck, in Bühnenpixeln; bei Rätseln im Bild je Feld und je Rechenzeichen.
- **Figuren:** je Figur Posen, Anker, Größe je Szene, erlaubte Bereiche.
- **Bildprotokoll** `bilder/bildprotokoll.md`: je Bild Art, Quelle, Modell, Prompt, Varianten, Prüfwerte, gewählte Variante und Grund, Kosten; Modelle mit Link auf die Nutzungsbedingungen.
- **Offen:** alles, was du nicht entscheiden durftest.

## Anhang: Nachbau alter Editor-Spiele

- Normalfall ist **übernehmen**. Viele Editor-Bilder sind größer als der damals sichtbare Ausschnitt: erst zuschneiden, erst dann erweitern.
- Mathe, Buchstaben und Text in alten Bildern bleiben Originalpixel. Nachgezeichnet wird nur, was der Hauptagent mit Freigabe 2 freigegeben hat (Storyboard-Skill N4).
- **Tippflächen und Lagen:** Wo das Storyboard „genau aus `layout.json`“ sagt, gelten die alten Lagen (umgerechnet in Bühnenpixel des neuen Ausschnitts); die Flächen-Datei übernimmt sie, statt nachzumessen. Für neue Rätsel im Bild (Kennzeichen „Inszenierung (neu)“) gilt Schritt 4.
- Alte Objekte, die im Editor eigene Ebenen waren, bleiben eigene Ebenen.
- Neue Bilder und Flächen passen sich den alten an (Stilvorlagen = alte Bilder, Stilleitfaden).

## Was die Läufe gezeigt haben

- Bildtest A (Kofferschloss): Die KI hält geplante Pixel-Lagen schlecht ein (Seedream bis 34 px); Nano Banana 2.1 traf 0–4 px. Freie Platzierung wirkt natürlicher und wird nachgemessen. Eine leere Platte mit vom Programm gesetzten Feldern ist exakt; Passprüfung fand ein Eselsohr.
- Bildtest A, freie Platzierung: Die Fenster wurden nur 53–74 px groß – zu klein fürs iPad. Daraus: Mindestgröße als Pflicht, Lösung je Szene frei (Nahansicht oder größeres Objekt).
- Bildtest B: Erweitern oben/unten ändert die Mitte kaum und ist nahtlos; neue Szenen mit drei Stilvorlagen passen; eine Katze bleibt über Szenen gleich, wenn ihre Merkmale groß sind; ins Hintergrundbild gebacken landete sie auf dem Schloss.

- Gegentrank, Anspielen 18.11.2026 (Bilder statt Programmzeichnungen):
  - **Genaue Geometrie** (Ring mit N Feldern, Zifferblatt, Zahnrad): eine genaue Skizze nach den Maßen des Codes als einziges Eingangsbild geben, danach ohne KI messen und radial wie im Winkel auf die Soll-Geometrie ziehen. Der Prompt allein hält Maßstab und Mittelpunkt nicht.
  - **Anzahl immer zählen** (Stege, Zacken, Felder), per Helligkeitsprofil mit Mindesthöhe der Spitzen; eine Variante hatte 23 statt 20.
  - **Ränder radial nachmessen:** Die KI verbreitert gern Ränder nach innen; ein Kreis um den Umriss zeigt das nicht.
  - **Ebenen, die sich drehen,** bekommen weiches Licht von vorn, sonst dreht sich das eingebackene Licht sichtbar mit.
  - **Teilflächen ersetzen, wo Licht hineinfällt:** Maske nach außen weiten und weich machen, Lichteinfall großzügig erlauben; eine harte Grenze schneidet Lichtstrahlen ab, ein zu enger weicher Rand lässt das Alte durchscheinen.
  - **Die Vorlage bestimmt den Blickpunkt:** Ein fremder Raum als Stilvorlage ergab beim Spalt einen waagrechten Gang. Besser die beste Variante gezielt bearbeiten.
  - **Leseansichten:** Pergament auf grauem Grund lässt sich sauber freistellen; Schreibfläche aus der Maske messen und mit Probetext in den Schriftgrößen des Baus prüfen.

## Offene Lücken

- Noch in keinem fertigen Spiel erprobt; Läufe: Probebilder Pythagoras Kapitel 1, Bilder des Gegentranks (Anspielen, 18.11.2026).
- Die Schwellen der Prüfungen (Abweichung, 95 %) sind gesetzt, nicht gemessen.
- Die Schwellen der Helligkeitsprüfung sind gesetzt, nicht am iPad gemessen.
- Animierte Figuren (mehr als Posen und Verschieben) sind noch nicht erprobt.
- Erster Lauf (Probebilder Pythagoras Kap. 1): 17 Lücken, behoben in v0.2 (Eingriffsprotokoll Nr. 1). Nicht in diesem Lauf erprobt: Nachfärben von Inhaltsfarben, Tippflächen größer als das Feld.
