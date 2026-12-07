# Anhang Werkzeuge: Arbeitsordner, Stand, Befehle, Messungen, Skripte, Testlink, Video, frische Agenten

Gehört zu `SKILL.md` (escape-game-spielpruefung, Arbeitsfassung v0.4.11, Stand 18.11.2026). Grundlage ist der Bau-Skill `escape-game-bau-frei` und für die Technik die Anlage PLATTFORM.md (Begriffe `dist/` und `dist-test/`: `SKILL.md`, Absatz „Plattform“). `<make-game>` ist der Ordner des Skills `make-game` (neben dem Ordner dieses Skills) mit `tools/doctor.mjs` und `tools/preview.mjs` (Abschnitte „Was du ablieferst“, „Testhilfe“, „Aufbau des Codes“, „Prüfen“). Widerspricht dieser Anhang ihm, ist das eine Lücke (Grundsatz 10).

`<id>` ist die Spiel-ID, `<projekt>` der Spielordner `spiele/<id>/` (git-Wurzel des Spiels), `<W>` der Arbeitsordner (frei wählbar außerhalb von `<projekt>`; in den Beispielen `/tmp/pr-<id>`), `<pruef>` der Prüfordner `<W>/spielpruefung/<id>-<JJJJ-MM-DD>` (bei Kurzprüfung `…-kurz`; gibt es den Namen in `<projekt>/spielpruefung/` schon, `-2`, `-3` anhängen). Alle Befehle laufen in `<W>`, nie im Projektordner (dort arbeiten andere Agenten).

## 1 Arbeitsordner und Stand (Prüfleiter, vor allem anderen)

```
git -C <projekt> worktree add /tmp/pr-<id> <commit des Baus>
mkdir -p <pruef>/{rollen,bilder,skripte,werkzeuge,auszuege}
```

**Stand** (R1 Schritt 1 legt ihn an, sonst niemand):
```
node <make-game>/tools/doctor.mjs spiel > <pruef>/werkzeuge/doktor.txt     # muss „ready to upload“ melden
# Spielfassung dist/: was die Plattform ausliefert
rsync -a --delete --exclude puzzles.json --exclude characters.json --exclude meta.json --exclude 'tests/' --exclude '*.md' spiel/ dist/
# Hash über spiel/ (gleich im Bericht des Baus, wenn er einen nennt):
echo "spiel $(cd spiel && find . -type f -print0 | sort -z | xargs -0 sha256sum | sha256sum | cut -c1-64)"
```
- In `stand.txt`: Spiel-ID, Commit des Arbeitsordners, Hash über `spiel/`, Version des Spiel-Doktors, `gameId` und `versionId` der hochgeladenen Version (aus `BERICHT.md`, bestätigt mit `get_version_status`), Datum und Uhrzeit, Stand von Storyboard und Szenenliste (Datei, Commit, Prüfsumme der Datei), bei Kurzprüfung Commit und `versionId` des vorigen Stands.
- Stimmt die hochgeladene Version nicht mit dem Commit überein (Bericht des Baus nennt eine andere, oder `get_version_status` kennt sie nicht): nicht prüfen, dem Hauptagenten melden.
- Ab „Stand fertig“ ändert niemand mehr etwas. Jeder Auftrag außer R1 Schritt 1 sagt das.
- Am Ende der Prüfung: Hash über `spiel/` erneut, gleich `stand.txt`.
- **Ablage:** Nach den Berichten den Prüfordner ohne Bildschirmfotos und Videos in den Spielordner kopieren:
  ```
  mkdir -p <projekt>/spielpruefung && cp -a <pruef> <projekt>/spielpruefung/
  find <projekt>/spielpruefung/<prüfordnername> \( -name '*.png' -o -name '*.jpg' -o -name '*.mp4' -o -name '*.webm' \) -delete
  ```

**Spielstände für die Spielrollen** (R2, R4, R5, R8, R10, Gegenprobe): per Skript Breitensuche über `logik.js`; je Szene der erste erreichte Stand (Szene über `__spiel.laden(stand)` und `__spiel.szene()` in der Testfassung) nach `<pruef>/staende-<id>.json`. Nur die Stände, nie der Weg dahin.

