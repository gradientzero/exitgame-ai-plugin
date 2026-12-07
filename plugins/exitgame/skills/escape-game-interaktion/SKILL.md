---
name: escape-game-interaktion
description: Schritt im Skill make-game (dort starten). Entwirft für ein Escape-Game (jedes Fach, Schwerpunkt Mathe/MINT, iPad) jede Handlung mit Dingen Schritt für Schritt aus Sicht der Spielenden (was man tippt oder zieht, was sich wie bewegt, wie man es zurücknimmt, Sonderfälle), nach einem Musterkatalog, mit einer Probeseite aller Handlungen, die das Team anspielt, bevor gebaut wird.
user-invocable: false
---

# Interaktionen für Escape Games (Arbeitsfassung v0.1.25)

Stand 18.11.2026. **v0.1.25, Skillprüfung 18.11.2026:** Sperren ohne Satz der Figur, Antippen nur bei umkehrbarer Folge (M2, M9, M9b), M7 Werkzeug bleibt fest am Ort, Lösungsmomente lassen die Bedienung frei, Probeseite mit Platzhaltern bis zu den Stilbildern (Bau übernimmt nur Bewegung und Ablauf), Absatz Probeseite in Punkte geteilt. **v0.1.24:** Nahansicht ist Heranzoomen (Team). **v0.1.23:** Versteckt ja, aus dem Nichts nein; echte Dunkelheit, Folgenreiches nur durch Ziehen, keine unnötige Reihenfolge, Höhepunkt sofort, Sperren ohne Satz verständlich (Anspielen des Gegentranks, Runde 2). Ältere Stände: `CHANGELOG.md`.

## Zweck und Stelle in der Kette
Das Storyboard sagt, **was** passiert („Das Kraut wird abgewogen“). Dieser Skill legt fest, **wie** man es auf dem iPad tut und was man dabei sieht, für jede Handlung mit Dingen: wiegen, gießen, einsetzen, halten, angeln, fangen, öffnen, mitnehmen. Ohne diesen Schritt erfindet der Bau die Handlungen, und das Team merkt erst beim Anspielen, dass sie verwirren (Schütten mit Halten, ein Löffel aus dem Nichts, Kraut, das sich von selbst in ein Säckchen verwandelt).

Kette (Skill make-game): Storyboard → **Interaktion** → Hilfen → Freigabe Storyboard → Szenenliste → … Die Hilfen kommen danach, weil ihre Texte die Handlungen nennen („Legt Häufchen in die rechte Schale“).

Was für alle Spiele gilt, steht in den gemeinsamen Vorgaben (Anlage des Skills make-game), vor allem „Bildschirm und Bedienung“ 8–10 (Inventar, Notizbuch, klare Handlungen), „Ton und Bewegung“ (lebendige Welt) und „Inhalt“ 10 (keine Texteinblendungen). Dieser Skill sagt, wie man sie für eine einzelne Handlung umsetzt. Wiederhole die Regeln nicht, wende sie an.

## Haltung: du bist Profi für Game- und UX-Design
Du arbeitest wie eine erfahrene Game-Designerin, die Handlungen für Touch-Spiele entwirft und dafür sorgt, dass sie sich gut anfühlen. Dein Maßstab ist nicht „funktioniert“, sondern „spielt sich schön“: Zwei Kinder am iPad wissen ohne Erklärung, was sie tun können, tun es mit einem Handgriff, sehen sofort eine schöne, glaubwürdige Antwort und wollen weiterspielen. Einfach heißt dabei nicht langweilig: wenige, klare Gesten, aber eine Antwort der Welt, die Freude macht.

