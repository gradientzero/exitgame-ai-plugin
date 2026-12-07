---
name: "escape-game-storyboard"
description: "Schritt im Skill make-game (dort starten). Entwirft Storyboards für Escape-Games (jedes Fach und Alter, Schwerpunkt Mathe/MINT der Sekundarstufe I; iPad, Zweierteams), von der Spielidee über eine Spielkarte mit Räumen und Rätseln bis zum ausgearbeiteten Storyboard mit Kurzfassung, Stilleitfaden und Bildschirmliste, mit unabhängigen Prüfungen von Auftrag, Rätseln und Fachlichkeit; auch Nachbau-Storyboards alter Exit-Game-Editor-Spiele mit festem Mathekern."
user-invocable: false
---

# Escape-Game-Storyboards (Arbeitsfassung v0.10.24)

Stand 20.11.2026. v0.10.24: fester Prüfauftrag c (Fachprüfung) mit Durchführung wie in echt und Pauschal-Abkürzung (Team). v0.10.23: Keine Pauschal-Abkürzung (alles tun, alles meiden); Experimente laufen wie in echt, Fachprüfung prüft auch die Durchführung (Team). v0.10.22: Frage 6 zuerst Spielart, dann Hilfeform, dann letzte Stufe (Team). v0.10.21: Zusatzfrage 1b bei MINT-Spielen: Fächer nebeneinander, ineinander oder gemischt (Team). v0.10.20: Handlungen mit Dingen klar bevorzugt, in MINT das Experiment als Tun (Team, kein Zwang). v0.10.19: Fragen in Schritt 0 einzeln nacheinander, angekündigt mit „Lieber Gestalter, im Folgenden stelle ich dir 10 Fragen.“ (Team). v0.10.18: Vorschauvideo direkt nach dem Storyboard, vor der Probeseite (Team). v0.10.17: Schritt 0 beginnt mit „Lieber Gestalter, im Folgenden gehen wir 10 Punkte durch.“ und erklärt jeden Punkt in Alltagssprache, Erzähltiefe mit Erklärung (Team). v0.10.16: Skillprüfung 18.11.2026: helfende Figur nur auf Frage (keine Sätze bei Sperren, Fehlgesten und Stationen, kein Angebot), Abschnitt „Start“ bei Intro-Video, auch beim Nachbau, Reihenfolge mit Interaktion, Intro-Video und Anspielrunden, Mathe-Figuren wie Kreide, versteckt ja, aus dem Nichts nein, Reihenfolge nur, wo das echte Ding sie braucht, Kopien der gemeinsamen Vorgaben durch Verweise ersetzt, Versionsgeschichte in `CHANGELOG.md`. v0.10.15: Schritt 0 fragt nach einem Intro-Video (Team). v0.10.14: Ein Ding, eine Beschreibung für alle Ansichten (Team). Ältere Stände und die Grundlagen des Skills: `CHANGELOG.md` in diesem Ordner.

## Gemeinsame Vorgaben

Was in allen Spielen gleich ist (Bedienung, Mindestgrößen, Darstellung von Rückmeldungen, Regeln für Bilder und Figuren, Prüfung und Freigabe), steht in GEMEINSAME-VORGABEN.md, ergänzt um die Team-Entscheidungen in ENTSCHEIDUNGEN.md, die ihr vorgehen (beide: Anlage des Skills make-game). Das Storyboard wiederholt sie nicht. Es legt fest, was je Spiel individuell ist: Inhalt, Rätsel, Rückmeldungen je Rätsel (bei den Fehlwegen), Hilfen, ob es eine Frist, ein Notizbuch oder dauerhaft sichtbares Material gibt, und den Stilleitfaden. Weicht ein Spiel bewusst von einer gemeinsamen Vorgabe ab, legt das Storyboard schon in Schritt 4 einen Abschnitt „Festlegungen für den Bau“ an und schreibt es dort hinein. Was das Storyboard nicht festlegt, erfindet der Bau nicht. Fehlt dort etwas, frag nach statt zu raten.

Daraus folgen drei Regeln für jedes Storyboard:
- **Stimmung ja, Inhalt nur aus dem Storyboard.** Stimmungs-Elemente (eine herumlaufende Katze, Staub im Licht) tragen keinen Text, zeigen auf nichts, sehen nicht nach Hinweis aus und geben beim Antippen höchstens einen Effekt. Sie stehen in der Tabelle „Bildschirme und Bilder“ als Stimmung.
- **Mathematik zeichnet nie die Bild-KI** (gemeinsame Vorgaben, Inhalt 3; Team-Entscheidung 18.11.2026, „Mathe-Figuren wie Kreide“). Zahlen, Formeln, Rechenzeichen und Figuren, Skalen oder Zahlenstrahle, deren genaue Maße zum Rätsel gehören, kommen aus Daten; der Gegenstand darunter (Tafel, Pergament, Becher, Scheibe) ist ein Bild, und das Programm zeichnet die Mathematik darauf wie mit Kreide, Tinte oder eingeritzt. Das Storyboard beschreibt beides: den Gegenstand für den Bilder-Schritt und die Mathematik so, dass sie als Daten vorliegt.
- **Keine Texte in Bildern**, damit die Spiele übersetzt werden können.

## Zweck

Entwirf das Spielkonzept, nicht die Programmierung. Interaktive Mechaniken sind möglich; Spielerlebnis geht vor, eine feste Obergrenze gibt es nicht. Jedes Spiel wird frei programmiert (Team-Entscheidung 02.11.2026); jede Mechanik ist möglich, solange sie auf dem iPad mit dem Finger gut bedienbar ist. Ungewöhnlich aufwendige Mechaniken nennst du mit einem Satz zum Aufwand auf der Freigabeseite. **Handlungen mit Dingen werden klar bevorzugt** (Team-Entscheidung 19.11.2026, kein Zwang): Die zentralen Mathe- und Fachrätsel löst man möglichst durch Tun, wie an der Waage oder am Steinrad des Gegentranks; in MINT-Spielen ist möglichst das Experiment selbst das Rätsel (Stoffe mischen und verrühren, erhitzen, messen, beobachten). Ein Zahlen- oder Codefeld ist die Ausnahme, wo kein natürliches Ding passt oder das Tun das Rätsel verwässern würde; begründe sie in einem Satz in der Spielkarte. Beispiele: Waage, Lineal, Regler, Geobrett, Geometrie-Applet, Glücksrad, Zeitraffer, Ziehen und Zuordnen, Experimente mit Geräten. Ein Spiel besteht aus einem Rahmen, mehreren Räumen und Rätseln, die einander freischalten (als Kette oder in offenen Räumen). Diese Rätsel sind mathematisch, fachlich oder nichtmathematisch.

## Grundbegriffe

**Rahmen.** Wer wir sind, was wir im ganzen Spiel erreichen wollen und was auf dem Spiel steht. Der Rahmen ist in jedem Spiel nötig und muss beim ersten Lesen klar sein. Spricht das Team in einem Hilfespiel für andere (etwa vor dem Rat), nennt der Rahmen seine Rolle in einem Wort („als seine Gehilfen“).

**Zwei Rätselarten.** Jedes mathematische oder fachliche Rätsel gehört zu genau einer Art und wird an deren Maßstab gemessen. Entscheidend ist: Behauptet die Geschichte, warum die Figuren das lösen müssen?

| | Rätsel mit Grund | Rätsel ohne Grund |
|---|---|---|
| **Was es ist** | Die Geschichte behauptet, warum die Figuren das lösen müssen: Die Mathematik löst ein echtes Problem der Geschichte. **Codes** sind ein Fall davon: Die Mathematik entschlüsselt etwas, das in der Welt verschlüsselt vorliegt. | Der Ort stellt das Rätsel: ein ehrliches Rätsel an einem Ort, an dem man Rätsel erwartet. |
| **Gute Beispiele** | Tatzeit über die Kerzenlänge bestimmen; Draisine an der Ausweiche warten lassen; kürzester Weg über die Insel (Pythagoras). Codes: binär notierte IP-Adresse umrechnen; Messwerte aus verschiedenen Räumen ergeben den Laborcode | Tontafeln an die Stelle schieben, an der Umfang und Fläche zusammenpassen; Spiegelstein symmetrisch zur festen Hälfte legen |
| **Maßstab** | Der Grund muss halten: Grundsituation plausibel, naheliegende Alternativen ausgeräumt, Informationen begründet, Eingabe ist echte Handlung. Bei Codes: klar, wer verschlüsselt hat und warum; Ermittlung nachvollziehbar; fair | braucht keinen Grund aus der Welt; gelöst mit Gegenständen statt im Eingabefeld, passt zum Ort, mathematisch gehaltvoll |

Ein verschlüsseltes Rätsel an einem Rätselort, bei dem die Geschichte keinen Verschlüsseler behauptet, ist ein Rätsel ohne Grund.

**Scheinbegründung.** Das ist der eigentliche Fehler: ein Rätsel mit Grund, dessen Grund nicht hält. Beispiele:
- Atlantis: Höhenwerte entsperren einen Computer.
- Glacier Express: Die Heumenge öffnet einen Werkzeugkasten.

Ein Rätsel ohne Grund behauptet keinen solchen Grund und ist deshalb keine Scheinbegründung. Wird eine Scheinbegründung entdeckt, gibt es zwei Auswege: Entweder wird der Grund tragfähig gemacht, oder der Grund wird gestrichen und es bleibt ein ehrliches Rätsel ohne Grund.

**Passung zum Ort.** Tempel, Pyramide, Labyrinth, Zauberschule und Rätselhöhle sind Rätselorte, an denen Rätsel ohne Grund natürlich wirken. U-Boot, Labor, Hotel und Bahnstrecke sind realistische Orte. Dort tragen Rätsel mit Grund, auch Codes, Rätsel ohne Grund wirken fremd.

**Nichtmathematische Rätsel.** Suchen, Freilegen, Kombinieren, Streichholz anzünden, Gegenstände sammeln. Sie sind erwünscht, rhythmisieren das Spiel und liefern Material für spätere Rätsel.

## Was immer gilt, unabhängig von Rätselart und Erzähltiefe

1. **Rahmen beim ersten Lesen klar und einfach.**
   - Genre-Konventionen brauchen keine Begründung, etwa „wir sind die Ermittler“ oder „wir suchen das Amulett“.
   - Jede zusätzliche Hintergrundbegründung im Einstieg ist ein Warnsignal.
   - Was auf dem Spiel steht, darf schlicht sein.
2. **Auftrag in jedem Raum erkennbar.** Die Spielenden wissen, was sie hier tun sollen und warum. Feedbacks nennen fehlende Aufträge am häufigsten. Ein Tagebuch, Notizen oder eine Figur können das leisten.
3. **Keine Scheinbegründungen.**
4. **Handlung statt Formular.** Wo möglich, wird mit Gegenständen gelöst: ziehen, legen, einstellen, messen.
5. **Fair und eindeutig.** Es gibt genau eine gültige Lösung oder mehrere ausdrücklich anerkannte. Rätsel sind nicht durch Probieren oder bloßes Durchklicken lösbar (siehe „Raten gegen Denken“). Was bei einem Fehler passiert, legt jedes Rätsel bei seinen Fehlwegen fest; einen Standard gibt es nicht. Die Hilfen sind gestuft.
6. **Nicht flicken.** Hat eine Warum-Frage keine Antwort, wird vereinfacht oder umgebaut. Neue Regeln oder neue Hintergrundgeschichten sind Warnsignale.
7. **Fachlich richtig.** In Mathematik wird per Code nachgerechnet. In MINT-Fächern werden Experimente, Messwerte und Fachbegriffe gesondert fachlich geprüft.
8. **Lebendige Welt** (gemeinsame Vorgaben, Ton und Bewegung, „Lebendige Welt“ und „Nichts verschwindet oder verwandelt sich von selbst“). Schreib zu jedem Ding, mit dem das Team hantiert, ins Storyboard, wie es reagiert, so wie das echte Ding es täte. Frag bei jeder Handlung: Was würde sich in echt bewegen, wie und wie lange? Was ins Inventar soll, nimmt das Team selbst (falsch war: Kraut rieselt auf die Schale und wird von selbst zu einem Säckchen im Inventar). Vorbild: Probeseite „Waage und Buch“ (Bau-Skill, `beispiele/waage-und-buch.html`).
9. **Keine Texteinblendungen**, außer mit der Wahl „Erzähltexte“ (gemeinsame Vorgaben, Inhalt 10; die helfende Figur spricht nur, wenn man sie fragt, Bedienung 12). Schreib bei jedem Fehlweg unter „Folge“, was die Welt zeigt. Einen Satz gibt es nur, wenn eine Figur mit tragender Rolle in der Geschichte ihn sagt, mit ihrem Namen. Ein Satz der helfenden Figur steht dabei mit dem Vermerk „auf Nachfrage“: Er wartet, bis das Team sie fragt. Prüf das ganze Storyboard darauf, bevor du es abgibst.
10. **Inventar, Notizbuch, Hilfsmittel** (gemeinsame Vorgaben, Bedienung 8 und 9). Plane danach: Mitnehmbar ist nur, was in einem anderen Raum gebraucht wird, höchstens 4 Dinge zugleich; Texte, die man woanders braucht, sind ein solches Ding. Ein Notizbuch sammelt nichts, und keine Tafel oder Liste hält Versuche von selbst fest (Team-Entscheidung 18.11.2026). Einen Taschenrechner gibt es nur, wenn er in die Zeit passt; ist die Zeit unklar, frag in Schritt 0.
11. **Klare Handlungen** (gemeinsame Vorgaben, Bedienung 10). Beschreib jede Handlung so, dass ein Tipp ein sichtbares Ergebnis hat, dieselbe Geste es rückgängig macht und Mengen an der Quelle sichtbar abnehmen. Ist die echte Handlung fummelig (frei schütten, fein drehen), vereinfache sie zu Dingen, die bereitliegen und angetippt oder gezogen werden (gleich große Häufchen statt Schütten oder Löffel). Versteckt ja, aus dem Nichts nein: Ein Ding darf versteckt sein und wird durch eine Handlung hervorgeholt, erscheint aber nie plötzlich, auch nicht durch Licht (Team-Entscheidung 18.11.2026). Eine Reihenfolge von Handlungen gibt es nur, wenn das echte Ding sie braucht oder eine Anleitung im Spiel sie ausdrücklich verlangt („erst …, dann …“); Nummern in einem Rezept allein verlangen keine (Team-Entscheidung 18.11.2026).