**Unterschied seit der letzten Prüfung** (Kurzprüfung): `git diff --stat <alter commit> <commit> -- spiel/`, dazu per Skript `texts/*.json` je Schlüssel, `puzzles.json` je Rätsel (Lösung, Hilfen, `unlock`), `characters.json`, `assets/` je Datei per Prüfsumme und `src/logik.js` (`start`, `aktionen`). Die Liste der geänderten Szenen, Rätsel, Texte, Hilfen, Freischaltungen, Bilder und Code-Teile bestimmt mit der Tabelle in `SKILL.md` (Kurzprüfung), welche Rollen laufen.

## 2 Server, Prüfskripte und eigene Skripte (R1 und alle Rollen mit Browser)

Jede Rolle mit Browser hat ihren eigenen Port und Lauf-Ordner:

| Rolle | Port | LAUF |
|---|---|---|
| Prüfleiter | 4180 | `/tmp/pr-<id>-leiter` |
| R1 … R10 | 4180 + Nummer (R1 4181, R10 4190) | `/tmp/pr-<id>-r<n>` |
| Gegenprobe 1–4 | 4191–4194 | `/tmp/pr-<id>-gp<n>` |

Vorweg je Rolle:
```
export LAUF=/tmp/pr-<id>-r1 PORT=4181; export URL=http://localhost:$PORT/; mkdir -p $LAUF
node <make-game>/tools/preview.mjs spiel --port $PORT --state $LAUF/state.json > $LAUF/server.txt 2>&1 &   # Testfassung; Stand der Plattform: curl ${URL}__preview/status
```
- Befehle aus `pruefung/BEFEHLE.md` immer mit deinem Port. Ein Befehl ohne deinen Port spricht womöglich einen fremden Server an.
- Was als grün gilt, steht in `BEFEHLE.md`. Fehlt das: Befund an den Bau.
- Browser einmalig einrichten: `npx playwright install webkit chromium` im Arbeitsordner (nimmt die Playwright-Version aus `package-lock.json`, falls der Bau eine hat).
- Das Spiel läuft im Rahmen `[data-testid="code-game-frame"]` der Vorschau: `window.__spiel` liest du in diesem Rahmen (`page.frameLocator` bzw. `page.frames()`), und Bühnenpunkte rechnest du vom Ursprung der Bühne im Rahmen plus Ursprung des Rahmens um (§4). Neu laden heißt den Rahmen neu laden wie die Plattform (`page.reload()` lädt die ganze Vorschau; der Stand kommt aus `--state`).
- Die Vorschau gibt mit `GET ${URL}__preview/status` den Stand der Plattform: Rätsel (`status`, Versuche, freigegebene und gezeigte Hilfen), eigene Ereignisse, Abschluss.
- Die Läufe dauern Minuten. Im Hintergrund starten, Ausgabe in `<pruef>/werkzeuge/<name>.txt`.

