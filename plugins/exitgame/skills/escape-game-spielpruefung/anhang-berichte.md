# Anhang Berichte: Vorlagen

Gehört zu `SKILL.md` (escape-game-spielpruefung, Arbeitsfassung v0.4.11, Stand 18.11.2026). Alle Berichte liegen im Prüfordner `spielpruefung/<id>-<JJJJ-MM-DD>/` (Kurzprüfung `…-kurz/`, weitere am selben Tag `-2`, `-3`), Rollenberichte in `rollen/<rolle>/`; am Ende kommt der Prüfordner ohne Bildschirmfotos und Videos nach `spiele/<id>/spielpruefung/`.

## 1 Rollenbericht (jede Rolle)

Diese Vorlage kommt als `vorlage-rollenbericht.md` in jeden Auszug (ohne die Codeblock-Zeichen, damit die Überschriften erhalten bleiben).

```
# R<n> <Name der Rolle>: <Spieltitel>
Stand: Spiel-ID, Commit, versionId der geprüften Version, Hash über spiel/ (aus stand.txt)
Geprüft am, Modell, Dauer (Zeit der Rolle eingehalten: ja / nein)
Unabhängig: ja / nein (Grund); über die Kommandozeile: „Lesesperren, nicht dicht für Bash/git“
Bekommen: Liste der Dateien des Auszugs, dazu was der Prüfleiter nachgereicht hat

## Ergebnis
Tabelle: Prüfpunkt | Ergebnis (bestanden / Befund / nicht geprüft) | Beleg

## Befunde
Tabelle: Nr (R<n>-01 …) | Schwere-Vorschlag | Wo (Szene, Ziel, Rätsel, Textschlüssel) | Ist | Soll (mit Fundstelle) | Beleg

## Prüfskript übersieht
Fälle, in denen ein Prüfskript des Baus grün meldet, der Fehler aber besteht, mit kleinstem Beispiel; dazu Prüfskripte, die der Bau-Skill verlangt und die fehlen.

## Nicht geprüft
Was und warum (auch: Zeit abgelaufen).

## Nicht fällig
Einträge, die laut `BERICHT.md` noch nicht gebaut sind oder bei denen das unklar ist (kein Befund).

## Lücken dieses Skills
Wo der Auftrag nicht reichte, du raten musstest oder ein Befehl nicht ging.
```

## 2 Teambericht (Freigabe 3)

Höchstens eine Seite. Alltagssprache, kurze Sätze. Keine Dateipfade, keine Fachwörter der Programmierung („Prüfsumme“ heißt hier „Schutz der Lösungen“). Keine Liste aller Befunde: Das Team sieht nur, was es wissen muss.

```
# <Spieltitel>: Prüfbericht für Freigabe 3
Stand vom <Datum>.

## Urteil
Ein Satz: bereit für Freigabe 3 / nicht bereit, weil …

## Was geprüft wurde
- Läuft das Spiel ohne Hänger bis zum Ende, auch bei ungewöhnlichen Wegen und nach Neuladen? ja/nein
- Steht im Spiel genau das, was im Storyboard steht, und nichts dazu (keine zusätzlichen Hilfen, Markierungen, Texte)? ja/nein
- Stimmt die Mathematik (nachgerechnet)? ja/nein
- Kommen die Hilfen zur richtigen Zeit? Ist Abwarten oder Raten nie schneller als Nachdenken? ja/nein
- Verraten die KI-Figuren keine Lösungen? (geprüft mit dem Modell, das im Spiel antwortet / mit einem Ersatzmodell) ja/nein
- Antwortet die helfende Figur nur, wenn man sie fragt (auch ohne Internet erst auf „Hilfe zeigen“)? ja/nein
- Gibt es „Neu starten“, zeigt der Abschluss die gebrauchte Zeit, und beginnt ein neuer Stand von vorn? ja/nein
- Passen die Bilder zum Stil, ohne Schrift von der Bild-KI? ja/nein
- Ist alles groß genug auf dem kleinsten iPad (gerechnet, nicht am Gerät)? ja/nein
- Sind die Lösungen gegen Auslesen geschützt? ja/nein, dazu die Ampel in einem Satz (gibt es eine Lösungsstufe: „Deren Text enthält die Lösung, das ist bewusst so.“; gibt es ein Tor: „Was hinter dem Gespräch mit … liegt, ist nicht geschützt, das ist bewusst so.“; gibt es ein Rätsel, das man durch Handeln löst: „Was danach kommt, ist schon ab dem Rätsel davor lesbar, das ist bewusst so.“)
- Läuft das Spiel nach dem Laden ohne Internet? ja/nein
- Verträgt das Spiel längere Texte (für spätere Übersetzungen)? ja/nein

## Was nicht geprüft wurde
Ehrlich, je ein Satz. Immer dabei: kein Test auf einem echten iPad.

## Was offen bleibt
Höchstens fünf Punkte, je ein Satz mit Grund (z. B. „Der Code 72 lässt sich leicht durchprobieren; so war es im Original, und es bleibt so.“).

## Was der Hauptagent für dieses Spiel entschieden hat
Je eine Zeile: Entscheidung und Grund.

## Fragen an euch
Nur Fragen, die alle Spiele betreffen. Sonst: „keine“.

## Testlink und Video
- Testlink: <Link> (nur für euch, nicht für Klassen)
- Video: <Länge> Minuten. Kapitel: 0:00 Einstieg, … Worauf ihr achten könnt: Fühlt es sich an wie das Spiel aus dem Storyboard? Ist etwas zu leicht, zu schwer, zu klein?

## Eure Freigabe
„Freigegeben“ oder was ihr anders wollt.
```