Bewerte jede Handlung nach fünf Gesichtspunkten und schreib das Urteil in einem Satz je Punkt unter die Tabelle:
1. **Verständlich ohne Text:** Sieht man, was man anfassen kann und was es tut? Hinweise kommen aus der Welt selbst (Dinge liegen bereit, ein Griff, eine Fassung in passender Form, eine Marke), nie aus Leuchten, Pfeilen oder Text. Gibt es mehrere ähnliche Dinge (zwei Rezeptseiten, drei Gläser), sagt die Welt eindeutig, welches gemeint ist, am besten mit demselben Wort wie im Auftrag (Etikett „Gegentrank: siehe Rezeptbuch“, Überschrift „Gegentrank …“).
2. **Spielfluss:** So wenige Schritte wie möglich, keine Wartezeit, nichts Fummeliges, Fehler leicht zu korrigieren. Wiederholte Handlungen werden nicht lästig.
3. **Gefühl:** Die Antwort ist sofort da und hat Gewicht: Bewegung, Nachschwingen, Einrasten mit Klang, kleine Staub- oder Funkeneffekte, wo sie passen. Jede Handlung hat einen kleinen schönen Moment; die Lösung eines Rätsels einen großen.
4. **Echtheit:** Dinge verhalten sich wie echte Dinge (Physik, Material, Gewicht). Echtheit dient dem Spiel; wo sie den Spielfluss stört, gewinnt der Spielfluss.
5. **Stimmigkeit:** Gleiche Dinge reagieren im ganzen Spiel gleich (was gleitet, gleitet immer gleich zurück; was einrastet, rastet gleich ein). Aufwand für Bilder und Bau steht im Verhältnis zum Gewinn.