**Eigene Skripte von R1** (`<pruef>/skripte/r1-*.mjs`, Node und Playwright, nur `spiel/src/logik.js`, `window.__spiel` und `/__preview/status`):
- *Breitensuche:* vorher `L.einrichten({testwerte})` mit dem Inhalt von `spiel/tests/testwerte.json` (Bau-Skill, „Aufbau des Codes“); Eingaben tragen `richtig` aus den Testwerten. Warteschlange ab `start()`; je Stand alle `aktionen(stand)`, `await ausfuehren(…)` (darf asynchron sein), Stand als JSON-Text merken (gleicher Text = gleicher Stand); exportiert `logik.js` `kernSchluessel(stand)`, nimm stattdessen dessen Ergebnis als Kennung des Stands (Zähler und Uhren machen den JSON-Text sonst endlos verschieden). Nach jedem Schritt `JSON.parse(JSON.stringify(neu))` mit `neu` vergleichen. Sackgassen: alle Stände, von denen kein Weg zu einem Stand mit `ziel(stand)` führt (rückwärts über die gemerkten Kanten). Gelöste Rätsel und offene Freischaltungen liest du mit `geloest(stand)` und `offen(stand)` aus `logik.js` (Kennungen der Szenenliste). KI-Figuren durchläufst du über alle Marken von `ki_urteil`.
- *Logik gegen Darstellung:* Den Lösungsweg aus der Breitensuche im Browser nachspielen. Je Aktion das Rechteck aus `__spiel.ziele()` mit dem Maßstab der Bühne in Bildschirmpunkte umrechnen (§4) und dort tippen (`page.touchscreen.tap` in WebKit mit `hasTouch`, sonst `page.mouse.click`), ziehen mit `page.mouse` bzw. Touch-Ereignissen, eingeben über die Tastatur des Spiels. Danach `__spiel.stand()` mit `ausfuehren(vorher, aktion)` vergleichen.
- *Neuladen:* `page.reload()` 20, 150 und 600 ms nach der lösenden Handlung; danach `__spiel.stand()` und `__spiel.szene()` mit den Werten vor dem Neuladen vergleichen und das Spiel bis zum Ende weiterspielen. Spielzeit: `__spiel.spielzeit()` vor dem Neuladen, 60 s warten, neu laden, Wert muss um die Wartezeit größer sein. Nach dem Abschluss: Endzeit aus `__spiel.spielzeit()` merken, warten, neu laden, Endzeit gleich.
- *Ohne Netz:* Spiel laden, warten, bis nichts mehr lädt (`page.waitForLoadState('networkidle')`), dann `context.setOffline(true)` und durchspielen. Jede Anfrage mitschneiden (`page.on('request')`); nach dem Vorladen nur Anfragen an die Chat-Adresse.
- *Anfrage des Chats* (R1, R6, R8): Was an `game.ai.chat` ginge, liefert `__spiel.kiAnfrage(figur, frage)`. Die Vorschau antwortet mit einem festen Testsatz; mitschneiden lässt sich die Anfrage nicht (sie geht über das SDK an die Plattform, nicht ins Netz). Prüf im Code, dass das Spiel genau `kiAnfrage` an `game.ai.chat` gibt.

**Bildschirmfotos kontrollieren** (R1, vor der Weitergabe an R7). Fotos je Szene mit einem Skript, das den Stand lädt (`__spiel.laden`) und abbricht, wenn `__spiel.szene()` nach 15 s nicht die Szene ist. Dann per Skript:
1. Zahl der Fotos = Zahl der Szenen in `staende-<id>.json`.
2. Keine zwei Fotos byte-gleich (`sha256sum $LAUF/fotos/*.png | sort | uniq -D -w64` ohne Ausgabe).
3. Drei Fotos ansehen: zeigt jedes die Szene seines Dateinamens?
Schlägt 2 oder 3 fehl, sind die Fotos ungültig; Fehler im Skript suchen und neu aufnehmen.

## 3 Prüfstellen aufrufen (R3)

Zwei Prüfstellen:
```js
// <pruef>/skripte/r3-mathe.mjs, Aufruf: node <pruef>/skripte/r3-mathe.mjs
import { readFileSync } from 'node:fs';
import * as L from '../../../spiel/src/logik.js';   // Pfade an den Prüfordner anpassen
const lies = p => JSON.parse(readFileSync(new URL(p, import.meta.url)));
L.einrichten({ testwerte: lies('../../../spiel/tests/testwerte.json') });
// Stand, in dem das Rätsel aktuell ist: per Breitensuche ab L.start()
// je Testwert: L.ausfuehren(stand, {art: 'eingabe', raetsel: '<kennung>', wert, richtig}) → gelöst ja/nein
```
- Zweite Prüfstelle ist die Antwortprüfung der Plattform: die lokale Vorschau prüft gegen `spiel/puzzles.json` genau wie die Plattform (gleiche Normalisierung, Zahlen, Toleranz). Je Kandidat: Stand vor dem Rätsel laden (`__spiel.laden`), den Kandidaten über die echte Eingabe des Spiels tippen, dann `GET /__preview/status` → `puzzles.<id>.status` (`solved` oder nicht). Nach einem angenommenen Kandidaten die Vorschau mit einer neuen, leeren `--state`-Datei neu starten (der Fortschritt der Plattform bleibt sonst gelöst). Beide Prüfstellen müssen dasselbe annehmen; dazu gleichst du `tests/testwerte.json` mit `puzzles.json` ab.
- Prüf die Kandidaten so, wie man sie tippt (`"132,30"`, `" 132.3 "`).
- Vergleiche die angenommenen Kandidaten mit der Liste, die du aus `loesung.schreibweisen` und `toleranz` selbst gerechnet hast.