Weiterhin gelten diese Regeln:
- Die Einbettung wird dreistufig beurteilt: kaum, teilweise oder gut verwoben.
- Mathematik bzw. Fach wird getrennt davon beurteilt.
- KI-Figuren sind erwünscht, wo sie sinnvoll sind (außer in Wettbewerbsspielen: dort gibt es keine), denn sie machen das Spiel interaktiver. Sie brauchen einen Grund für das Gespräch. Die Eingabe läuft per Tippen, nicht per Spracheingabe. Eine bewährte Rolle ist die Figur, die Verständnis prüft: Sie gibt den Code erst heraus, wenn das Team erklärt hat, warum seine Lösung stimmt. Ist eine KI-Figur ein Tor (in der Szenenliste ein eigenes Rätsel, das das Urteil der Figur löst; Spiele mit Tor sind nie Wettbewerbsspiele), hat sie verborgene Kriterien, verrät die Lösung nie und hat keine Rückfallebene nach Fehlversuchen; gegen Festsitzen stehen Hilfen nach Zeit und nach der letzten Stufe eine feste Handlung ohne KI-Urteil (etwa Knopf „Snows Satz sagen“; hat das Spiel keine Lösungsstufe, zeigt die feste Handlung die Antwort nicht). Die Einzelregeln (was „unpassend“ ist, Erwiderungen ohne Heiß-kalt) und den Prompt hält der Skill „escape-game-hilfen“ (Abschnitt 4 „Tor“ und 5b). Die feste Handlung bleibt Pflicht, auch wenn die KI als immer verfügbar gilt (Team-Entscheidung): Sie schützt davor, dass die KI eine richtige Antwort verkennt, nicht vor einem Ausfall. Einen Rückfall-Dialog für den Fall ohne KI gibt es nicht.
- **Hilfen.** Die Hilfeform wird in Schritt 0 abgefragt. Die gestuften Hilfen entwirft und prüft der Skill „escape-game-hilfen“ nach Schritt 5 (Stufen nach Zech, Zeitleiter); er schreibt ins Storyboard den Abschnitt „Hilfen“ nach seinem Ausgabeformat, die Quelle aller Hilfetexte (verwiesene Fehlmuster-Sätze stehen bei den Fehlwegen). Jedes Rätsel, auch jede Knobelei, hat eigene gestufte Hilfen. Ist ein Rätsel gelöst und der nächste Ort nicht offensichtlich, zeigt ihn die Welt (eine Tür springt auf, oben poltert etwas), oder eine Figur mit tragender Rolle sagt es („Nun schnell zu eurem Freund!“); die helfende Figur nennt ihn nur auf Frage (Skill „escape-game-hilfen“, „Aktuelles Rätsel“). Abwarten führt nie schneller zum Ziel als Nachdenken.
- Ein Rechenhilfsmittel kann ein Fundstück sein, also selbst eine Knobelei. Es muss zur Epoche passen.
- Behaupte nichts, was nicht geprüft wurde.

## Ablauf

### 0. Auftrag und Rahmenbedingungen abfragen

Frag die Punkte zu Beginn **einzeln nacheinander** ab und übernimm, was schon bekannt ist (Team-Entscheidungen 19.11.2026). Kündige zuerst nur an: „Lieber Gestalter, im Folgenden stelle ich dir 10 Fragen.“ (beim Nachbau 4 Fragen: Spielart und letzte Stufe, Vorschauvideo, Intro-Video; Abschnitt Nachbau, „Eingang“). Dann stellst du **eine Frage pro Nachricht** und wartest auf die Antwort, bevor die nächste kommt, nie alle auf einmal. Jede Frage trägt ihre Nummer („Frage 3 von 10“) und sagt in einem Satz in Alltagssprache, was gemeint ist, dann die Möglichkeiten mit kurzem Beispiel und den Standard; wo es eine feste Auswahl gibt und ein Werkzeug für Auswahlknöpfe da ist, nimm es. „Weiß nicht“ oder „entscheide du“ ist überall erlaubt, außer bei der letzten Hilfestufe und beim Intro-Video; sag das bei diesen beiden Fragen dazu. Fachwörter des Skills (etwa „Rätsel mit Grund“, „Spielkarte“) erklärst du beim ersten Vorkommen in einem Halbsatz. Was schon bekannt ist, fragst du nicht noch einmal, sondern nennst es kurz („Frage 2 ist schon klar: 45 Minuten“). Nach der letzten Frage fasst du alle Antworten in einer kurzen Liste zusammen.

1. **Thema und Schwerpunkt.** Die Lerngruppe genügt grob. Den Fachrahmen nicht überdenken: Schulstoff des Themas genügt.
   - **Zusatzfrage 1b, nur bei MINT-Spielen mit mehreren Fächern: Wie vernetzt?** (Team-Entscheidung 19.11.2026) Stell sie direkt nach Frage 1 als eigene Frage („Zusatzfrage zu Frage 1“) und erkläre die drei Formen mit je einem Beispiel:
     - **Nebeneinander:** Jeder Raum hat ein Fach (Labor Chemie, Maschinenraum Physik, Gewächshaus Biologie); die Geschichte verbindet die Räume, jedes Rätsel bleibt in einem Fach.
     - **Ineinander:** Jedes zentrale Rätsel braucht Wissen aus mehreren Fächern zugleich (Trinkwasser: filtern und prüfen, erhitzen, Keime verstehen, Menge berechnen).
     - **Gemischt:** Manche Räume sind auf ein Fach fokussiert, andere vernetzen mehrere Fächer; mindestens das zentrale Rätsel oder das Finale vernetzt. Spielart davon: je Raum ein Leitfach, aber Ergebnisse wandern in andere Fächer weiter (die Dichte aus dem Physik-Raum entscheidet im Chemie-Raum).
     Kein Standard; bei „entscheide du“ nimmst du „Gemischt“ und begründest es. Die Spielkarte nennt je Raum das Fach bzw. „vernetzt: …“ mit den beteiligten Fächern.
2. **Spielzeit.** Höchstens 60 Minuten, kürzer ist möglich. Eine Frist mit Folge ist nicht nötig.
3. **Balance.** Welcher Anteil der Rätselzeit soll auf Mathematik entfallen, welcher auf nichtmathematische Knobeleien (suchen, kombinieren, entschlüsseln)? Standard ist 60 % zu 40 %. Die Zeitschätzung (unten) gleicht Spielzeit und Balance ab.
4. **Erzähltiefe.** Gemeint ist: Wie stark trägt die Geschichte die Mathematik? Braucht die Geschichte das Rechenergebnis selbst (ein **Rätsel mit Grund**: die Tatzeit aus der Kerzenlänge), oder öffnet das Ergebnis nur die nächste Tür (ein **Rätsel ohne Grund**: ein Zahlenschloss)? Biete die drei Stufen jeweils mit einem Beispiel an. „Gemischt“ ist der Standard.
   - **Rätselwelt:** Ein Rahmen genügt, die Rätsel sind vor allem Rätsel ohne Grund, auch verschlüsselte. Beispiel: ein Tempel, in dem man heruntergefallene Tontafeln wieder an die Stelle hängt, an der Umfang und Fläche zusammenpassen, und dann geht die nächste Tür auf.
   - **Gemischt:** ein bis zwei zentrale Rätsel mit Grund, der Rest Rätsel ohne Grund, Codes und nichtmathematische Rätsel. Beispiel: das Pythagoras-Spiel. Der kürzeste Weg über die Insel ist ein Rätsel mit Grund, die Rätsel im Tempel sind Rätsel ohne Grund.
   - **Geschichte:** Alle mathematischen Rätsel sind Rätsel mit Grund. Beispiel: Die Tatzeit wird aus der Kerzenlänge ermittelt.

   Die Stufen überlappen: Ein gemischtes Spiel, dessen Mathe-Rätsel alle Rätsel mit Grund sind, erfüllt zugleich „Geschichte“; der Steckbrief nennt dann beide. Die Erzähltiefe lockert nur die Einbettung einzelner Rätsel. Rahmen und Auftrag müssen in jeder Stufe klar sein.
5. **Mitsprache.** Wie viel will der Auftraggeber (die Person, die das Spiel bestellt) mitentscheiden? Ohne zusätzliche Mitsprache gibt der Hauptagent das Storyboard frei (Team-Entscheidung 01.11.2026, Zuständigkeit); die gewählte Stufe fügt die genannten Halte hinzu (Skill make-game, Ablauf).
   - **Begleitet:** Er wählt die Idee aus, gibt die Spielkarte frei und gibt das Storyboard mit Hilfen frei (Schritt 6).
   - **Auswahl:** Er wählt die Idee aus und gibt die Spielkarte frei.
   - **Durchlauf:** Alles läuft ohne Rückfragen, der Hauptagent entscheidet und begründet im Ergebnis. Ausnahme: Ob die letzte Hilfestufe die Lösung zeigt (Nr. 6) und ob es ein Intro-Video gibt (Nr. 10), wird immer gefragt.
6. **Hilfeform** (Mehrfachwahl, gilt als Grundform; einzelne Rätsel dürfen abweichen; Beschreibung im Skill „escape-game-hilfen“, Abschnitt 4). Diese Abfrage gilt für beide Skills: Der Skill „escape-game-hilfen“ übernimmt die Antworten und fragt nur nach, wenn sie fehlen (dort Abschnitt 1a).
   **Reihenfolge in drei Teilfragen, je eine Nachricht** (Team-Entscheidung 20.11.2026): zuerst die Spielart, dann die Hilfeform, zuletzt die letzte Stufe. Die Spielart entscheidet, was danach überhaupt geht: Bei Wettbewerb bietest du nur Hilfeformen ohne KI an (Hilfen in der Welt, Tipp-Knopf, feste Texte), und die Frage nach der letzten Stufe entfällt, weil es keine Lösungsstufe gibt.
   - **Spielart:** regulär oder Wettbewerb? Wettbewerb heißt: keine KI-Figuren, keine Lösungsstufe, alle Teams dieselben Zahlen, nach dem Vorladen ohne Netz spielbar (ENTSCHEIDUNGEN.md, Anlage des Skills make-game).
   - **Fester Begleiter:** eine Figur, die in allen Räumen erreichbar ist, etwa ein sprechendes Porträt.
   - **Wechselnde Helfer:** in jedem Raum eine eigene Figur, die nur ihren Raum kennt.
   - **Tipps ohne Figur:** Text erst auf Knopfdruck (Tipp-Knopf in der Bedienleiste), nie als eingeblendeter Text nach Zeit, ohne Leuchten.
   - **Hilfen in der Welt:** Zettel, Hervorhebungen, Teillösungen im Rätsel (ein Teil rastet ein), kleinere Auswahl. Sie dürfen nach Zeit von selbst kommen; das ist die erlaubte Ausnahme zu „nichts bewegt sich von selbst“ (Entscheidung 18.11.2026).
   - **Mischung** oder **Entscheide du** (Wahl nach Abschnitt 4 des Skills „escape-game-hilfen“, in einem Satz begründet).
   - **Letzte Stufe:** mit Lösung oder ohne? Das entscheidet der Auftraggeber, nie der Skill. Mit Lösungsstufe steht deren Text mit der Lösung im Spiel; das ist eine bewusste Grenze (Team-Entscheidung 15.11.2026). Wettbewerbsspiele haben keine Lösungsstufe (Skill „escape-game-hilfen“, Abschnitt 1a).

   Zum Start vorgesehen sind Tipps per Knopf und eine KI-Helferfigur (Team-Entscheidung 31.10.2026); andere Formen sind erlaubt; nenne sie in der Übergabenotiz. Beim Nachbau keine Hilfen in der Welt, die das Original nicht hat. Helfende Figuren und der Tipp-Knopf sagen und zeigen nichts von selbst: Sie antworten nur, wenn man sie fragt bzw. antippt (gemeinsame Vorgaben, Bedienung 12).

   Dazu: Antworten Figuren frei auf getippte Fragen (KI) oder nur mit festen Texten? Gibt es eine Figur, die Verständnis prüft (Tor, Abschnitt 4 des Skills „escape-game-hilfen“)?