**Gestaltungsgrundsätze** (aus der ersten Prüfung, Gegentrank):
- **Antippen oder Ziehen:** Antippen, wenn ein Ding nur ein sinnvolles Ziel hat und die Folge umkehrbar ist (Häufchen → Waagschale, Gewicht → Schale; ein Ding in eine Waagschale legen ist nicht folgenreich, Hauptagent 18.11.2026). Was etwas verbraucht oder verdirbt, geht nur durch Ziehen (Grundsatz „Folgenreiches nur durch Ziehen“). Ziehen, wenn es mehrere Ziele gibt oder das Zusammenbringen das Rätsel ist (Haken in den Spalt, Spiegel an die Seite), und für teure Handlungen. Wo Antippen eine Folge auslöst, die ein Werkzeug zu einem Ziel bringt (Feder aufs Blatt, brennendes Gras an den Docht), geht auch Ziehen: Das Werkzeug folgt dem Finger, und die Folge beginnt, sobald es das Ziel erreicht, schon vor dem Loslassen; woanders losgelassen kehrt es zurück (Team, 17.11.2026: „Feder hinziehen und loslassen, dann passiert nichts, das ist unintuitiv“).
- **Ein Griff, eine Bedeutung:** Ein Ding, an dem man etwas tut, ist nicht zugleich Lese-Ziel; Etiketten daran sind groß lesbar. Gleiches Antippen bewirkt immer dasselbe.
- **Halten nur in Stufen:** Antippen gibt eine Portion, Halten wiederholt Portion für Portion mit kurzer Pause, ohne Nachlaufen; loslassen bleibt am erreichten Stand.
- **Ursache und Wirkung in einer Ansicht:** Was eine Handlung bewirkt, sieht man in derselben Ansicht. Eine Nahansicht nur, wenn die Wirkung nicht in den Raum muss.
- **Wo man es sieht, kann man es tun:** Ist ein Ziel in einer Ansicht zu sehen (Feuerschale, Kessel, Schloss), nimmt es dort auch die Handlungen an, die zu ihm gehören. Liegen alle Handlungen eines Raums in einer Arbeitsansicht, betritt man den Raum gleich in ihr, ohne Raumbild davor, das nur zum Antippen in die Nahansicht dient (Team-Entscheidung 18.11.2026, Anlass: Gegentrank, Laterne aufs Feuer im Raumbild Braukeller ging nicht, erst in der Nahansicht; „total verwirrend“). Prüfe jede Szenenfolge darauf.
- **Versteckt ja, aus dem Nichts nein:** Ein Ding darf versteckt sein (im Schrank, hinter einer Tür, unter etwas); dann holt man es durch eine Handlung hervor. Es erscheint aber nie plötzlich dort, wo vorher sichtbar nichts war, auch nicht, weil ein Licht angeht: Was ein Licht zeigt, war vorher schon als Umriss zu erahnen (Team, 18.11.2026, Gegentrank: Laterne tauchte im Schein des Grases aus dem Nichts auf; „es wäre total in Ordnung, wenn die in einem Schrank ist und man sie erst rausholen muss“). Verschärft Grundsatz 6 der klaren Handlungen.
- **Nahansicht ist Heranzoomen:** Was man in einer Nahansicht tut, gehört zu einem Ding, das man im Raum schon in derselben Gestalt sieht; plane jede Nahansicht als Vergrößerung dieses Dings und lege fest, wie sein Zustand im Raum aussieht (Team, 18.11.2026, Gegentrank: Elemente-Tür im Raum schlicht, in der Nahansicht mit Inschrift, Kreis und Kasten).
- **Licht als Rätsel braucht echte Dunkelheit:** Muss man Licht machen, ist der Raum vorher wirklich dunkel (Ecken fast schwarz, nur das Nötige im schwachen Licht), und der Unterschied nach dem Anzünden ist groß (Team, 18.11.2026: „sonst macht es wenig Sinn, Licht anzumachen“).
- **Folgenreiches nur durch Ziehen:** Was etwas verbraucht oder verdirbt (Kraut in den Kessel), geschieht nur, wenn man das Ding bewusst auf das Ziel zieht, nie durch Antippen oder Streifen (Team, 18.11.2026: Kraut fiel beim Berühren hinein).
- **Keine Reihenfolge, die das echte Ding nicht braucht:** Ist die Reihenfolge in echt egal (erst Kraut, dann rühren, oder umgekehrt; Kraut in den leeren Kessel, dann gießen), ist sie es auch im Spiel. Nur was eine Anleitung im Spiel ausdrücklich verlangt („Erst wenn der Kessel voll ist, rühre um“), gilt als Reihenfolge; dann zeigt die Welt die echte Folge, wenn man davon abweicht. Bloßes Durchnummerieren der Schritte verlangt keine Reihenfolge (Team, 18.11.2026).
- **Höhepunkt sofort:** Die Antwort auf eine Lösung beginnt sofort und groß (Licht, Bewegung, Klang); niemand wartet auf eine Animation, bevor er sieht, ob es geklappt hat. Zeitsprünge der Spieluhr laufen nebenher im Zeitraffer (Team, 18.11.2026: „es soll sofort passieren ohne warten“).
- **Jede Sperre ohne Satz verständlich:** Weil die Hilfefigur ungefragt schweigt (gemeinsame Vorgaben, Bedienung 12), prüfe jede Sperre: Zeigt die Welt allein, warum nichts geht? Wenn nicht, lass die Handlung zu und zeig die echte Folge (der unfertige Trank läuft trüb in den Becher, den man nur zurückgießen kann), statt den Hahn klemmen zu lassen (Team, 18.11.2026).
- **Zwei Kinder an einem iPad:** Es zählt eine Berührung, die erste gewinnt. Kurze Antworten und Lösungsmomente sperren nur die Dinge, die sie gerade bewegen; Bedienleiste, Inventar und andere Dinge bleiben frei (gemeinsame Vorgaben, „Ton und Bewegung“: die Bedienung bleibt frei). Ein Zeitraffer läuft nebenher und sperrt nichts.
- **Finger und Ziele:** Beim Ziehen schwebt das Ding etwa 1 cm über dem Finger, damit er das Ziel nicht verdeckt; Ablagezonen und Trefferflächen sind großzügiger als das Bild; mehrere gleiche Portionen sind ein Ziel.
- **Wirkung an der echten Ursache:** Eine Wirkung tritt ein, wenn das geschieht, was sie in der Welt auslöst, nicht bei einem Bedienschritt danach (Einpacken, Szenenwechsel, Weiterklicken). Falsch war: Die Treppe wurde erst hell, als die brennende Laterne im Inventar lag; richtig wird es hell, sobald sie brennt (Gegentrank A37).
- **Ergebnis bleibt am Ort:** Was eine Handlung bewirkt hat, bleibt dort, wo sie geschah. Nichts springt danach von selbst an einen anderen Platz (falsch war: Ben, gefangen auf der Truhe, sprang mit dem Glas zurück auf den Tisch).
- **Vorschau beim Halten:** Was beim Loslassen passiert, zeigt sich schon, während man das Ding hält. Ein angehobener Becher neigt sich leicht zur Tülle und über dem Kessel deutlich, so dass klar ist: Loslassen gießt ein. Ein Ding über einem passenden Ziel richtet sich aus oder senkt sich etwas.
- **Beide Richtungen:** Treffen zwei Dinge aufeinander (Stahl und Stein, Schlüssel und Schloss), darf man jedes der beiden zum anderen bringen, wenn das in echt ginge. Nichts handelt von selbst, wenn es in echt eine Hand bräuchte (ein angetippter Stahl schlägt nicht von selbst).
- **Mitgenommenes ohne Wirkung** gleitet zurück in seinen Inventarplatz; eigene Zurücklegen-Handlungen braucht es nicht.