## 3 Korrekturliste (für den Bau)

```
# Korrekturliste <Spieltitel>, Prüfung vom <Datum>
Stand: … (stand.txt). Grundlage: Storyboard <Datei, Stand>, Szenenliste <Datei, Stand>.

## Bau behebt
Tabelle: Nr (P-01 …) | Schwere | Wo (Szene, Ziel, Rätsel, Textschlüssel) | Ist | Soll (Fundstelle) | Beleg | Danach grün (Befehl oder Prüfung)

## Bilder beheben
Tabelle: Nr | Schwere | Bild (Datei, Bildschirm) | Ist | Soll (Fundstelle) | Beleg | Danach grün

## Wartet auf den Hauptagenten (nicht beheben, bis entschieden)
Tabelle: Nr | Frage | Möglichkeiten | Folge für den Bau

## Wartet auf das Team
Tabelle: Nr | Frage (gilt für alle Spiele) | Folge

## Für den Storyboard-Weg
Lücken und Widersprüche in Storyboard oder Szenenliste, mit Zitat.

## Hinweise (keine Korrektur)
Ampel je Freischaltung, Gefühl aus dem Spieltest, Funde von R10, die im Storyboard stehen.
```

Regeln:
- Ein Befund steht nur unter „Bau behebt“ oder „Bilder beheben“, wenn Storyboard und Szenenliste eindeutig sagen, was richtig ist.
- „Soll“ zitiert immer den Maßstab, nie eine Vermutung des Prüfers.
- „Danach grün“ nennt die Prüfung, die die Kurzprüfung danach wiederholt.

## 4 Übergabe an den Hauptagenten

Wenige Zeilen:
- Urteil.
- Zahl der Befunde je Schwere und je Empfänger.
- Die drei wichtigsten Befunde in je einem Satz.
- Was der Hauptagent entscheiden muss (Liste).
- Was nicht unabhängig lief oder nicht geprüft wurde.
- Lücken dieses Skills (bei Kurzprüfung immer).
- Pfade: Prüfordner, Teambericht, Korrekturliste, Video, Testlink.

## 5 Kurzprüfung

Die Kurzprüfung liefert nur die Korrekturliste (Vorlage 3) mit diesem Kopf und den Abschnitt „Lücken dieses Skills“, dazu die Übergabe (Vorlage 4). Kein Teambericht, kein Testlink, kein Video.
```
## Ergebnis
Bestanden / nicht bestanden (Kriterium: keine offenen blockierenden oder hohen Befunde für Bau oder Bilder).
Nicht fällig: … Geändert seit der letzten Prüfung: … (Skript, Liste)
Gelaufene Rollen: … mit Grund aus der Tabelle der Kurzprüfung; nicht gelaufen: … mit Grund.
Dauer: gesamt … min; je Rolle … min; beendet durch Zeitablauf: …
Unabhängigkeit: …

## Befunde der letzten Prüfung
Tabelle: Nr | behoben (Beleg) / bewusst offen (Entscheidung) / noch offen | nachgestellt von

## Nicht fällig
Einträge der Szenenliste, die laut `BERICHT.md` noch nicht gebaut sind oder bei denen das unklar ist (kein Befund).

## Lücken dieses Skills
Tabelle: Stelle im Skill | was fehlte | Vorschlag
```
Befunde für Hauptagent und Team stehen in ihren eigenen Abschnitten der Korrekturliste. Sie entscheiden nicht über „bestanden“; die blockierenden und hohen darunter nennt die Übergabe eigens, weil sie die Freigabe des ganzen Spiels verhindern.