## 4 iPad-Format und Mindestmaße (R1, R4, R8, R10)

- **Kleinstes iPad** (iPad mini quer mit Safari-Leisten) nach dem Bau-Skill (Grundregeln, „iPad“): iPad mini 5: 1024 × 658, iPad mini 6: 1133 × 634 CSS-Punkte. Beide als `viewport` mit `hasTouch: true`, `isMobile: true` in WebKit.
- **Mindestmaße** in Bühnenpunkten bei 1280 × 960, nur aus dem Bau-Skill: Tippziel 98 (1 cm), Abstand 20 (2 mm), Lesetext 26 (17 pt), Rätselzeichen 37 (24 pt).
- **Maßstab der Bühne:** s = Breite der Bühne in CSS-Pixeln / 1280 (`getBoundingClientRect()` des Bühnen-Elements). Bildschirmpunkt = Bühnenpunkt × s + Ursprung der Bühne.
- **Ziele:** `__spiel.ziele()` liefert Kennung, Art und Rechteck in Bühnenpunkten, also ohne Umrechnung gegen 98 prüfen. Abstand: für jedes Paar gleichzeitig bedienbarer Ziele der kleinste Abstand der Rechtecke; Überlappung zählt als 0.
- **Im gerenderten Bild:** je Stand ein Bildschirmfoto mit den Rechtecken aus `ziele()` eingezeichnet und ansehen: liegt jedes Rechteck auf dem gezeichneten Ding? Frei antippbar: in einer Kopie des Stands auf Mitte und vier Punkte 10 % innerhalb der Ecken tippen; danach muss `stand()` die Aktion zu diesem Ziel zeigen.
- **Schrift:** je sichtbares Textelement `parseFloat(getComputedStyle(el).fontSize) / s` in Bühnenpunkten. Text, der nicht im DOM steht (Canvas, Bild), misst du im Bildschirmfoto (Höhe der Großbuchstaben gegen einen Text bekannter Größe).
- **Kunstsprache** (R8): Kopie der Testfassung nach `$LAUF/lang/` und `$LAUF/kurz/`; in der Kopie jeden Wert in `texts/<sprache>.json` per Skript verlängern (jeder Text +40 %, gleiche Wortlängen) bzw. auf die Hälfte kürzen; Zahlen bleiben. Liegen die Texte in der Testfassung nicht als eigene Datei vor, ersetzt du sie in der Kopie dort, wo sie stehen. Die Kopie mit eigenem Server ansehen.

## 5 Antwortraum schätzen (R9)

Je Rätsel die Zahl der Eingaben, die die Bedienung zulässt (Felder, Kacheln, Räder, Punkte: aus dem Auszug „Bedienung je Rätsel“):
- Zahlenschloss mit n Rädern zu je 10 Ziffern: 10ⁿ.
- Buchstaben- oder Kachelschloss: (Zahl der Kacheln) hoch (Zahl der Felder), bei Kacheln ohne Zurücklegen entsprechend weniger; prüft das Spiel Zeile für Zeile mit eigener Rückmeldung, dann Summe der Zeilen statt Produkt.
- Auswahl (Punkt wählen, Weg wählen): Zahl der wählbaren Möglichkeiten.
- Zahleneingabe: alle Werte von 0 bis zur nächsten Zehnerpotenz über der Lösung, in der Schrittweite der Antwortform. Beispiel: Lösung 132,3 mit einer Nachkommastelle → 0 bis 1.000 in Schritten von 0,1 → 10.001. Lässt die Bedienung ein Minus zu, zählen die negativen Werte mit.
- Freitext an eine KI-Figur zählt nicht (kein Antwort-Schloss); Freischaltungen hinter einem Tor bekommen keine Ampel.

Freischaltung = Produkt über alle Rätsel, deren Lösung sie braucht (das Rätsel mit diesem Eintrag in `schaltet_frei`; beim Sammelschloss alle Rätsel in `braucht`). Ampel: grün ≥ 100.000, gelb 1.000–99.999, rot < 1.000. Schreib je Freischaltung: Rätsel, Möglichkeiten je Rätsel mit Begründung, Produkt, Ampel, Zeit.