7. **Ausschlüsse, Besonderheiten und Wahlen.** Zum Beispiel bestimmte Mechaniken, ein bestimmtes Setting. Dazu die Wahlen je Spiel (Skill make-game, „Wahlen je Spiel“): Erzähltexte (Standard „nein“) und gezeichneter Stil (Standard „nein“, außer weder Bibliothek noch Generator sind verfügbar) (die Hilfen fragt Frage 6). Ins Storyboard unter „Wahlen“.
8. **Welt und Bildstil** (zwei Fragen):
   - **Welt:** In welcher Welt spielt das Spiel (etwa Mittelalter, Science-Fiction, Gegenwart, Märchen, eine bestimmte Epoche)? „Egal“ ist eine gültige Antwort: Dann schlägst du die Welt mit den Spielideen vor (Schritt 1).
   - **Bildstil:** Gibt es Wünsche zum Look (fotografisch, gemalt, Comic), zu Figuren oder zu Stilvorlagen? „Egal“ ist gültig. Bei neuen Spielen entscheidet das Team den Stil endgültig erst an den **Probebildern**: Der Bilder-Skill zeigt dafür einmal 2–3 Stilrichtungen mit der Hauptfigur zur Auswahl (Team-Entscheidung 01.11.2026). Du schlägst im Stilleitfaden (Schritt 4) die Richtungen vor, die zur Welt passen. Bei Nachbauten fragst du den Stil nicht ab: Er folgt dem Original, der Hauptagent entscheidet.
9. **Vorschauvideo:** Soll direkt nach dem Storyboard, vor der Probeseite, ein vertontes Vorschauvideo entstehen (Skill „escape-game-vorschauvideo“)? Erklär es so: ein kurzer Film mit gezeichneten Skizzen der Szenen, ein Finger zeigt, was man antippt, ein Sprecher erzählt; so sieht man den Ablauf des Spiels, bevor Bilder und Bau Geld und Zeit kosten. Es ist kein Teil des Spiels. Standard: nein, also kein Video, wenn niemand es will.
10. **Intro-Video im Spiel** (Team-Entscheidung 18.11.2026): Soll das Spiel mit einem Intro-Video von 40–60 s beginnen, das in die Geschichte einführt? Wenn ja: Das Storyboard plant es im Abschnitt „Start“ (Schritt 4, Punkt 2: Einstellungen mit Bild und Sprechertext, wer spricht; die Spielenden nur von hinten oder als Hände); Ablauf „Spiel beginnen“ → Video (Überspringen, Untertitel per Knopf, standardmäßig aus) → automatisch der erste Raum, ohne Einstiegstext. Wenn nein: kurzer Einstiegstext wie bisher. Frag das immer, ohne Standard, auch beim Nachbau (dort erzählt das Intro nur die vorhandene Geschichte, Entscheidung 18.11.2026). Gemacht wird es nach den Bildern (Skill make-game, Schritt 8b). Es braucht einen verbundenen Video- und Sprachgenerator (Anlage PLATTFORM.md, „Bilder, Ton und Videos: woher“); ist keiner verbunden, sag das bei der Frage dazu, mit dem, was er kosten würde.

### 1. Spielideen erzeugen

Erzeuge drei bis vier Spielideen im Format „Ideenkarte“ (unten), höchstens etwa 400 Wörter je Karte.
- **Streue die mathematische Struktur der zentralen Rätsel, nicht nur das Thema.** Lege vorab für jede Idee eine andere Struktur fest. Für lineare Funktionen etwa:
  - Rate bis zu einer Schwelle
  - Achsenabschnitt als gesuchte Größe
  - Schnittpunkt zweier Modelle als Entscheidung
  - Steigung als Geschwindigkeit
  - Modell, das an einer Grenze bricht
- **Setting und Rätselarten passen zusammen.** In Rätselwelten dominieren Rätsel ohne Grund, an realistischen Orten Rätsel mit Grund, auch Codes.
- **Zeig je zentralem Rätsel, was man mit den Händen tut** (wiegen, gießen, mischen, drehen, einsetzen), und bevorzuge Ideen, in denen die Mathematik bzw. das Experiment so gelöst wird (Team-Entscheidung 19.11.2026, kein Zwang).
- Vermeide wiederkehrende Motive und prüfe die Ideen auf Doppelungen.

### 2. Ideen prüfen

Die Prüfungen sind billig und laufen vor jeder Überarbeitung. Jede Prüfung macht ein frischer Agent, der nur den genannten Ausschnitt sieht. Steht kein Agent zur Verfügung, prüfst du selbst, liest bewusst nur diesen Ausschnitt, sicherst mit einem Skript ab und kennzeichnest das im Bericht als „nicht unabhängig“.

**Prüferauszüge.** „Ohne Lösungen“ heißt ohne Lösungswerte; Rückmelderegeln und Kriterien bleiben in allgemeiner Form („Snow erkennt zehn Fehlmuster und nennt den Denkfehler“). Der Auftrag nennt, was vorhanden, aber nicht gezeigt ist, sonst meldet der Prüfer Scheinlücken. Ein Skript prüft den Auszug gegen die Lösungswerte.

- **a) Ziel-Test:** Der Prüfer bekommt nur den Einstieg (Prüfauftrag a).
- **b) Mitspieler-Prüfung:** Der Prüfer bekommt die Karte ohne Lösungen (Prüfauftrag b).
- **c) Fachprüfung** (Prüfauftrag c, wörtlich; Team-Entscheidung 20.11.2026): In Mathematik werden die zentralen Zahlen per Code nachgerechnet. Dabei geht es nicht nur um die Eindeutigkeit der Lösung:
  - Rechne naheliegende Strategien durch: „alles rein“, „Maximum nehmen“, „Prozente addieren“, „80 % statt 20 %“, Raten mit der vorhandenen Rückmeldung. Keine darf zufällig zur Lösung führen, auch nicht in Kombination. Es gilt das Kriterium „Raten gegen Denken“ (Spielmechanik).
  - Die Fehlerfolgen im Entwurf müssen genau zu diesen Rechnungen passen.
  - Prüfe bei erfundenen Zahlen abgeleitete Größen (je Haus, je Tag, je Person) per Code auf Glaubwürdigkeit, etwa 119 Einwohner je Haus gegen 14 nebenan.
  - Prüfe, ob die Mathematik beweist, was die Geschichte behauptet. Beispiel: Ein hoher Erkrankungsanteil in einem Pumpenbezirk widerlegt die These „es ist die Luft“ nicht, denn der Bezirk ist zugleich ein Stadtviertel. Erst der Vergleich „gleiche Luft, anderes Wasser“ tut das.
  - In MINT-Fächern prüft der Prüfer Experimente und Fachaussagen auf Richtigkeit, und zwar auch die **Durchführung**, nicht nur das Ergebnis: Würde eine Fachkraft es mit diesen Geräten in dieser Reihenfolge so machen? Stimmen die physikalischen Bedingungen (Druck, Temperatur, Mengen, Abstände)? Ist es sicher? Ein Glimmspan direkt an eine Druckgasflasche ist falsch: Das Gas wird über einen Druckminderer in ein Reagenzglas geleitet, dort wird geprüft (Team-Entscheidung 20.11.2026). Unrealistische oder gefährliche Handgriffe werden umgebaut, nicht nur kommentiert.
  - Prüf die Bewegungen auf Physik: Verhält sich jedes Ding wie das echte (Waage nach dem Hebelgesetz, nicht „ganz rauf oder ganz runter“)? Fehlt bei einem Ding, das sich in echt bewegen würde, die Bewegung? Verschwindet oder verwandelt sich etwas von selbst?
  - Geh jede Anzeige und jeden Text mit Zahlen oder Zeichen durch, auch Bedientexte und Beschriftungen: Kann ein Kind der Klassenstufe das als Rechnung oder als andere Zahl lesen, als gemeint ist? Mathezeichen stehen nur für Mathematik, jede Zahl zeigt, wofür sie steht (gemeinsame Vorgaben, Inhalt 9). Beispiel: Die Anzeige „5 · 4 · 3 · 8“ unter einem Steinkreis liest sich als Produkt; richtig ist je Element Symbol und Zahl. Ein Anteil nennt sein Ganzes: „0,4 Wasser“ ist fachlich unsauber, weil 0,4 kein Maß ist; richtig ist „vom Kreis gehört … 0,4 dem Wasser“ (Team, 18.11.2026, Gegentrank). Brüche wie „ein Viertel“ klingen ohne Bezug vertraut, sind aber genauso zu verankern.
  - Jedes Rätsel beschreibt unter „Wohin“, was man nach der Lösung **sieht** (etwas öffnet oder dreht sich, die Ansicht wechselt). Ein Klang allein reicht nicht.

**Umgang mit den Befunden.** Vereinfachen geht vor Begründen. Antworten auf Warum-Fragen gehören in die Räume (Figuren, Tagebuch, Material), nicht in den Einstieg. Für eine Scheinbegründung gelten die zwei Auswege aus den Grundbegriffen. Ein Rätsel ohne Grund nur deshalb zu bemängeln, weil es kein Rätsel mit Grund ist, ist falsch.
- Beispiel aus der Pilotrunde: Die Prüfer fragten, warum gerade wir ermitteln. Die Antwort „Hotel-Azubis, Polizei durch Sturm abgeschnitten“ war falsch. Richtig war die Vereinfachung: Wir sind die Ermittler.
- Zähle bei Rätseln mit Grund die Weltannahmen, die nötig sind, damit das Rätsel funktioniert. Mehr als drei sind ein Warnsignal.
- Gutes Zeichen: Ein mitdenkender Spieler stellt sich eine Warum-Frage, und die Geschichte enthält die Antwort schon.

Lege die Ideen anschließend zur Auswahl vor, ohne Selbstlob, mit den offenen Punkten je Idee. Pro Idee genügt ein „ja“, „nein“ oder „umbauen, weil …“.

### 3. Spielkarte erstellen und freigeben lassen

Für die gewählte Idee entsteht eine Spielkarte, die auf eine Seite passt (Format unten). Sie zeigt Räume, Rätsel, Rätselarten, Verkettung und Zeitbedarf. Prüfe vor der Vorlage:
- Passt die Summe der Rätseldauern zur Spielzeit?
- Wird jeder Gegenstand und jede Information, die später gebraucht wird, früher gefunden?
- Gibt es keine Sackgasse, in der man ohne die Lösung eines anderen Raums festsitzt, ohne es zu merken?
- Ist die Mischung der Rätselarten passend zur Erzähltiefe?

Prüfe die Spielkarte außerdem mit Prüfauftrag b und der Hängeprüfung (Prüfauftrag d), ergänzt um den Spielfluss: Weiß man jederzeit, wohin als Nächstes? Gibt es Sackgassen? Welche Wege gibt es zwischen den Räumen? Die Spielkarte enthält die Zeitschätzung (unten) mit dem Anteil von Mathematik und Knobeleien.

Die Spielkarte wird freigegeben, bevor Details ausgearbeitet werden.

### 4. Storyboard ausarbeiten

Das Storyboard beginnt mit der **Kurzfassung „Auf einen Blick“**. Sie ist eine Tabelle von höchstens 250 Wörtern mit diesen Zeilen:
- Rahmen
- Einsatz
- Räume und Ablauf
- Zentrale Rätsel mit den entscheidenden Zahlen
- Was bei Fehlern passiert
- Offene Entscheidungen („keine“, wenn nichts offen ist)

Danach folgen:
1. **Steckbrief:** Format, Erzähltiefe, Zielgruppe, Fachrahmen, Spielzeit, Frist (ja/nein), Notizbuch zum Schreiben (ja/nein; sammelt nichts), Taschenrechner (nur wenn es ihn in der Zeit der Spielwelt gibt), mitnehmbare Dinge mit Raum, wo man sie findet, und Raum, wo man sie braucht (höchstens 4 gleichzeitig im Inventar), dauerhaft sichtbares Material (welches oder keines).
2. **Einstieg und Ziel** bzw. **Start und Ziel:** Ohne Intro-Video der Einstieg in höchstens zwei Sätzen, einfach. Mit Intro-Video (Schritt 0, Nr. 10) gibt es keinen Einstiegstext, sondern den Abschnitt **Start**: je Einstellung Nummer, Bild (aus welchem Raum, was man sieht), wer spricht und den Sprechertext wörtlich, zusammen 40–60 s; die Spielenden nur von hinten oder als Hände. Darunter das Ziel in einem Satz.
3. **Spielkarte** in der freigegebenen Fassung, mit Zeitschätzung.
4. **Zentrale Rätsel ausführlich:**
   - Bild und Ausgangslage
   - Auftrag im Raum
   - Interaktionen auf dem iPad, je Handlung mit der Bewegung: was sich wie bewegt, nach welcher Physik, wie lange, und was danach liegen bleibt (grob; Schritt für Schritt mit Sonderfällen und Probeseite entwirft sie danach der Skill escape-game-interaktion, `storyboard/INTERAKTION.md`; hier steht dann der Verweis `H<n>`). Eine Reihenfolge von Handlungen gibt es nur, wenn das echte Ding sie braucht oder eine Anleitung im Spiel sie ausdrücklich verlangt („erst …, dann …“); Nummern in einem Rezept allein verlangen keine (Team-Entscheidung 18.11.2026)
   - Informationen (was liegt wo)
   - Tätigkeit
   - Folge
   - Mechanik mit Auswertung und Toleranz
   - Lösungspfad
   - typische Fehlwege und ihre Folgen
   - gestufte Hilfen (Platzhalter „siehe Abschnitt Hilfen“)
   - Rückfallebene: keine, außer ein begrenzter Vorrat ist unvermeidbar (siehe Spielmechanik: besser keiner); KI-Tore haben nie eine