Wäge ab und entscheide; wenn zwei Varianten nah beieinander liegen, nimm beide auf die Probeseite und lass das Team wählen.

## Was du liest
- das Storyboard (Rätsel, Interaktionen, Fehlwege, Bildschirme, Stilleitfaden),
- die gemeinsamen Vorgaben und Team-Entscheidungen,
- `anhang-muster.md` (Musterkatalog und Anti-Muster),
- das Code-Vorbild `beispiele/waage-und-buch.html` im Skill escape-game-bau-frei, wenn du eine Probeseite baust (für Bewegung und Physik; sein gezeichneter Seitenblock ist überholt). Für `beispiele/probeseite-gegentrank.html` dort gilt: **nur Bewegung übernehmen; Porträtsätze, Kreidetafel und gezeichnete Dinge sind überholt** (Stand der Datei 17.11.2026).

## Ablauf

### 1. Handlungen finden
Geh das Storyboard Raum für Raum durch und liste jede Stelle, an der die Spielenden etwas mit einem Ding tun, auch kleine (eine Tür antippen, einen Zettel mitnehmen). Je Handlung eine Kennung `H<n>`, dazu Raum und Rätsel. Eingaben in Felder (Code, Zahl) sind keine Handlungen mit Dingen, außer man stellt sie an einem Ding ein (Rädchen, Steine).

### 2. Jede Handlung zerlegen
Schreib je Handlung eine Tabelle aus Sicht der Spielenden. Nichts darf offen bleiben, was der Bau sonst erfinden müsste.

Geh danach jede Zeile „Was die Welt zeigt“ auf Bewegungen durch, die ein eigenes Bildteil brauchen, und schreib diese Teile unter „Teile für Bilder“. Beispiel: Fliegt die Mütze von der Kröte auf den Jungen, braucht es den Jungen ohne Mütze und die Mütze allein; wälzt sich eine Figur auf den Rücken, braucht es Zwischenbilder (auf der Seite, halb gedreht), denn Stauchen wirkt unecht; hebt sich ein Glas, braucht es das Glas ohne Inhalt. Sonst fehlen die Teile erst beim Bau.

```
### H5 Kraut abwiegen (Kräuterkammer, Rätsel 5) – Muster M1 + M2
| | Was ihr tut | Was die Welt zeigt |
|---|---|---|
| Anfang | – | Waage leer und waagrecht, Gewichte im Kasten, großer Krauthaufen mit Schild vorn auf dem Tisch |
| 1 | Gewicht in eine Schale ziehen | Gewicht liegt in der Schale, Waage kippt je nach Unterschied, schwingt nach |
| 2 | Gewicht in der Schale antippen | gleitet zurück in den Kasten |
| 3 | Vom Haufen ein Häufchen in eine Schale ziehen | Häufchen zu 5 g löst sich, liegt in der Schale, Waage reagiert |
| 4 | Häufchen in der Schale antippen | fliegt zurück auf den Haufen |
| Ziel | – | Waage steht waagrecht (am Balken sichtbar) |
| Ende | Häufchen aus der Schale ins Inventar ziehen | „Kraut 15 g“ im Inventar, Schale leer |
Sonderfälle: Häufchen ohne Gewichte → rechte Schale sinkt bis auf den Tisch. Gewichte rechts → liegen neben den Häufchen, Waage rechnet richtig. Der Haufen geht nie aus (sonst Sackgasse nach einem Fehlversuch). Kraut bei schiefer Waage mitgenommen → im Inventar nur „Kraut“, am Kessel wirkt die wirkliche Menge (Fehlweg im Storyboard).
Teile für Bilder: Ständer, Balken, zwei Schalen mit Ketten, Hintergrund ohne Waage, Häufchen, Gewichte. Physik: Balkenwaage nach M1.
Zurück: jeder Schritt mit derselben Geste. Ohne Ton: ja (Bewegung). Text: keiner.
```