Ausgeliefert wird `dist/` (die Dateien von `spiel/` ohne `puzzles.json`, `characters.json`, `meta.json`, `tests/`, `*.md`). R9 prüft genau diese Dateien.

**Probe-Skript** (Zeit messen; für eine rote Freischaltung freiwillig ganz durchprobieren, zeigt die Grenze ehrlich): ein Playwright-Skript, das in der lokalen Vorschau Kandidaten über die Eingabe des Spiels probiert und die Plattform prüfen lässt (§3, zweite Prüfstelle). Zeit zum Durchprobieren = Möglichkeiten / gemessene Versuche je Sekunde. Die Plattform zählt jeden Versuch in der Statistik der Lehrkraft; das Probieren wäre dort sichtbar (im Bericht vermerken). Nur im Prüfordner, Ergebnis nur als Zeit und „gefunden ja/nein“ in den Bericht, nie die Lösung.

## 6 Warte-Team und Rate-Team (R5)

Playwright-Skript gegen die Testfassung (Port und `URL` wie in §2) mit `__spiel.tempo(20)`. Zeit in Spielsekunden: Echtzeit × 20. Wer Darstellung oder Dauer einer Rückmeldung ansieht, nimmt `tempo(1)`.
- **Warte-Team:** Spielstand vor dem Rätsel herstellen (`__spiel.laden` mit einem Stand aus `staende-<id>.json` oder der Breitensuche), Rätsel aktuell machen (das Ziel berühren, das die Aufgabe startet), dann in Schleife: liegt eine Hilfe bereit (neue Stufe in `__spiel.hilfen()`; eine Hilfe in der Welt mit Hilfe-Kennung `<nr>-h<stufe>` in `__spiel.ziele()`), holt das Warte-Team sie so, wie eine Gruppe es täte: die helfende Figur antippen und eine kurze Frage tippen (ohne Netz: „Hilfe zeigen“ antippen), einen Tipp-Knopf antippen, eine Hilfe in der Welt ansehen oder öffnen; Text speichern. Die helfende Figur zeigt von selbst nichts an; darauf wartet das Skript nicht. Sobald ein geöffneter Text so viel enthält, dass die Eingabe ohne Rechnen folgt (Urteil des Agenten, mit Begründung), eingeben und Zeit nehmen. Kommt das nie: Warte-Team löst nicht (gut).
- **Rate-Team:** wie oben, aber zusätzlich nach Strategie raten: Kandidaten aus der Antwortform, Reihenfolge nach der besten Strategie mit den Rückmeldungen des Spiels (die echten Texte nach jedem Versuch lesen), Handgriff-Zeiten des Storyboard-Skills als Echtzeit je Versuch anrechnen.
- Vergleich je Rätsel mit `zeit_min` (Denken). Tabelle: Rätsel | Denken (min) | Warten (min) | Raten (min) | erfüllt ja/nein.

## 7 Testlink für Freigabe 3

Nur der Prüfleiter. Nichts neu hochladen, nichts veröffentlichen. Der Testlink ist die Vorschau der hochgeladenen Version auf der Verwaltungsseite (`manageUrl`, aus `BERICHT.md`). Fehlt er, Befund an den Bau.

Mit der MCP-Verbindung `exit-games` (Skill `publish-game`):
- `get_version_status` mit `gameId` und der `versionId` aus `stand.txt`: Zustand `ready` oder `needs-review` (nicht `blocked`), `playthrough` `passed`. Bei `not-run`: `run_playthrough`. Ergebnis in `stand.txt`.
- Hat der Bau nach `stand.txt` eine neuere Version hochgeladen, nennt der Teambericht trotzdem genau die geprüfte `versionId`; nur sie wird nach Freigabe 3 veröffentlicht.
- Ein Mitglied des Arbeitsbereichs öffnet den Testlink, startet das Spiel und stellt jeder KI-Figur eine Frage (die Vorschau braucht eine Anmeldung; Agenten ohne Anmeldung vermerken das im Teambericht).
- Der Testlink ist intern. Er ist nicht für Klassen.

## 8 Video