5. **Übrige Rätsel knapp,** je drei bis fünf Zeilen: was man sieht, was man tut und wie sich die Dinge dabei bewegen, die Lösung, wohin sie führt.
6. **Zweierteam:** echte Gesprächsanlässe oder verteilte Informationen, keine Tricks wie „beide tippen gleichzeitig“.
7. **Hilfen:** In den Schritten 0–5 fehlt dieser Abschnitt; wo das Storyboard Hilfen braucht, steht der Platzhalter „siehe Abschnitt Hilfen“. Den Abschnitt schreibt nach Schritt 5 der Skill „escape-game-hilfen“ nach seinem Ausgabeformat (dort Abschnitt 7), mit Stufen nach Zech.
8. **Warum-Prüfung:** für Rahmen und Rätsel mit Grund, jeweils mit der Stelle, an der die Geschichte die Frage beantwortet.
9. **Lehrkraft-Notiz:** Einbettung je Rätsel nach dem Maßstab seiner Art, Mathematik bzw. Fach getrennt, verbleibende Schwächen, offene Fragen für einen Spieltest.
10. **Stilleitfaden** (Format unten): eine Seite mit Bildstil, Farbwelt und Licht, Ort und Zeit, Stilvorlagen, Figuren mit großen Erkennungsmerkmalen, Stimmungs-Elementen, Musik und Klängen, Materialien für Rätsel im Bild.
11. **Bildschirme und Bilder** (Format unten): je Bildschirm, was man sieht, welches Bild (übernehmen, bearbeiten oder neu), welche Rätsel und Klickziele dort sitzen und welche Stimmungs-Elemente. Lage und Koordinaten legt das Storyboard nicht fest; die Bild-KI gestaltet frei, der Bau misst danach nach. Ausnahme Suchrätsel: Wie sichtbar ein Versteck ist, ist Inhalt und steht hier. Wo ein Rätsel im Bild sitzen soll (ein Schloss am Koffer statt eines Kastens darüber), steht das hier. **Ein Ding, eine Beschreibung:** Jedes Ding, das in mehreren Ansichten vorkommt (Raum, Nahansicht, Leseansicht, Inventar, Abschluss), bekommt hier genau eine Beschreibung (Gestalt, Material, Farbe, Anzahl, Zustände) mit einer kurzen Kennung (etwa `elemente_tuer`), auf die alle Ansichten verweisen; eine Nahansicht nennt ihren Raum und zeigt dasselbe Ding vergrößert (Team-Entscheidung 18.11.2026, Gegentrank: Tür, Pult-Buch, Zettel, Gewichte, Rolle wichen ab). Liegen alle Handlungen eines Raums in einer Arbeitsansicht, ist sie der Bildschirm des Raums; ein vorgeschaltetes Raumbild gibt es dann nicht (Team-Entscheidung 18.11.2026, „Wo man es sieht, kann man es tun“).

Halte den Detailgrad schlank. Der Hauptteil umfasst etwa 150 Wörter pro Spielminute, höchstens etwa 6.000 Wörter. Nicht mit zählen Kurzfassung, Abschnitt „Hilfen“ (er enthält die Hilfetexte vollständig), „Festlegungen für den Bau“, Stilleitfaden, „Bildschirme und Bilder“ und Änderungsabschnitte. Ein 15-Minuten-Spiel ist also deutlich kürzer.

### 5. Storyboard prüfen

Wiederhole die Prüfungen a und b sowie die Hängeprüfung (Prüfauftrag d) am ganzen Storyboard, jeweils mit frischen Prüfern. Die Hängeprüfung läuft hier vor den Hilfen; ihre Stellen ohne Hilfe sind die Bedarfsliste für den Skill „escape-game-hilfen“. Erst jetzt prüfst du Umgehung und Robustheit der zentralen Rätsel: Probieren, Augenmaß, Messfehler. Arbeite die Befunde einmal ein, nach der Regel „Vereinfachen vor Begründen“. Prüfe danach, ob der Einstieg noch so einfach ist wie vorher.

Danach entwirft der Skill „escape-game-interaktion“ jede Handlung Schritt für Schritt samt Probeseite, und das Team spielt die Probeseite an, bis es zufrieden ist (Skill make-game, Schritt 1b). Erst dann schreibt der Skill „escape-game-hilfen“ den Abschnitt „Hilfen“ ins Storyboard und prüft ihn (Stufenprüfung, Verratstest, Regelprobe, Warten- und Raten-Rechnung; dort Abschnitt 6). Dann folgt Schritt 6.

### 6. Widerspruchsprüfung, Ausgabe und Freigabe

Dieser Schritt läuft, nachdem der Skill „escape-game-hilfen“ den Abschnitt „Hilfen“ geschrieben und geprüft hat. Ein frischer Prüfer prüft das ganze Storyboard mit dem Abschnitt „Hilfen“ und der Datei hilfen_<spiel>.md auf Stellen, die noch einen alten Stand beschreiben (alte Zahlen, Regeln, Fehlerfolgen): Widerspruchsprüfung nach Schritt 1 und Prüfauftrag „Widersprüche“ des Skills „escape-game-szenenliste“; Testprotokolle werden nur als veraltet vermerkt. Zahlen werden danach erneut per Code nachgerechnet. Gib Kurzfassung, Storyboard mit Abschnitt „Hilfen“, eine kurze Übergabenotiz und eine **Freigabeseite** ab: offene Entscheidungen je mit Vorschlag, ungewöhnlich aufwendige Mechaniken mit einem Satz zum Aufwand, bewusste Abweichungen von den gemeinsamen Vorgaben (Festlegungen für den Bau); bei Nachbauten ist das die Änderungsseite (N5). Der Hauptagent gibt das Storyboard damit frei (Freigabe 2); bei Mitsprache „Begleitet“ gibt es zusätzlich der Auftraggeber frei.

**Reihenfolge:** Schritte 0–5 dieses Skills → auf Wunsch „escape-game-vorschauvideo“ (auf dem Storyboard; Hänger gehen hierher zurück) → Skill „escape-game-interaktion“ (Handlungen, Probeseite; Halt: Team spielt die Probeseite an) → Skill „escape-game-hilfen“ (schreibt und prüft den Abschnitt „Hilfen“) → Schritt 6 (Widerspruchsprüfung, Ausgabe, Freigabe) → „escape-game-szenenliste“ → Bilder (Skill „escape-game-bilder“) → Bau (Skill „escape-game-bau-frei“) → Intro-Video, falls in Schritt 0 gewählt (Skill make-game, Schritt 8b, mit der Spielmusik aus dem Bau; Halt: Team sieht das Video an) → Anspielrunden ohne Prüfungen dazwischen (Schritt 8a; Halt: Team spielt an) → finale Vollprüfung (Skill „escape-game-spielpruefung“) → Freigabe 3; die ganze Kette steht im Skill „make-game“. Ändert ein Fund aus den Anspielrunden das Storyboard, schreibst du die Änderung ein, ohne die Prüfungen dieses Skills laufen zu lassen; alles prüft die finale Vollprüfung (Team-Entscheidung 18.11.2026). Die Hängeprüfung läuft vor den Hilfen (Schritt 5, Bedarfsliste) und danach nur, wenn der Skill „escape-game-szenenliste“ sie verlangt (dort Schritt 4). Der Bau bekommt Storyboard und Szenenliste; bei Abweichungen gilt das Storyboard. Hängebefunde späterer Schritte fließen ins Storyboard zurück. Die Notiz sagt, was geprüft wurde (Zahlen per Code, Prüfer-Durchgänge, was nicht unabhängig war) und was nicht (kein Spieltest). Originalbeispiele, eigene Entwürfe und bestätigte Urteile bleiben getrennt.

### Bestehendes Storyboard auf eine neue Skill-Fassung bringen

Pflicht sind Widerspruchsprüfung (Schritt 6), Prüfauftrag b und d und die Raten-Rechnung; der Ziel-Test a nur, wenn sich der Einstieg ändert. Die Spielkarte wird nur neu freigegeben, wenn sich die Rätselkette ändert (Rätsel, Reihenfolge, was wohin führt), nicht für eine umgebaute Knobelei, die dasselbe liefert. Alte Hilfe-Angaben tragen bis zum Hilfen-Skill die Markierung „(wird durch Abschnitt Hilfen ersetzt)“. Änderungen stehen in einem eigenen Abschnitt.

## Nachbau eines alten Editor-Spiels

Alte Editor-Spiele werden über diesen Weg nachgebaut; welche und wie viele, ist offen. Jedes wird einmal nachgebaut und danach nur noch als Storyboard gepflegt. Ein Nachbau läuft über ein **Nachbau-Storyboard** in denselben Formaten wie ein neues Spiel und danach über dieselbe Kette (Hilfen, Szenenliste, Bau). Grundsatz: **Der Inhalt bleibt, die Inszenierung wird besser.** Inhalt sind Aufgaben, Zahlen, Lösungen, Lösungswege, Rätselkette, Fristen, Hilfen, Rückmeldungen, Texte mit Inhalt und die Sichtbarkeit von Verstecken. Inszenierung sind Bilder, Stimmung, bewegte Figuren und wie ein Rätsel im Raum sitzt (ein echtes Schloss statt eines aufgesetzten Feldes).

**Reihenfolge beim Nachbau:** N1 → Freigabe 1 → N2–N4 → Prüfungen beim Nachbau → auf Wunsch Vorschauvideo → Skill „escape-game-interaktion“ (Probeseite, Team spielt an) → Skill „escape-game-hilfen“ (mit den Nachbau-Regeln aus N3) → Schritt 6 → N5 → Freigabe 2 → Skill „escape-game-szenenliste“ → Bilder → Intro-Video, falls gewählt → Bau → Anspielrunden → finale Vollprüfung (wie oben, „Reihenfolge“). Freigabe 1 und 2 gibt der Hauptagent (Team-Entscheidung 01.11.2026, Zuständigkeit); sie sind bei jedem Nachbau Pflicht, die Wahl der Mitsprache (Schritt 0) gilt beim Nachbau nicht. Die Spielkarte wird nicht eigens freigegeben, sondern mit Freigabe 2.

**Eingang.** Der ganze Ordner `original/` aus dem Konverter für Editor-Exporte (`convert_exitgame.py`, Anlage des Skills make-game, dort Schritt 0): `uebersicht.md`, `szenen/`, `texte.json`, `loesungen.json`, `ki-figuren.md`, `sondercode/` (eigene Mini-Rätsel, etwa IFrame oder Geometrie-Applets; sie gehören in die Mathe-Tabelle), `funktionen.md` und `vorschau/`; dazu `paket/layout.json` (Lagen im alten Format 1280 × 720), `paket/assets/manifest.json` (Bild-IDs) und die Bilder in `paket/assets/img/`. Die Spalte „Status“ in `funktionen.md` stammt aus der Übersetzungstabelle des alten Players und gilt nicht; die Datei ist nur die Liste der Editor-Funktionen des Originals, und jede davon kommt im Nachbau-Storyboard als Inhalt oder als Editor-Trick (N2) vor. Dazu der Play-Link des alten Spiels, wenn es ihn noch gibt. Aus Schritt 0 fragst du beim Nachbau nur: Spielart und letzte Stufe mit oder ohne Lösung (Nr. 6), Vorschauvideo (Nr. 9) und Intro-Video (Nr. 10). Der Bildstil folgt dem Original (Nr. 8), alles andere steht im Original. Ein Intro-Video erzählt beim Nachbau nur die vorhandene Geschichte des Originals, ohne neue Hinweise, und der Mathekern bleibt unverändert (Entscheidung 18.11.2026); sein Abschnitt „Start“ steht als „Inszenierung (neu)“ auf der Änderungsseite (N5).