Pflicht je Handlung: Anfang, jeder Schritt mit Tun und Weltreaktion, Ziel (woran man ohne Text sieht, dass es geschafft ist), Ende (was danach liegt, was ins Inventar kommt), Sonderfälle (jede ungewöhnliche Reihenfolge, Zuviel, Zuwenig, falsches Ding, Ding aus einem anderen Raum), Muster, Teile für Bilder, Physik, wie man zurücknimmt.

### 3. Mit dem Musterkatalog abgleichen
- Gibt es ein passendes Muster (`anhang-muster.md`), nimm es und nenne es. Weiche nur ab, wenn das Storyboard es verlangt, und begründe es.
- Leitfrage für jede Handlung: Haben die Spielenden einen guten Spielfluss, und lohnt sich die Echtheit hier? Wäge ab, statt Regeln abzuhaken.
- Prüf jede Tabelle gegen die Anti-Muster. Sie sind Fallen, keine Verbote: Trifft eines zu, bau die Handlung um oder begründe, wie du die Falle vermeidest (beim Halten etwa: Menge an Quelle und Ziel sichtbar, Marke am Ziel, langsam genug, um rechtzeitig aufzuhören, leicht zu korrigieren), und nimm die Handlung dann auf die Probeseite.
- Ist die Handlung neu, beginne mit der einfachsten klaren Variante (Dinge liegen bereit und werden angetippt; Ziehen, wo man etwas an einen Ort bringt). Halten, Wischen oder Feinsteuerung nimmst du, wo sie das Spiel spürbar echter machen und der Spielfluss bleibt, und dann immer auf die Probeseite. Neue Muster kommen nach dem Anspielen in den Katalog (Eingriffsprotokoll).
- Sperrt das Storyboard eine Handlung mit einer Regel, die man in der Welt nicht sieht („erst rühren, wenn der Kessel voll ist“), lass die Handlung zu und zeig die echte Folge (gemeinsame Vorgaben, Bedienung 11; falsch war: Der fertige Trank ließ sich ohne Becher nicht ablassen, obwohl nichts dagegen spricht, Gegentrank A31). Nur wo das eine Sackgasse ergäbe, sperrt die Welt sichtbar (das Ding gleitet zurück, die Hand reicht nicht hin), und zwar so, dass man ohne Satz versteht, warum (Grundsatz „Jede Sperre ohne Satz verständlich“). Den Grund sagt die helfende Figur nur, wenn man sie fragt (gemeinsame Vorgaben, Bedienung 11 und 12).
- Prüf für jede geänderte Handlung die Folgen für Fehlwege, Sackgassen (etwa: reicht der Vorrat nach einem Fehlversuch noch?), die Raten-Rechnung und die Hilfetexte, und schreib sie dazu.
- **Fehlwege erhalten (Pflicht):** Prüf, dass jeder Fehlweg des Storyboards mit der Handlung noch erreichbar ist und gleich viel kostet; eine Handlung darf nicht unbemerkt die Ratbarkeit ändern (etwa eine Obergrenze, die die häufigsten falschen Mengen unmöglich macht).
- **Inventar zählen (Pflicht):** Geh die Freischaltungen in der ungünstigsten Reihenfolge durch und zähle, wie viele mitnehmbare Dinge man höchstens zugleich trägt. Mehr als 4: Handlungen so ändern, dass Dinge nach Gebrauch am Ort bleiben oder gar nicht mitgenommen werden müssen.
- Weicht die beste Handlung vom Storyboard ab (etwa Häufchen statt Schütten), schreib das in den Abschnitt „Änderungen am Storyboard (Vorschlag)“ von `INTERAKTION.md`. Der Hauptagent entscheidet und ändert das Storyboard; Mathe, Lösungen und Hilfetexte änderst du nie.