Ziel: höchstens 5 Minuten, MP4 (H.264, AAC), Bild im iPad-Format (4:3) mit Streifen für die Kapitelzeile darunter, Ton = Sprecher (die Aufnahme nimmt keine Spielgeräusche auf; dass Töne da sind und passen, prüft R4).

1. **Drehbuch** (`<pruef>/video/drehbuch.json`): die Punkte 1–6 aus `SKILL.md` als Liste von Abschnitten (mit Intro-Video: Startbildschirm, „Spiel beginnen“, Video gekürzt mit Untertiteln an; Finale mit Abschlusskarte und gebrauchter Zeit) mit Spielstand, Aktionen (Kennungen der Ziele), Fehlweg, Hilfe, Lösung, Kapiteltitel. Fehlwege und Hilfen aus der Szenenliste nehmen.
2. **Vorlauf:** Testfassung mit `tempo(1)` spielt das Drehbuch einmal und speichert je Aktion den Bildschirmpunkt (Rechteck aus `__spiel.ziele()`, umgerechnet nach §4).
3. **Aufnahme (ohne KI):** die lokale Vorschau (die Testhilfe stört die Aufnahme nicht; aufgenommen wird nur der Spielrahmen), Playwright-Kontext mit `viewport` 1024 × 768 und `recordVideo: { dir, size: {width: 1024, height: 768} }`. Das Skript tippt die Punkte aus dem Vorlauf. Finger sind im Video nicht zu sehen; deshalb vor jedem Tipp 1 s Pause, damit man sieht, was passiert. Ob jedes Rätsel so bedienbar ist (Ziehen, Tastatur), ist zu erproben.
4. **Aufnahme der KI-Gespräche:** im internen Testlink (Spielmodell), Bildschirmaufnahme des Browsers, je Figur zwei bis drei Fragen.
5. **Schnitt mit ffmpeg:** Wartezeiten und Laufwege schneiden (`-ss`/`-to` je Abschnitt, dann `concat`), Szenen nicht beschleunigen. Kapitelzeile mit `drawtext` in einem eigenen Streifen unter dem Spielbild: das Video vorher mit `pad` auf 1024 × 832 erweitern (64 Punkte dunkler Rand unten), dort weiß; nie über dem Spielbild. Länge prüfen mit `ffprobe`; über 5 Minuten: siehe 5a.
5a. **Sprecher:** Sprechertext je Abschnitt des Drehbuchs (`sprechertext.json`), Zahlen ausgeschrieben. **Stimme:** eine deutsche Sprachausgabe, ruhig und gut verständlich, etwa 5 % langsamer als normal, deren Lizenz die Nutzung erlaubt (vor dem ersten Einsatz prüfen und im Bericht vermerken); eine kostenpflichtige Stimme nur, wenn gewerbliche Nutzung erlaubt ist. Standard: lokal und kostenlos mit Piper, Stimme „de_DE-thorsten-high“, `length_scale` 1,05. Die Stimme wird je Abschnitt als eigene Tondatei erzeugt und mit ffmpeg unter das Bild gelegt. Bild an den Sprecher anpassen: Braucht ein Abschnitt länger als seine Szene, hält das Bild am Ende des Abschnitts an, bis der Sprecher fertig ist; nie mitten in einer Bewegung anhalten. Über 5 Minuten: erst Wege und Pausen kürzen, dann Sprechertext kürzen, dann Beispiele für Fehlwege und Hilfen streichen – nie ein Rätsel.
6. **Ablage:** `<pruef>/video/freigabe3-<id>.mp4`, Kapitel mit Zeitmarken in `kapitel.txt`.
7. **Durchsicht:** Standbilder alle 15 s (`ffmpeg -vf fps=1/15`) an den Video-Agenten (`anhang-rollen.md`).

Für die Freigabeseite braucht das Video einen Weg auf die Seite (Beispiel für Claude: Asset-Upload eines Artifacts mit der Fähigkeit `assets`). Das veröffentlicht der Hauptagent; dieser Weg ist noch nicht erprobt.

## 9 Frische Agenten über die Kommandozeile

Nur, wenn du kein Agent-Werkzeug hast.