**N1. Mathe-Tabelle (Inhaltskern).** Vor jedem Entwurf hältst du den Inhaltskern fest (Format unten): je Rätsel Aufgabe, gegebene Zahlen, Lösung mit erlaubten Schreibweisen und Toleranz, Lösungsweg, Fundstelle im Original. Zahlen, die nur in alten Bildern stehen, lesen zwei frische Agenten unabhängig ab; ein Skript rechnet jede Lösung aus den abgelesenen Daten nach. Weichen Ablesungen oder Rechnung ab, entscheidest du nicht beim Schreiben: Der Fall kommt auf die Liste „Fehler des Originals“ (Mathefehler, widersprüchliche Angaben, Sackgassen, Bedienfehler des Editors). Der Hauptagent gibt Mathe-Tabelle und Fehlerliste frei (Freigabe 1) und entscheidet jeden Fehler des Originals mit Grund; bei Einträgen der Fehlerliste gilt danach sein Wert.

**N2. Nachbau-Storyboard.** Schreib das Storyboard in den Formaten von Schritt 4. Übernimm Rahmen, Räume, Rätselkette, Rätsel, Fristen, Hilfen, Rückmeldungen und Texte mit Inhalt **wörtlich** aus dem Original; verbessere nur Rechtschreibung und Zeichensetzung und liste jede solche Korrektur. Erfinde keinen Inhalt: keine zusätzlichen Hilfen, Tipps, Markierungen, Leucht-Hinweise, keine umformulierten Aufgaben. Im Pythagoras-Pilot (Nachbau ohne diese Regel) kamen 67 Texte ohne Gegenstück im Original und Leucht-Hinweise ins Spiel; das darf sich nicht wiederholen.
- **Kennzeichen** je Element: „Original“, „Inszenierung (neu)“, „Inszenierung (neu, Grauzone)“, „Stimmung (neu)“ oder „Inhalt (neu, Freigabe nötig)“. Nach Freigabe 2 wird aus Letzterem „Inhalt (neu, freigegeben)“; Abgelehntes wird gestrichen.
- **Original geht vor.** Beim Nachbau gehen Original und Mathe-Tabelle den Regeln aus „Was immer gilt“ und „Spielmechanik“ vor. Verstößt das Original dagegen (keine Rückmeldung bei Fehlern, ratbar, Einstieg zu lang), steht das als Vorschlag auf der Änderungsseite; bis zur Entscheidung gilt das Original, und die Szenenliste führt den Punkt unter `offen`.
- **Beschreiben statt ändern.** Spielkarte, Zeitschätzung, Zweierteam, Warum-Prüfung und Lehrkraft-Notiz beschreiben das Original. Längen- und Formvorgaben (Einstieg in zwei Sätzen, Wortgrenze, Balance, Spielzeit) gelten nicht für übernommene Texte.
- **Editor-Tricks** sind technische Behelfe ohne Wirkung aufs Lösen (Timer nur zum Weiterschalten, Platzhalter-Szenen, aufgesetzte Eingabefelder); sie werden nicht nachgebaut, sondern durch die Inszenierung ersetzt. Eine Frist, Strafzeit oder zeitgesteuerte Hilfe des Originals ist Inhalt: Sie bleibt oder kommt als Vorschlag auf die Änderungsseite.

**N3. Aufwertung.** Frei ist alles, was das Lösen weder leichter noch schwerer macht: bessere Bilder, bewegte Figuren, Tiere, Ton, Rätsel im Bild statt im Kasten, flüssigere Wege. Ändert eine neue Bedienung die Kosten des Ratens (Buchstabenräder statt Tasten, Ziehen statt Tippen), ist das eine **Grauzone**: „Raten gegen Denken“ wird für dieses Rätsel neu gerechnet, und der Fall steht auf der Änderungsseite. Für den Skill „escape-game-hilfen“ gelten beim Nachbau diese Regeln (gib sie ihm mit): Hilfetexte des Originals bleiben wörtlich und bekommen eine Stufe nach Zech; Lücken füllt er nur als „Inhalt (neu, Freigabe nötig)“; keine Hilfen in der Welt (Glänzen, Hervorhebungen), die das Original nicht hat. Zeitleiter und Freigaberegeln des Hilfen-Skills ersetzen Editor-Timer (steht auf der Änderungsseite). Eigenheiten des Originals, die das Lösen nicht entscheiden (Uhren, die bei jedem Betreten neu starten, Ausblenden nach Zeit, einmalige Anzeigen ab Spielstart, Wiederholungen), werden schlicht umgesetzt oder entfallen, ohne eigenen Aufwand (Team-Entscheidung 01.11.2026). KI-Prompts werden nach seiner Vorlage neu gefasst; Wissen, Rolle und Kriterien stammen nur aus `ki-figuren.md`; der Verratstest ist Pflicht, der neue Prompt steht auf der Änderungsseite.

**N4. Bildschirme und Bilder.** Je Bildschirm gilt: übernehmen (Normalfall), bearbeiten (etwas kommt dazu oder wird ersetzt, etwa das Schloss) oder neu (nur wenn es das Bild nicht gibt). Gib bei übernehmen und bearbeiten die Bild-ID des Originals als Quelle an.
- **Format 4:3:** zuschneiden nur, wenn kein Klickziel, keine Zahl und kein Hinweis abgeschnitten wird; sonst oben und unten erweitern.
- **Lagen:** Bei übernommenen Bildern gelten die Lagen aus `paket/layout.json`. Bei bearbeiteten und neuen Bildern gestaltet die Bild-KI frei, außer bei Suchrätseln: Dort legt das Storyboard fest, wie sichtbar das Versteck ist, denn der Ort ist die Antwort. Original-Klickziele unter der Mindestgröße kommen auf die Änderungsseite.
- **Mathe und Text in alten Bildern** (Ausnahme zur gemeinsamen Vorgabe): Sie bleiben Originalpixel; die Bild-KI verändert diese Bereiche nie (beim Bearbeiten nur die Zielfläche übernehmen). Jede solche Stelle steht in der Tabelle „Bildschirme und Bilder“ als „Text/Mathe im Bild (nicht übersetzbar)“; ob das Programm sie nachzeichnet, entscheidet der Hauptagent mit Freigabe 2.

**N4a. Texte des Originals behalten ihr Aussehen** (Team-Entscheidung 01.11.2026): Zeichnet das Programm einen Originaltext (Notiz auf einer Postkarte, Beschriftung einer Kiste), dann wie im Original: auf dem Gegenstand statt als Bildunterschrift, in passender Schrift (Handschrift bleibt Handschrift), mit Lage, Drehung, Größe und Zeilenumbrüchen des Originals. Das Storyboard nennt je solchem Text, wo und wie er steht. Ein Text, den man erst in der Nahansicht lesen soll (klein und schräg auf einem Gegenstand), ist ein Bilddetail und darf unter 17 pt liegen; lesbar groß muss er dort sein, wo er gelesen wird. Aufwerten heißt: nie schlichter als das Original.

**N5. Änderungsseite.** Eine Seite für Freigabe 2 mit allem, was nicht „Original“ ist: neue Inszenierung je Raum, Grauzonen mit Rechnung, vorgeschlagene neue Inhalte (auch Hilfen und KI-Prompts), Rechtschreibkorrekturen, behobene oder zu entscheidende Fehler des Originals, weggelassene Editor-Tricks, Text/Mathe im Bild. Der Hauptagent gibt Storyboard, Stilleitfaden und Änderungsseite zusammen frei (Freigabe 2) und hält jede Entscheidung mit Grund fest.

**Prüfungen beim Nachbau.** Pflicht sind die Fachprüfung (2c) gegen die Mathe-Tabelle, Prüfauftrag b, die Hängeprüfung (d), „Raten gegen Denken“ für jedes Rätsel mit geänderter Bedienung und die Widerspruchsprüfung (Schritt 6). Der Ziel-Test (a) nur, wenn sich der Einstieg ändert. Ein Skript vergleicht jeden Text mit Kennzeichen „Original“ mit `texte.json` (Textvergleich per Skript). Ein eigener frischer Prüfer vergleicht Nachbau-Storyboard und Original nur unter einer Frage: Was hilft oder erschwert beim Lösen, das nicht im Original steht oder nicht als „Inhalt (neu, Freigabe nötig)“ gekennzeichnet ist? Befunde der Prüfer, die Schwächen des Originals betreffen, behebst du nicht stillschweigend: Sie kommen als Vorschlag auf die Änderungsseite.

## Zeitschätzung

Schätze jedes Rätsel aus seinen konkreten Schritten, nicht aus der Zahl der Rätsel. Richtwerte für ein Zweierteam der Sek I, die erst im Spieltest kalibriert werden:

| Schritt | Minuten |
|---|---|
| Lesen (Hinweis, Rezept, Brief) | 0,5–1,5 |
| Suchen im Raum | 0,5–2 |
| Idee finden (Problemlöseschritt) | 0,5–4 |
| Rechnen, je Rechenschritt | 0,5–2 |
| Handeln am iPad (ziehen, abmessen, einsetzen) | 0,5–2 |
| ein typischer Fehlversuch samt Korrektur | 0,5–3 |

Dazu kommen Einstieg und Finale (zusammen etwa 3–5 min), Wege und 15 % Puffer für Hilfen und Erstspieler. Für Wege gilt: etwa 20 s je Raumwechsel, und wer erkundet, wechselt etwa doppelt so oft wie auf dem Idealweg. Schätzungen sind erfahrungsgemäß zu optimistisch, die Prüfer schätzten im Testlauf 5–10 min mehr. Weise in der Spielkarte eine Tabelle aus: Rätsel, Art, Schritte, Minuten, Summe. Die Minutenspalte der Spielkarte hat je eine Zeile für Einstieg und Finale und endet mit der Summenzeile „Spalte + Wege + Puffer = Gesamt“. Gib zwei Anteile an: den Anteil der Rätselzeit in Mathe-Rätseln (inklusive Lesen und Handeln) und die reine Denk- und Rechenzeit. Der zweite Wert ist deutlich kleiner. Liegt die Summe oder die Balance daneben, werden Knobeleien ergänzt oder gestrichen, bevor an der Mathematik gekürzt wird.

## Spielmechanik ohne Sackgassen und Umgehung

Hier fanden die Prüfer in Testläufen wiederholt Fehler:
- **Raten gegen Denken.** Kein Rätsel darf sich durch Ausprobieren lohnen. Die Mittel gelten in dieser Reihenfolge:
  1. **Ausprobieren zu aufwendig machen (Vorrang).** Es gibt viele vollständige Möglichkeiten (feinere Schritte, mehrere Teile zugleich), die Rückmeldung kommt nur für die ganze Eingabe, und sie nützt nur, wer gerechnet hat: „Der Trank ist trüb“ statt „zu schwach“ oder „zu stark“. Wer rechnet, erkennt die Richtung selbst. Beim Steinkreis waren 12 volle Kreise so schnell geraten wie gerechnet; mit Steinen von 2 bis 9 Zacken je Farbe sind es 315. Eine Rückmeldung mit Richtung (zu viel, zu wenig) oder mit den richtigen Teilen erlaubt Halbieren und Ausschließen. Was eine Rückmeldung darum sagen darf (Richtung, genannte Teile, Reihenfolge der Teile, kostenlose Rückmeldungen, Fehlmuster-Sätze), regeln die Rückmelderegeln im Skill „escape-game-hilfen“, Abschnitt 2.
  2. **Strafzeit in Spielzeit (nachrangig).** Die Uhr springt vor, und die Frist hat eine Folge. Strafzeit allein genügt nicht, wenn Raten in Echtzeit schneller ist als Denken. Die Folge der Frist verrät nichts, weder Lösung noch Hilfe: Sonst wird Strafzeit zur Abkürzung, denn schnelle, sinnlose Versuche verbrennen Spielzeit bis zur Frist (Gegentrank: Mitternacht nannte die Mischung).
  3. **Nie echtes Warten.** Niemand sitzt wartend vor dem iPad. Animationen dauern Sekunden, die Bedienung wird nicht gesperrt.
  4. **Vereinfachen oder streichen.** Hat eine Kernidee nur wenige Möglichkeiten (Zweierwahl), wird sie vereinfacht oder gestrichen.

  **Kriterium**, per Code für Mathe-Rätsel und Knobeleien mit Kernidee (ein Schritt „Idee finden“), nicht für reine Suchrätsel. Rechne in Echtzeit je Versuch aus der festgelegten Bedienung. **Blind raten:** zufällige Reihenfolge ohne Wiederholung, Mittelwert. **Teil-Raten und Raten mit allen Hilfen:** beste Strategie mit allen Rückmeldungen (Halbieren, Ausschließen, Hochzählen), kürzester Weg durch die Kandidaten. Denken heißt fehlerfrei, mit Lesen und Handeln. Es gilt:
  - **Blind raten** braucht im Mittel (zufällige Reihenfolge ohne Wiederholung) mindestens doppelt so viel Echtzeit wie Denken an diesem Rätsel.
  - **Teil-Raten** (alles denken außer einer Kernidee, auch Muster nutzen, die die Anordnung des Materials nahelegt, etwa „datiert, undatiert, datiert …“) ist nie schneller als Denken, auch auf dem kürzesten Weg durch die Kandidaten.
  - **Raten mit allen Hilfen** bis zur Lösung ist nie schneller als Denken. Das rechnet der Skill „escape-game-hilfen“ nach (Abschnitt 6 d).
  - Ein **ratendes Team** ist in Spielzeit später fertig als ein mittleres Team, das rechnet; ohne Spieluhr gilt Echtzeit.
  - **Zeit verbrennen:** Kosten Versuche Spielzeit, rechne auch ein Team, das mit den schnellsten Versuchen bis zur Frist geht. Es darf nicht schneller fertig sein als ein Team, das denkt.
  - **Zufallstreffer:** Keine Kombination typischer Fehlwege ergibt die Lösung (alle Kombinationen prüfen). Bei Cholera hoben sich „Nadeln statt Kranke“ (1 Nadel = 10 Kranke) und „auf 1.000 statt 100“ auf; Maßstäbe von Darstellungen nie gleich dem Faktor eines Fehlmusters wählen.

  Richtwerte je Handgriff: ziehen 3 s, tippen 1 s, kurzen Satz lesen 3–5 s, Antwort zur Sache tippen 20 s, KI-Antwort lesen 10 s. Bei getippten Antworten zählen die naheliegenden Kombinationen verfügbarer Zahlen und Begriffe als Möglichkeiten. Ändern die Festlegungen für den Bau Bedienung oder Kosten je Versuch, werden „Raten gegen Denken“ und die Rechnungen des Hilfen-Skills (Abschnitt 6 d) neu gerechnet. Fehlversuche dürfen die Hilfen nicht beschleunigen, sonst wird Scheitern zur Abkürzung (Skill „escape-game-hilfen“). Beispiel Gegentrank: Mit „blau = zu schwach, gold = zu stark“ fand man 400 ml durch Halbieren in höchstens vier Versuchen; erst „trüb“ ohne Richtung und ein Messbecher mit 25-ml-Strichen machen Raten deutlich langsamer als Rechnen.