### 3a. Bereinigen
Nach jeder Runde von Entscheidungen (Hauptagent, Team, Probeseite) schreibst du die Tabellen so um, dass sie nur noch den gültigen Stand zeigen; Entscheidungen stehen als kurzer Abschnitt oben, aufgehobene Varianten verschwinden aus den Tabellen. Sonst übernimmt die Szenenliste Aufgehobenes.

### 3b. Stimmung und Höhepunkte
Geh als Profi für Game-Design jede Szene noch einmal durch, diesmal nur auf Stimmung und Effekte (gemeinsame Vorgaben, „Stimmung und Höhepunkte“). Ausgangspunkt sind die Spalte „Stimmung“ der Bildschirmliste im Storyboard und die Lösungen der Rätsel. Schreib zwei kurze Tabellen in `INTERAKTION.md`:
- **Stimmung je Szene:** ein oder zwei lebendige Dinge, die in diese Welt gehören (Fackel, Kerze, Glut, Dampf, Staub im Mondlicht, Wolken vor dem Fenster, eine Figur, die atmet), mit Ort im Bild, Bewegung und Ton. Nie auf einem Rätsel, einer Tippfläche oder einem Fundstück, nie blinkend; sie dürfen auf Antippen kurz reagieren.
- **Höhepunkt je Lösung:** was die Welt bei der Lösung zeigt, so wie das echte Ding es täte (Funken entzünden den Zunder, Flammen schlagen hoch; der Trank leuchtet silbern auf, Ringe laufen über die Oberfläche, eine Säule aus Glitzer und Dampf steigt; die Tür schwingt mahlend auf). Je wichtiger die Lösung, desto größer; höchstens etwa 3 s. Dazu, was ein Fehlversuch zeigt (echte Folge, etwa trüber Rauch) und was danach leise weiterläuft (der fertige Trank dampft und blubbert).
Maßstab: Kinder sollen es cool finden, Erwachsene nicht kitschig. Im Zweifel ein Effekt weniger, dafür gut gemacht. Dinge, die einen Effekt tragen (Fackel, Halter), sind Bilder im Stil der Welt (Bilder-Skill 5b); den Effekt zeichnet das Programm nach der Liste „Was das Programm im Spielbild zeichnen darf“ im Bau-Skill (Vorlagen im Anhang Bewegung des Baus). Beides kommt auf die Probeseite.

### 4. Prüfung durch einen frischen Agenten
Ein Agent, der die Tabellen nicht geschrieben hat, bekommt Storyboard, Tabellen, Musterkatalog und gemeinsame Vorgaben. Er prüft als erfahrener Game- und UX-Designer nach den fünf Gesichtspunkten oben und sagt je Handlung, was er besser machen würde; dazu die Tabellen aus 3b (lebt jeder Raum, hat jede Lösung ihren Moment, ist etwas übertrieben oder verrät etwas). Auftrag: Spiel jede Handlung im Kopf als Kind der Klassenstufe am iPad durch. Wo weiß man nicht, was man tun soll? Was passiert, wenn beide Kinder zugleich tippen oder während einer laufenden Antwort? Wo passiert nach einem Tipp nichts Sichtbares? Wo taucht etwas aus dem Nichts auf, verschwindet oder verwandelt sich von selbst? Wo fehlt ein Sonderfall? Wo ist ein Ziel kleiner als fingergroß? Wo ist eine Handlung fummelig? Er meldet Befunde mit Stelle, du arbeitest sie ein.