**Allgemein:** Starte jede Rolle als eigenen Prozess eines Agenten ohne Vorwissen, im Arbeitsordner `<W>`, mit ihrem `AUFTRAG.md` als einziger Eingabe, ohne Rückfragen, mit Lesesperren auf alles außerhalb ihres Auszugs, mit Zeitlimit und mit Ausgabe in eine Datei. Modelle nach `SKILL.md` („Modelle“).

**Beispiel für Claude Code** (der Rest dieses Abschnitts), erprobt in der Kurzprüfung `pythagoras-k1` (01.11.2026).

> **Warnung.** Der Agent läuft ohne Rückfrage (`--permission-mode dontAsk`) und hat Bash. Er kann im Arbeitsordner alles, was die Kommandozeile kann, auch löschen und git benutzen. Deshalb nur im eigenen Arbeitsordner `<W>` starten, nie im Projektordner, und nie Zugangsdaten in den Auftrag schreiben. **Die Lesesperren gelten nur für die Datei-Werkzeuge (Read, Edit, Write, Glob, Grep), nicht für Bash und git.** Die Unabhängigkeit hängt also an der Anweisung im Auftrag; im Bericht steht „Lesesperren, nicht dicht für Bash/git“.

**Sperren je Rolle** (`<pruef>/auszuege/settings-<rolle>.json`):
```json
{ "permissions": { "deny": [
  "Read(/<projekt>/**)",
  "Read(//tmp/pr-<id>/BERICHT.md)",
  "Read(/<Ordner dieses Skills>/**)",
  "Read(/<Ordner von Storyboard, Szenenliste, Nachbau-Unterlagen>/**)",
  "Read(//tmp/pr-<id>/spielpruefung/<prüfordnername>/auszuege/<andere rolle>/**)",
  "Read(//tmp/pr-<id>/spielpruefung/<prüfordnername>/rollen/<andere rolle>/**)"
] } }
```
- Pfade in `<…>` sind absolut; mit dem Schrägstrich davor ergibt das `//…`.
- Was die Rolle laut „bekommt nicht“ nicht sehen darf, kommt dazu (etwa `spiel/**` für R9; `spiel/src/logik.js`, `spiel/puzzles.json` und `spiel/tests/**` für R4 und R10).
- **Eine Lesesperre auf einen Ordner sperrt dort auch das Schreiben.** Deshalb schreibt jede Rolle nur in ihren eigenen Ordner `<pruef>/rollen/<rolle>/` (dazu `skripte/`, `bilder/<rolle>/`, `werkzeuge/`), und du sperrst nur die Ordner der anderen Rollen, nie `rollen/` als Ganzes.

**Aufruf** (im Hintergrund, eine Zeile je Rolle):
```
cd /tmp/pr-<id> && timeout <minuten>m claude -p "$(cat <pruef>/auszuege/<rolle>/AUFTRAG.md)" \
  --model sonnet \
  --strict-mcp-config --no-chrome \
  --permission-mode dontAsk \
  --allowedTools Bash Read Write Edit Glob Grep \
  --disallowedTools Skill WebFetch WebSearch \
  --settings <pruef>/auszuege/settings-<rolle>.json \
  --output-format stream-json --verbose \
  > <pruef>/werkzeuge/agent-<rolle>.jsonl 2>&1
```
- `--model`: `opus` für R3, `sonnet` für den Zweitlauf R3b und alle anderen Rollen, `haiku` für den Ersatz im Verratstest (`SKILL.md`, Modelle).
- `timeout`: die Zeit der Rolle aus `SKILL.md` (Kurzprüfung) plus 5 Minuten. Endet der Agent durch `timeout`, steht das im Bericht; was fehlt, ist „nicht geprüft“.
- Die Rollen erben die Sitzungs-ID des Prüfleiters (`CLAUDE_CODE_SESSION_ID`). Einen Agenten gezielt fortsetzen (`--resume`) geht deshalb nicht. Zweite Schritte (R1 Schritt 2, R6-Bewerter) laufen als neuer frischer Agent mit dem Bericht des ersten Schritts.
- Fertig ist eine Rolle, wenn ihr Bericht in `rollen/<rolle>/` liegt. Fehlt er, Bericht aus der letzten Antwort in `agent-<rolle>.jsonl` übernehmen und vermerken.