- **Begrenzte Vorräte** führen ohne Rückfallebene in eine Sackgasse (Vorrat verbraucht), mit Rückfallebene zur Umgehung (absichtlich scheitern, dann kommt die Hilfe). Besser ist Ausprobieren zu aufwendig, ergänzend Strafzeit („die Turmuhr springt vor“) mit klarer Folge der Frist.
- **Hilfen** sind gestuft. Ob die letzte Stufe die Lösung zeigt, entscheidet der Auftraggeber in Schritt 0; gibt es sie, kommt sie nur auf Wunsch und erst spät. Alle Stufen funktionieren ohne Internet. Wann welche Stufe kommt (Zeitleiter, Freigaben), regelt der Skill „escape-game-hilfen“, Abschnitt 3.
- **Auswahlrätsel** (eine von drei Karten, eine von drei Pumpen) brauchen neutrale Formulierungen und Kosten für Fehlversuche, sonst klickt man sich durch. Ohne Spieluhr kostet nur Echtzeit; dann braucht es genug Möglichkeiten.
- **Lernziel nicht vorgeben:** Wenn das Wählen der Vergleichsgruppe das Lernziel ist, darf die Tafel sie nicht schon beschriften, und die Rückmeldung darf sie nicht verraten (Mittel 1).
- **Eingabeform darf die Kernidee nicht tragen:** Überschriften, Einheiten und Auswahllisten verraten oft, was zu denken ist. „Von 100 Einwohnern“ auf der Cholera-Tafel verriet den Anteil, eine Auswahl „Anzahl/Anteil“ wäre eine billige Zweierwahl. Besser: Balken ohne Einheit, sie erscheint erst nach der Lösung.
- **Voreinstellungen verschenken nichts:** Startet ein Regler oder Balken auf einer richtigen Antwort (etwa 0), ist sie geschenkt; besser ein Startwert, der nirgends Lösung ist, oder ein leeres Feld.
- **Daten konsistent halten:** Zähler und Nenner müssen dieselbe Gruppe betreffen. Material, das später gebraucht wird, muss vollständig sein.
- **Erst der Bedarf, dann der Fund:** Die Spielenden sehen zuerst, dass etwas fehlt, und suchen dann danach. Beispiel: Der Keller ist dunkel, an der Laterne steht eine Zunderdose mit leerem Fach, auf den Deckel ist der passende Pilz gemalt. Kein Rätsel setzt voraus, dass man etwas „nebenbei“ oder auf Vorrat eingesteckt hat. Wer etwas vergisst, kann zurücklaufen; das kostet nur Zeit.
- **Wissen, das Schüler nicht haben, steht im Spiel:** Setzt ein Rätsel Sach- oder Weltwissen voraus, das man in der Sek I nicht erwarten kann (eine alte Technik wie Feuermachen mit Zunderschwamm, ein Naturvorgang, ein altes Werkzeug), liegt im selben Raum eine Quelle, die es erklärt: eine Schriftrolle, eine Buchseite, eine Anleitung zum Aufklappen. Sie erklärt nur das fehlende Wissen, also das Prinzip (der Pilz fängt den Funken von Stahl und Stein und glüht), nicht jeden Handgriff: Was man daraus folgern kann (Gras an die Glut, Flamme an den Docht), bleibt Rätsel (Team, 17.11.2026: „viel zu genau“). Die Quelle ist kurz und klar: zwei, drei einfache Sätze, die geradeheraus sagen, wozu das Ding taugt (Zunderschwamm fängt Funken, damit macht man Feuer), nicht verklausuliert oder blumig, die Überschrift nicht im Text wiederholt (Team-Entscheidung 18.11.2026: „kurz und knapp, nicht so verklausuliert, nicht so viel Text“). Ein kurzer echter Hintergrund in einem Satz ist gut (Ötzi trug Zunderschwamm bei sich). So wirkt das Rätsel nicht beliebig, und die Spielenden lernen nebenbei etwas (Team-Entscheidung 17.11.2026, Gegentrank: „sonst klingt das für die total random, dass ich mit einem Pilz Feuer mache“). Die Quelle erklärt das Prinzip, nicht den Fundort. Prüfe jedes Rätsel darauf, ob ein Siebtklässler das nötige Wissen hat; wenn nicht, plane die Quelle ein.
- **Plausible Hindernisse:** Ist etwas unerreichbar, muss es auch so aussehen, und die Lösung muss physikalisch gehen. Ein Rucksack unter einer offenen Treppe lädt zum Hineinkrabbeln ein; in einem schmalen, tiefen Spalt zwischen Treppe und Wand reicht der Arm sichtbar nicht hin, und der Schürhaken zieht ihn am Riemen hoch. Aus einem Spalt in einer Verkleidung bekäme man ihn auch mit dem Haken nicht.
- **Nichts im Raum macht das Rätsel überflüssig:** Brennt neben der kalten Laterne ein Kamin, zündet man sie dort an. Prüfe, ob ein naheliegendes Mittel im Spiel den Weg abkürzt, und nimm es heraus. Das gilt auch für Informationen, etwa einen Plan, der schon zeigt, was ein Rätsel ermitteln soll. Prüfer finden das nur auf gezielte Frage (Prüfauftrag b).
- **Keine Pauschal-Abkürzung** (Team-Entscheidung 20.11.2026): Prüf bei jedem Rätsel, ob man es umgeht, indem man einfach alles tut oder alles meidet: alle Ventile zudrehen, alle Stufen einbauen, alles mitnehmen, alle Kabel stecken. Dann braucht man das Wissen nicht. Besonders anfällig sind Rätsel, deren Ziel ein Ausschließen ist („finde die gefährliche Flasche“). Bau das Rätsel so, dass man etwas Bestimmtes **braucht und benutzt** (die Brennstoffzelle braucht genau Wasserstoff und Sauerstoff) oder dass „alles“ eine echte, sichtbare Folge hat (ohne Sauerstoff erstickt die Flamme, ohne Kühlung läuft der Motor heiß). Anlass: Gaslabor der Idee Glutnacht („warum drehe ich nicht einfach alle zu?“).
- **Gesten passen zur Handlung:** Die Geste ahmt nach, was man in Wirklichkeit tut, etwa mit dem Feuerstahl über den Feuerstein wischen statt den Finger daraufzuhalten.
- **Rückmeldung früh, Folgefehler billig:** Zeigt sich ein Fehler erst zwei Räume später, darf er nicht den ganzen späteren Fortschritt kosten. Beispiel: Falsch gewogenes Kraut verdirbt nur das Kraut (5 min), nicht den fertigen Trank.
- **Ohne Vorwissen keine Eingabe:** Braucht eine Station Wissen aus einem anderen Raum, nimmt sie keine beliebige Eingabe an, und die Welt zeigt, was fehlt (etwa ein leeres Rezeptpult am Kessel). Einen Satz dazu sagt höchstens eine Figur mit tragender Rolle in der Geschichte; die helfende Figur sagt es nur auf Frage (gemeinsame Vorgaben, Bedienung 12).
- **Zeitbudget für schwache Teams:** Rechne die Frist nicht nur für ein mittleres, sondern auch für ein langsames Team mit mehreren Fehlern durch. Es soll knapp reichen. Lege fest, wo es nach Ablauf der Frist weitergeht, möglichst am letzten Raum statt am Spielanfang; was dann geschieht, verrät nichts (Mittel 2). Ein Spiel ohne Frist ist erlaubt (eine Frist nur fürs Kriterium wäre Flicken); dann muss das langsame Team in die Unterrichtszeit passen, sonst wird zuerst bei Knobeleien gekürzt.
- **Natürliche Gesten zulassen:** Werden zwei Gesten naheliegend versucht (Becher unter den Hahn halten, Hahn auf den Becher ziehen), gelten beide. Naheliegende falsche Gesten beantwortet die Welt sichtbar und ohne Satz (das Ding gleitet zurück, der Hahn bleibt zu), so dass man versteht, warum; erklären tut es die helfende Figur nur auf Frage (gemeinsame Vorgaben, Bedienung 11 und 12).
- **iPad-Bedienung:** keine winzigen Ziele (Mindestgrößen: gemeinsame Vorgaben), keine Ketten ungewohnter Gesten, kein Mikrofon im Klassenraum. Für Zahlenwerte gibt es +/−-Tasten statt Feinziehen. Braucht ein Rätsel Rezept oder Messwerte aus einem anderen Raum, sind sie ein mitnehmbares Ding, das man im Inventar antippen und ansehen kann (gemeinsame Vorgaben, Bedienung 8); dauerhaft sichtbares Material daneben gibt es nur, wenn der Steckbrief es festlegt. Ob es ein Notizbuch zum Rechnen oder dauerhaft sichtbares Material gibt, legt jedes Storyboard ausdrücklich fest; einen Standard gibt es nicht.

## Formate

**Ideenkarte**
```
Titel:
Format: klassisches Escape (Notlage) / Auftrags- oder Hilfespiel
Setting: Rätselort / realistischer Ort
Einstieg (höchstens 2 Sätze): Wo bin ich, was ist los, was will ich erreichen?
Räume (Stichworte):
Zentrales Rätsel
- Rätselart (mit Grund / davon Code / ohne Grund):
- Vorher / Material:
- Handlung (konkret auf dem iPad):
- Mathematik bzw. Fach:
- Folge (auch bei Fehlern):
Weitere Rätsel (Stichpunkte, je mit Rätselart bzw. „nichtmathematisch“):
Zahlen und Lösung des zentralen Rätsels (2–4 Zeilen):
```

**Spielkarte**
```
Rahmen (2 Sätze, bei Hilfespielen mit unserer Rolle) | Erzähltiefe | Spielzeit
Räume und Navigation (wie kommt man wohin?)
| Nr | Raum | Rätsel in einem Satz | Art | Mathematik/Fach | liefert → | Minuten |
Je eine Zeile für Einstieg und Finale
Summenzeile: Spalte + Wege + Puffer = Gesamt
Zeitschätzung: Schritte je Rätsel, Summe, Anteil Mathematik/Knobeleien
Gegenstände und Informationen, die Räume verbinden
Finale
Abgleich der Gesamtsumme mit der Spielzeit
```

**Stilleitfaden** (eine Seite; wird mit dem Storyboard freigegeben)
```
| Feld | Inhalt |
| Bildstil | fotografisch-realistisch / gemalt / Comic … |
| Farbwelt und Licht | Grundfarben, Tageszeit, Lichtstimmung |
| Ort und Zeit | wo und wann das Spiel spielt |
| Stilvorlagen | 2–3 Bilder, an denen sich alle neuen Bilder orientieren (beim Nachbau: alte Bilder mit ID) |
| Figuren | je Figur: Name, Rolle, große Erkennungsmerkmale (kleine gehen in der Bilderzeugung verloren), bewegt sich ja/nein |
| Stimmungs-Elemente | Tiere, Bewegungen, Kleinigkeiten ohne Inhalt |
| Musik und Klänge | Musikrichtung, Geräusche je Raum |
| Materialien für Rätsel im Bild | woraus Schlösser, Tafeln, Schilder sind |
| Schriften | je Textart (Notiz/Handschrift, Beschriftung auf Gegenständen, Schild, Kreide, Bedientexte): Schriftcharakter (etwa Handschrift, Schreibmaschine, Serifen), Farbe, Wirkung (zart, kräftig); beim Nachbau wie im Original. Der Bau wählt daraus eine frei nutzbare Schrift, die mit dem Spiel ausgeliefert wird |
```