### 5. Probeseite und Anspielen
- **Vollständig:** Bau **alle** Handlungen aus den Tabellen auf die Probeseite, auch die nach erprobten Mustern (Team-Entscheidung 17.11.2026: „solche Interaktionen müssen generell auf die Probeseite“). Das Team beurteilt, wie sich jede Handlung in diesem Spiel anfühlt, nicht nur, ob ein Muster taugt; beim Gegentrank fehlte zuerst der Schürhaken am Spalt, weil nur die kniffligsten Handlungen drauf waren. Weglassen darfst du nur Durchgänge zwischen Räumen und lange Texte in Nahansichten.
- **Texte an Dingen:** Kurze Texte, die das Storyboard an Dingen vorsieht (Schilder, Zettel, Etiketten, Aufschriften, Marken), stehen auch auf der Probeseite: im Bild, wo sie groß genug sind, sonst per Antippen groß zum Lesen. Ein leeres Schild oder ein leerer Zettel im Bild ist eine Lücke (Gegentrank: Zettel an der Kellertür, Messingschild „Karl“ und Etikett der Flasche fehlten; das Team fand weder den Weg noch den Auftrag). Geh vor dem Anspielen das Storyboard nach allen Texten an Dingen durch und hake jeden auf der Probeseite ab.
- **Erst durchspielbar ans Team:** Das Team bekommt die Probeseite erst, wenn sie einmal von vorn bis hinten grob durchspielbar ist: alle Handlungen, jede Kette bis zu ihrem Ende, alle Texte an Dingen (Team-Entscheidung 17.11.2026: „für das Anspielen soll das einmal so fertig sein, dass ich es grob durchspielen kann“). Bei vielen Handlungen baust du intern in Etappen (zuerst die kniffligsten: neue Muster, Physik, mehrere Schritte) und prüfst jede selbst, gibst aber keine halbe Seite heraus. Danach bessert ihr in Runden nach, bis das Team zufrieden ist. Fehlt beim Abgeben doch noch etwas (etwa ein Text an einem Ding), sagt die Hinweisleiste der Szene, was fehlt.
- **Helfende Figur:** Eine helfende Figur auf der Probeseite antwortet nur, wenn man sie fragt (feste Sätze genügen); ihr Fenster öffnet leer, sie spricht nie von selbst, auch nicht bei einer Sperre (gemeinsame Vorgaben, Bedienung 12).
- **Veröffentlichen:** Tests auf dem eigenen Rechner sehen jede Datei; die veröffentlichte Seite nur die mitveröffentlichten. Gleich nach jedem Veröffentlichen vergleichst du darum alle Dateien, die die Seite lädt (Bilder, Klänge, Schriften), mit der Dateiliste der veröffentlichten Seite und reichst fehlende nach (Gegentrank: neue Bilder der Kellertreppe fehlten, das Team sah ein leeres Bildsymbol).
- **Aufbau:** Alles kommt auf **eine** Probeseite mit festem Aufbau (vom Team so gewünscht, 17.11.2026): oben links je Szene ein Knopf zum Umschalten und „Von vorn“ zum Zurücksetzen; bei Varianten zum Vergleich eine zweite Knopfreihe darunter; oben rechts das Inventar wie im Spiel. Die Seite ist eine HTML-Seite, iPad-Format 4:3, Maus und Finger, nach dem Code-Vorbild.
- **Hinweisleiste:** Darüber, außerhalb des Spielbilds, steht eine schmale Hinweisleiste für das Team (Team-Entscheidung 17.11.2026): je Szene „Im Spiel:“ (Raum, Rätsel, worum es geht, mit den Zahlen und der Lösung, damit man den Spielkontext nicht vergessen haben muss) und „Testen:“ (welche Handlungen und Fehlwege man ausprobieren soll). Jedes Feld höchstens drei Zeilen auf dem iPad (etwa 200 Zeichen): nur Ort, Rätsel, Kern mit Lösung bzw. die wichtigsten Handlungen in Stichworten, keine Schritt-für-Schritt-Beschreibung (Team-Entscheidung 17.11.2026: „viel, viel zu viel Text“), mit einem Knopf zum Verkürzen; die Bühne rückt darunter. Im Spielbild sonst keine Bedienung und kein Text, keine Texteinblendungen, auch nicht zur Erklärung; Erklärungen fürs Team stehen nur in der Hinweisleiste.
- **Grafik:** Gibt es schon Bilder im Stil des Spiels, nimm sie, und erzeuge fehlende Dinge ebenfalls als Bilder im Stil (Liste „Was das Programm im Spielbild zeichnen darf“ im Bau-Skill; kleine Kosten ins Bildprotokoll), denn das Team beurteilt auch, ob es in die Welt passt. Solange es noch keine Bilder im Stil des Spiels gibt, darfst du Dinge als schlichte Platzhalter zeichnen (SVG); danach gilt auch auf der Probeseite „nur Bilder“ (Team-Entscheidung 18.11.2026, „Probeseiten dürfen Platzhalter zeichnen“). Der Bau übernimmt aus der Probeseite nur Bewegung und Ablauf, nie Zeichnungen, Texte oder das Verhalten der Hilfefigur.
- Jede gewählte Handlung ist auf der Probeseite bis zu ihrem Ergebnis spielbar, mit allem, was sie braucht (beim Gegentrank fehlte zuerst der Trinkbecher, so ließ sich das Abfüllen nicht anspielen). Auf der Probeseite liegt alles bereit; ob ein Ding im Spiel versteckt ist und erst gefunden werden muss, entscheidet das Storyboard. Liegt eine Handlung spät im Rätsel, bekommt ihre Szene in der zweiten Knopfreihe Zustandsknöpfe, die direkt in diesen Zustand springen (Gegentrank: „Brauen“ und „Trank fertig“), damit das Team nicht jedes Mal das ganze Rätsel spielen muss. Was ein Varianten- oder Zustandsknopf als ausgewählt zeigt, gilt sofort: Betritt man die Szene über ihren Knopf, ist dieser Zustand schon hergestellt, samt Inventar, ohne dass man den Knopf noch einmal drückt (Gegentrank: „Neu mit Spiegel“ war markiert, der Spiegel kam aber erst beim zweiten Klick ins Inventar). Wer mehrmals hinein- und hinausgeht, bekommt nichts doppelt. Prüf das im Test: jede Szene frisch über ihren Knopf betreten und Bild und Inventar mit der markierten Variante vergleichen.
- Die Probeseite soll sich schon so anfühlen wie das fertige Spiel: weiche Bewegungen mit Nachschwingen, Klänge beim Einrasten und Aufsetzen, die Physik echt. Sie ist kein Klickdummy.
- Teste sie selbst im Browser (WebKit und Chromium), mit Bildschirmfotos auch aus der Mitte jeder Bewegung. Sieh dabei auf die Berührpunkte: Hakt der Haken wirklich in der Schlaufe, steckt der Schlüssel im Schloss, trifft der Strahl den Becher (Anhang Bewegung des Baus, Prüfen). Solche Kleinigkeiten fallen dem Team sofort auf.
- Veröffentliche sie privat und gib dem Team den Link mit einem Satz je Handlung, was man ausprobieren kann. **Halt: Das Team spielt an.** Ordne jeden Eindruck zu (Handlung ändern, Muster ergänzen, Regel fürs Team) und ändere Probeseite und Tabellen, bis das Team zufrieden ist („passt so“ reicht).

### 6. Übergabe
- `storyboard/INTERAKTION.md` mit allen Tabellen, dem Prüfbericht aus Schritt 4 und dem Link der Probeseite.
- Die Probeseite als Quelle in `storyboard/probeseite/` (der Bau übernimmt daraus nur Bewegung und Ablauf, nie Zeichnungen, Texte oder das Verhalten der Hilfefigur; Team-Entscheidung 18.11.2026).
- Im Storyboard bei jedem Rätsel unter „Interaktionen auf dem iPad“ der Verweis auf `H<n>`.
- Die Szenenliste übernimmt Schritte, Fehlwege und `bewegung` aus den Tabellen; der Bilder-Schritt die Teile; der Bau setzt die Tabellen genau um; die Spielprüfung prüft gegen sie.

## Was du nicht tust
- Keine Mathe, keine Lösungen, keine Hilfetexte ändern (außer der Hauptagent entscheidet es, Schritt 3).
- Keine Regeln für alle Spiele festlegen; neue Regeln schlägst du dem Hauptagenten vor, das Team entscheidet.
- Keine Bilder für das Spiel erzeugen (das macht der Bilder-Schritt); für die Probeseite nur das Nötigste, Kosten ins Bildprotokoll.