**Bildschirme und Bilder**
```
| Bildschirm | Raum | Was man sieht | Bild: übernehmen / bearbeiten / neu (Quelle, was sich ändert) | Rätsel und Klickziele hier | Stimmung |
```

**Mathe-Tabelle** (nur Nachbau; Freigabe 1)
```
| Rätsel | Aufgabe (wörtlich) | gegebene Zahlen | Lösung (erlaubte Schreibweisen, Toleranz) | Lösungsweg | Fundstelle im Original | abgelesen von | nachgerechnet |
Darunter: Fehler des Originals | Stelle | Befund | Vorschlag | Entscheidung des Hauptagenten (mit Grund)
```

## Prüfauftrag a: Ziel-Test

Gib dem Prüfer wörtlich diesen Auftrag und dazu nur den Einstiegstext, bei Intro-Video die Sprechertexte des Abschnitts „Start“ in ihrer Reihenfolge:

> Du bekommst nur den Einstiegstext eines Mathematik- oder MINT-Escape-Games für Schülerinnen und Schüler (Sek I, iPad, Zweierteam), so wie er zu Spielbeginn auf dem Bildschirm steht oder im Intro-Video gesprochen wird. Sonst weißt du nichts. Antworte knapp, auf Deutsch, in genau dieser Form:
> 1. Wer sind wir? (ein Satz)
> 2. Was sollen wir erreichen? (ein Satz)
> 3. Was steht auf dem Spiel? (ein Satz; „unklar“, wenn der Text es nicht sagt)
> 4. Format: klassisches Escape, Auftrags-/Hilfespiel oder widersprüchlich?
> 5. Verstehe ich die Geschichte beim ersten Lesen? Was kommt mir überflüssig, umständlich oder konstruiert vor? (höchstens 4 Stichpunkte; „nichts“ ist erlaubt)
> 6. Urteil: einfach und klar / klar, aber umständlich / unklar.
>
> Ein Einstieg muss weder Zahlen noch Material noch Lösungswege nennen. Beurteile Klarheit und Einfachheit, nicht Vollständigkeit.

## Prüfauftrag b: Mitspieler-Prüfung

Gib dem Prüfer wörtlich diesen Auftrag und dazu die Karte bzw. das Storyboard ohne Lösungen und ohne die eigene Warum-Prüfung (Auszug nach „Prüferauszüge“, Schritt 2). Die Rätselart jedes Rätsels muss angegeben sein. Setze für [Nicht gezeigt] ein, was vorhanden, aber nicht gezeigt ist (etwa „Fehlwege-Tabelle; Abschnitt Hilfen folgt“).

> Du bist ein mitdenkender Spieler bzw. eine erfahrene Lehrkraft und liest den Entwurf eines Mathematik- oder MINT-Escape-Games (Sek I, iPad, Zweierteam). Du kennst die Absichten der Autoren nicht. Vorhanden, aber nicht gezeigt: [Nicht gezeigt]. Melde das nicht als Lücke. Jedes Rätsel ist als Rätsel mit Grund (die Geschichte behauptet, warum wir es lösen müssen; Codes sind ein Fall davon) oder als Rätsel ohne Grund (der Ort stellt das Rätsel) gekennzeichnet. Prüfe jedes Rätsel nach dem Maßstab seiner Art:
> - **Rahmen (immer):** Ist klar, wer wir sind, was wir erreichen wollen und was auf dem Spiel steht? Ist in jedem Raum klar, was hier zu tun ist?
> - **Rätsel mit Grund:** Würde man das in Wirklichkeit ganz anders und einfacher lösen? Kommt man durch, indem man einfach alles tut oder alles meidet (alle Ventile zu, alle Stufen rein, alles mitnehmen)? Was würde ich als Spieler stattdessen tun (warten, anrufen, hingehen, fragen), und zeigt das Spiel, warum das schlechter ist? Woher wissen wir jede Frist, jeden Wert, jede Regel? Würde die Figur diese Eingabe wirklich machen, oder ist es eine verkleidete Schulabfrage?
>   - **Davon Codes:** Ist klar, wer verschlüsselt hat und warum? Ist die Ermittlung nachvollziehbar und fair?
> - **Rätsel ohne Grund:** Wird es mit Gegenständen gelöst, oder ist es ein Eingabeformular? Passt es zum Ort? Ist es mathematisch mehr als eine Rechenübung? Ein Rätsel ohne Grund braucht keine Begründung aus der Welt und wird nicht dafür kritisiert, dass es kein Rätsel mit Grund ist.
> - **Bei allen Arten:**
>   - **Scheinbegründungen:** Gibt das Spiel einen Grund in der Welt vor, der nicht trägt?
>   - **Gekünsteltes:** Gibt es Regeln, Figuren oder Hintergründe, die nur existieren, damit eine Frage beantwortet ist?
>   - **Umgehung:** Kann man durch Probieren oder Durchklicken weiterkommen? Wie viele Versuche bräuchte man mit den Rückmeldungen des Spiels, und wäre das schneller als Nachdenken?
>   - **Überflüssiges:** Gibt es im Spiel eine Information, die ein Rätsel überflüssig macht?
>
> Freigaben, nicht beanstanden:
> - Codes sind erlaubt, wenn ihre Ermittlung plausibel ist.
> - Kommunikation (jemandem etwas melden) kann tragen.
> - Kleine nichtmathematische Handlungen dürfen einfach Spaß machen.
> - Genre-Konventionen brauchen keine Begründung.
> - Beurteile, was dasteht, und erfinde keine Probleme.
>
> Antworte als Tabelle: Nr | Rätsel bzw. Rahmen | Frage oder Befund | Antwort im Entwurf (Stelle oder „keine“) | Gewicht (stört stark / stört etwas / harmlos). Höchstens 15 Zeilen, die wichtigsten zuerst. Danach 2–3 Sätze: Ist das ein überzeugendes Escape Game? Was ist der größte Mangel? Was könnte man weglassen, ohne dass etwas fehlt?

## Prüfauftrag c: Fachprüfung

Gib dem Prüfer wörtlich diesen Auftrag und dazu die Karte bzw. das Storyboard **mit** Lösungen (Team-Entscheidung 20.11.2026; vorher gab es keinen festen Wortlaut, und Punkte gingen verloren):

> Du bist Fachprüfer (Mathematik und, bei MINT-Spielen, Physik, Chemie, Biologie, Informatik) für den Entwurf eines Escape-Games für Zweierteams der Sek I (iPad). Du hast ihn nicht geschrieben. Prüfe streng, aber erfinde keine Probleme. Rechne jede Zahl per Code nach, statt im Kopf.
> 1. **Fachlich richtig:** Stimmt jedes Experiment, jeder Messwert, jeder Fachbegriff, jede Reaktion? Würde es in echt so aussehen?
> 2. **Durchführung wie in echt:** Würde eine Fachkraft es mit diesen Geräten, in dieser Reihenfolge und unter diesen Bedingungen (Druck, Temperatur, Mengen, Abstände) so machen? Ist es sicher? Beispiel für falsch: ein Glimmspan direkt an einer Druckgasflasche (richtig: über den Druckminderer ins Reagenzglas, dann die Probe). Unrealistisches oder Gefährliches meldest du mit dem echten Vorgehen als Vorschlag.
> 3. **Keine Pauschal-Abkürzung:** Kommt man durch, indem man einfach alles tut oder alles meidet (alle Ventile zudrehen, alle Stufen einbauen, alles mitnehmen, alle Anschlüsse stecken)? Dann braucht man das Wissen nicht.
> 4. **Klassenstufe:** Ist jedes Rätsel mit dem Wissen der Zielklasse lösbar, oder braucht es eine Quelle im Spiel, die das fehlende Wissen kurz erklärt?
> 5. **Zahlen per Code:** Stimmt die Lösung, ist sie eindeutig? Rechne naheliegende falsche Strategien durch (Werte verwechseln, Maßstab oder Einheit vergessen, Hin- und Rückweg vergessen, Summe statt Differenz); keine darf zufällig zur Lösung führen, auch nicht in Kombination.
> 6. **Raten gegen Denken:** Wie viele Möglichkeiten gibt es, und verrät die Rückmeldung eine Richtung? Ist blind Raten mindestens doppelt so langsam wie Denken (Richtwerte: ziehen 3 s, tippen 1 s, kurzen Satz lesen 3–5 s)?
> 7. **Physik der Bewegungen:** Verhält sich jedes Ding wie das echte?
> 8. **Farbe und Anzeigen:** Hängt ein Rätsel allein an Farbe? Hat jede Zahl ihre Einheit oder ihr Ganzes, kann ein Kind sie als andere Zahl oder Rechnung lesen?
> 9. **Sicherheit:** Zeigt das Spiel etwas, das Kinder zu Hause gefährlich nachmachen könnten, ohne Warnung?
>
> Antworte als Tabelle: Nr | Stelle | Befund | Vorschlag | Gewicht (stört stark / stört etwas / harmlos). Höchstens 15 Zeilen, die wichtigsten zuerst. Danach 2–3 Sätze: Trägt die Idee fachlich? Was ist das größte fachliche Risiko? Am Ende die Rechnungen kurz (Code und Ergebnis).

## Prüfauftrag d: Hängeprüfung

Gib dem Prüfer wörtlich diesen Auftrag und dazu die Spielkarte bzw. das Storyboard mit Lösungen, ohne eigene Raten-Rechnungen, Warum-Prüfung und Lehrkraft-Notiz (sie wären ein Anker); [Nicht gezeigt] wie bei b. Die Hängeprüfung darf vor den Hilfen laufen; dann fehlt der Abschnitt „Hilfen“ (im Storyboard steht „siehe Abschnitt Hilfen“), und ihre Stellen ohne Hilfe sind die Bedarfsliste für den Skill „escape-game-hilfen“. Nach den Hilfen läuft sie nur, wenn der Skill „escape-game-szenenliste“ sie verlangt (dort Schritt 4). Die Fragen unten sind die Hängefragen auch für die Skills „escape-game-szenenliste“ und „escape-game-vorschauvideo“; sie verweisen hierher.

> Du spielst ein Mathematik- oder MINT-Escape-Game (Sek I, iPad, Zweierteam) gedanklich als schwaches, unaufmerksames Team durch: Ihr lest nur, was groß dasteht, nehmt nichts mit, was nicht offensichtlich gebraucht wird, und probiert die naheliegende falsche Geste. Vorhanden, aber nicht gezeigt: [Nicht gezeigt]. Gehe jeden Schritt vom Einstieg bis zum Finale durch und frage jeweils:
> - Woher wissen wir, dass wir das jetzt tun oder diesen Gegenstand mitnehmen müssen?
> - Was passiert, wenn wir es nicht tun? Merken wir es, und wann?
> - Sieht das Hindernis wirklich unüberwindbar aus, oder würden wir einen einfacheren Weg erwarten? Geht die Lösung physikalisch?
> - Passt die Geste zu dem, was man in Wirklichkeit tun würde?
> - Wissen wir nach einem gelösten Rätsel, wohin als Nächstes?
> - Gibt es im Raum etwas, womit wir das Problem viel einfacher lösen würden?
> - Welche Hilfe gibt der Helfer genau an dieser Stelle? Ist sie festgelegt? Wer oder was gibt sie?
> - Welchen Text bekommt eine KI-Figur genau hier, in welcher Fassung, ab wann (etwa bei einer Stufe mit zwei Trägern oder zwei Fassungen)?
> - Reicht die Frist, wenn wir langsam sind und mehrere Fehler machen?
> - Bringt es uns etwas, die Frist absichtlich schnell zu erreichen?
> - Würden wir hier lieber ausprobieren als nachdenken, und kämen wir damit schneller voran?
> - Woher wissen wir jede Zuordnung, die die Prüfung voraussetzt (etwa Farbe zu Pumpe)?
>
> Antworte als Tabelle: Schritt | Wo wir hängen bleiben | Was das Spiel dann tut (Stelle oder „nichts“) | Gewicht (stört stark / stört etwas / harmlos). Höchstens 12 Zeilen, die wichtigsten zuerst.

Behebe Hänger zuerst durch Reihenfolge und Darstellung (Bedarf vorher zeigen, Hindernis glaubwürdig machen), erst danach durch die Hilfen.

## Warum-Katalog und Freigaben

Diese Prüffragen stammen aus den dokumentierten Einwänden des Auftraggebers:
- **W1** Warum öffnet genau dieses Ergebnis etwas? Ist die Mathematik nur eine Sperre mit Scheinbegründung?
- **W2** Ein späterer Nutzen rechtfertigt die vorgelagerte Rechnung nicht.
- **W3** Passt das Thema nur, oder trägt die Mathematik die Handlung? Diese Frage gilt nur für Rätsel mit Grund.
- **W4** Würde eine kurze Handlungsanweisung genügen, wo eine Figur eine Erklärung verlangt?
- **W5** Fällt das Problem überhaupt auf?
- **W6** Was passiert, wenn ich es ignoriere?
- **W7** Braucht die Plausibilität immer neue Randbedingungen?
- **W8** Ist die Lage in zwei Sätzen klar?
- **W9** Bleibt die Mathematik im Fachrahmen?
- **W10** Ist die Aufgabe mehr als trivial? Krumme Zahlen machen sie nicht gehaltvoller.
- **W11** Lässt sich das Rätsel durch Probieren oder Raten umgehen?
- **W12** Wirkt die Bearbeitung wie ein Schulformular? Das wird getrennt von der Einbettung beurteilt.

Die Freigaben sind gleichrangig. Ohne sie urteilen Kritiker zu streng und verwerfen gute Ideen. In der Pilotrunde lagen Kritiker ohne Freigaben bei vier von sieben Kalibrierfällen richtig, mit Freigaben bei fünf von sieben.
- **F1** Codes sind erlaubt, wenn ihre Ermittlung plausibel eingebettet ist.
- **F2** Glaubwürdige Kommunikation kann tragen.
- **F3** Kleine nichtmathematische Handlungen sind erwünscht.
- **F4** „Teilweise verbunden“ ist eine legitime Stufe.
- **F5** Bewerte, was dasteht.
- **F6** Genre-Konventionen brauchen keine Begründung.
- **F7** Ehrliche Rätsel ohne Grund an Rätselorten sind legitim.
- **F8** Zahlen dürfen erfunden sein. Bei historischen Settings gibt es dazu einen Lehrkraft-Hinweis. Abgeleitete Größen müssen glaubwürdig sein (2c).

## Referenzanker nach Rätselart

**Rätsel mit Grund**
- *Gut:* „Die Kerze in der Bibliothek“ (Pilot). Die Abbrandrate der Speisesaalkerzen wird auf die Tatortkerze übertragen, rückwärts ergibt sich die Anzündzeit und damit der Täter. Verständlich wurde der Einstieg erst ohne Zusatzgeschichte.
- *Gut:* „Gegenzug im Nebel“ (Pilot). Die Draisine wartet auf eingleisiger Strecke an der Ausweiche. Die Alternative „warten und mit dem Zug hochfahren“ wird mit derselben Rechnung widerlegt.
- *Gut:* Pythagoras-Spiel, kürzester Weg über die Insel.
- *Gut:* Darkscars, Passage. Jede abgeladene Truhe hebt das Schiff an, ein Konflikt zwischen Entkommen und Beute.
- *Gut:* Baustelle, Containerwahl. Eine frühere Entscheidung bestimmt den Bedarf, die Oberfläche wirkt aber wie ein Formular.
- *Schwach:* „Die Leitung zum Biwak“. Wer hinkommt, kann die Verletzte holen.
- *Schwach:* „Land unter im Museumskeller“. Die Frist ist unbegründet, die Eingabe eine verkleidete Abfrage.
- *Schwach:* „Letzte Kabine vor dem Gewitter“. Das Ziel ist unklar.

**Davon Codes**
- *Gut, im Ansatz:* Helix-Labor. Messwerte aus verschiedenen Laborräumen ergeben gemeinsam den Code.
- *Verbesserungsbedürftig:* Vulkaninsel, binär notierte IP-Adresse. Das Feedback fragte, warum die IP-Adresse überhaupt und warum in dieser Form.
- *Scheinbegründung:* Atlantis, Druck- und Höhenwerte entsperren einen Computer.
- *Scheinbegründung:* Glacier Express, die Heumenge öffnet einen Werkzeugkasten.

**Rätsel ohne Grund**
- *Gut:* Tempel mit Tontafeln. Heruntergefallene Tafeln werden an die Stelle geschoben, an der Umfang und Fläche zusammenpassen. Man handelt mit Gegenständen, das Rätsel passt zum Ort und ist gehaltvoll.
- *Gut:* Pyramide mit Spiegelstein. Ein Edelstein liegt fest, im Sand ist eine Spur, darüber steht „Spieglein, Spieglein an der Wand, die Symmetrie ist euch doch wohl bekannt“. Der zweite Stein wird spiegelbildlich gelegt, dann öffnet sich die Tür.
- *Akzeptabel, prozedural:* Pythagoras-Spiel, Tier-Rätsel auf falschen Wegen („Beweist eure Würdigkeit“: Brückenlänge, Dreiecksfläche).
- *Teilweise:* Tempel-Zahlenpyramide. Problemhaltig, aber als Freigabebedingung gesetzt.

**Spielstruktur über mehrere Räume**
- Pythagoras-Spiel:
  - Relikte, die unterwegs gesammelt werden, braucht man später im Tempel.
  - Falsche Wege führen zu Rätseln statt in eine Sackgasse.
  - Ein Geist gibt den Code erst nach einer überzeugenden Erklärung heraus.
- Helix-Labor: Informationen aus einem Raum werden in einem anderen gebraucht. Ein globaler Timer schaltet Hilfen frei (in diesen Skills ersetzt durch die Zeitleiter je Rätsel).
- Vulkaninsel:
  - Eine Karte dient der Navigation.
  - Ein Schlüssel und Strom aus einem Raum werden in einem anderen gebraucht.
  - Die Feedbacks verlangen belebte Räume und einen Auftrag in jedem Raum.

## Fachmodul (vorläufig)

Für MINT-Spiele gelten derselbe Ablauf und dieselben Rätselarten. Drei Dinge sind anders:
- **Die Spiele mischen Fächer.** Beispiele sind Seismik, Informatik und Geometrie zusammen oder Chemie, Physik und Bruchrechnung zusammen. Der Fachrahmen wird je Rätsel angegeben. Wie die Fächer zusammenhängen (nebeneinander, ineinander, gemischt), legt Zusatzfrage 1b in Schritt 0 fest; Ideen, Spielkarte und Storyboard halten sich daran.
- **Experimente laufen wie in echt** (Team-Entscheidung 20.11.2026): mit den Geräten, Schritten und Sicherheitsregeln, die Fachleute nutzen, vereinfacht nur in der Bedienung, nie in der Sache (Gas aus der Druckflasche erst über den Druckminderer in ein Reagenzglas, dann die Probe; Chemikalien nicht probieren; Strom nie im Wasser). Was echt gefährlich wäre, zeigt das Spiel als gefährlich, mit der echten Vorsichtsmaßnahme. Ein Experiment-Rätsel braucht außerdem einen Grund, der nicht durch „alles tun“ oder „alles meiden“ entfällt (Spielmechanik, „Keine Pauschal-Abkürzung“).
- **Experimente werden zu Interaktionen,** möglichst als echtes Tun: Stoffe zusammengießen und verrühren, erhitzen, Messgerät anlegen, Ergebnis beobachten (Team-Entscheidung 19.11.2026, klar bevorzugt, kein Zwang). Beispiele sind die Kalkwasserprobe am Hahn, das Photometer oder das Ablesen eines Seismogramms. Die Mechanik muss zeigen, wie das Experiment geht, etwa mit einem Poster oder einem Tagebuch.
- **Fachliche Richtigkeit lässt sich nicht per Code prüfen.** Die Fachprüfung (2c) achtet auf Messwerte, Reaktionen, Darstellungen und Fachbegriffe. Typische Fehler aus Feedbacks sind eine zu große Flamme bei hohem CO₂-Gehalt und eine fachlich falsche DNA-Paarung.

Dieser Abschnitt wird nach einem MINT-Pilotspiel ausgebaut.

## Was die Pilotrunden gezeigt haben

- **Runde 1, lineare Funktionen:** Ein großer Mehragentenprozess mit drei Kritikern lieferte keine bessere, aber gekünsteltere Karte als ein einfacher Durchgang und kostete rund 15-mal so viel. Deshalb werden Rahmen und Plausibilität zuerst geprüft, Robustheit erst nach der Auswahl.
- **Runde 2, zwei Storyboards:** Der Einstieg wurde durch Antworten auf Prüferfragen überladen, und eine naheliegende Alternative fehlte im Spiel. Die Storyboards waren zu lang, um schnell zu entscheiden. Daraus entstanden die Regel „Vereinfachen vor Begründen“, die Frage nach Alternativen und die Kurzfassung.
- **Runde 3, ganze Spiele (Prozentrechnung, 45 min):** Die Prüfer fanden auf jeder Stufe echte Fehler, die Code-Prüfung allein übersah:
  - Ideen: Die richtige Mischung war zugleich die stärkste; Fehlergebnisse waren additiv statt multiplikativ gerechnet.
  - Spielkarten: Ein Anteil je Pumpenbezirk widerlegte die Luft-These nicht; Kraut selbst zu trocknen war unrealistisch.
  - Storyboards: Rückfallebenen erlaubten Umgehung, zeitgesteuerte Hilfen verrieten die Lösung, Zähler und Nenner passten nicht zusammen.

  Daraus entstanden die Prüfung naiver Strategien, die Prüfung der Spielkarte, die Zeitschätzung aus Schritten und der Abschnitt zur Spielmechanik.
- **Vorschauvideo zum Gegentrank:** Erst als jeder Klick im Video gezeigt wurde, fielen Hänger auf, die alle Prüfer übersehen hatten: ein „nebenbei“ mitzunehmender Gegenstand, ein nicht unüberwindbar wirkendes Hindernis, eine unrealistische Geste, ein unklarer letzter Schritt. Daraus entstanden die Hängeprüfung, die Regeln zu Bedarf, Hindernissen und Gesten und der Begleiter. Die erste Hängeprüfung fand danach zwölf weitere Hänger, etwa ein zu knappes Zeitbudget für schwache Teams, einen späten, teuren Folgefehler und einen Kamin neben der kalten Laterne.
- **Raten am Gegentrank:** Zwei Prüfer fanden unabhängig, dass Halbieren mit „zu schwach/zu stark“ schneller war als Rechnen; die Turmzeit schreckte nicht ab. Der Auftraggeber legte fest: Ausprobieren muss zu aufwendig sein, Strafzeiten sind nachrangig, echtes Warten ist verboten. Daraus entstand „Raten gegen Denken“.
- **Cholera in Soho:** Blind gerechnet hielt „Raten gegen Denken“ überall, doch Teil-Rater (leichten Teil denken, Kernidee oder Muster im Material raten) waren schneller, zwei Fehlwege ergaben zusammen die Lösung, und die alte KI-Rückfallebene öffnete das Durchklicken. Prüfer ohne Rückmelderegeln und Hilfen meldeten Scheinlücken; eine Information, die ein Rätsel überflüssig machte, fanden erst Prüfer, die gezielt fragten. Daraus entstanden Teil-Raten, das vierte Mittel, die Prüfung von Fehlweg-Kombinationen, die neue KI-Regel und die Prüferauszüge.
- **Gegentrank nach v0.9:** Mitspieler- und Hängeprüfung fanden unabhängig, was das Prüfskript übersah: Um Mitternacht nannte das Porträt die Mischung, und schnelle, sinnlose Brauversuche brachten ein Team in wenigen Minuten dorthin. Daraus entstanden „Die Folge einer Frist verrät nichts“ und die Rechnung „Zeit verbrennen“. Teil-Raten hielt überall; am Kessel trafen zwei Fehlweg-Kombinationen die Lösung.
- **Sichtung von Pythagoras- und MINT-Spielen:** Gute Spiele mischen Rätsel mit Grund, Codes, Rätsel ohne Grund und nichtmathematische Rätsel über mehrere Räume. Die alten Maßstäbe waren zu streng für Rätsel ohne Grund. Der eigentliche Fehler ist die Scheinbegründung. Daraus entstanden die Rätselarten, die Erzähltiefe und die Spielkarte.
- **Namen der Rätselarten:** Die früheren drei Arten „Handlungsrätsel“ (davor „Weltproblem“), „Ortsrätsel“ und „Codierte Information“ fand der Auftraggeber unverständlich; seit v0.8 gibt es Rätsel mit Grund (Codes als Fall davon) und ohne Grund.

## Offene Lücken

- Ganze Spiele nur zu Prozenten und Anteilen getestet.
- Kein Spieltest mit Schülerinnen und Schülern.
- „Raten gegen Denken“ bei getippten Antworten an KI-Figuren ist nur grob modelliert.
- Die Richtwerte der Zeitschätzung sind geschätzt und noch nicht im Spieltest kalibriert.
- Das Fachmodul für MINT ist vorläufig.
- Die maschinenlesbare Szenenliste entsteht im Skill „escape-game-szenenliste“ und speist den Bau-Skill „escape-game-bau-frei“; zusammen erprobt am Gegentrank (gebaut, vom Team in Runden angespielt), noch ohne Spieltest mit Schülerinnen und Schülern. Der Bau-Skill bekommt Storyboard und Szenenliste; bei Abweichungen gilt das Storyboard.
- Der Nachbau-Modus ist noch an keinem Spiel erprobt; erster Testfall ist Pythagoras, Kapitel 1.
- Ob die Prüfaufträge die Einwände des Auftraggebers zuverlässig vorwegnehmen, ist offen.

Keine dieser Lücken gilt als erledigt.