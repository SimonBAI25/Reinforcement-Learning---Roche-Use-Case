# Präsentation zum Weiterklicken

**[Praesentation.html herunterladen](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.9.0/vortrag/Praesentation.html)** · [Sprechskript](Sprechskript.md) · [Projektübersicht](../README.md)

Die einzelne HTML-Datei läuft offline in Edge, Chrome oder Firefox. Nach dem Öffnen auf die Titelfolie klicken. Die Lagerfahrt beginnt. Nach jedem Schritt bleibt die Folie stehen. Du bestimmst, wann der nächste Teil erscheint.

| Eingabe | Wirkung |
|---|---|
| Klick oder Tippen auf die Folie, Leertaste, Pfeil rechts, Bild ab | Nächste Animation oder nächste Folie |
| Pfeil links, Bild auf oder Rechtsklick auf die Folie | Einen Schritt zurück |
| Z | Serviceziel und Jahresvergleich auf Folie 13b |
| L | Zwei Lager vor dem Druckwechsel auf Folie 12 vergleichen |
| T | Trainingsdemo auf Folie 6b von vorne starten |
| R | Aktuelle Animation wiederholen |
| F | Vollbild ein- oder ausschalten |
| H | Bedienelemente aus- oder einblenden |
| Umschalt + Pfeil rechts oder links | Direkt zum Anfang der nächsten oder vorherigen Folie |
| Pos1 oder Ende | Zum Titel oder zum Fazit springen |
| A | Methodenanhang öffnen und zur gleichen Stelle im Vortrag zurückkehren |

Die 14 Hauptfolien und die beiden Einschübe 6b und 13b enthalten zusammen 55 Schritte. Auf der Schlussfolie endet der Vortrag. Die neun Anhangsfolien sind nur über **A** oder die Schaltfläche **Anhang** erreichbar. Im Vollbild erscheint die Steuerung auch dann, wenn der Mauszeiger ganz an den unteren Bildschirmrand fährt.

Für eine Teams-Aufnahme das Browserfenster teilen und die Folien selbst weiterklicken. Die Zeitmarken im Skript sind Richtwerte für acht Minuten.

## Was ich gemacht und gelernt habe

| Beginn | Folien | Leitfrage |
|---|---|---|
| 00:00 | 1–4 | Wie wird eine Bestellung zu einer Lernaufgabe in Gymnasium? |
| 01:49 | 5–6b | Wie lernt die Policy, wenn die Lieferung erst vier Wochen später eintrifft? |
| 03:30 | 7–8 | Welcher Modellstand war der beste und wie prüfe ich das Training? |
| 04:23 | 9–10 | Was ändert sich, wenn die Vergleichsregel stärker oder der Forecast schlechter wird? |
| 05:19 | 11–13 | Welche Folgen hat eine höhere Strafe für Ausschuss? |
| 06:40 | 13b | Hilft PPO, wenn es nur die Bestellgrenze anpasst? |
| 07:20 | 14 | Welche drei Erkenntnisse nehme ich in einen Praxistest mit? |

Die [PDF-Folien](Folien.pdf) zeigen den letzten Schritt jeder Folie. Im Anhang erklären A1 bis A6 die Methoden. A7 bis A9 enthalten die Prognosefehler, die Unsicherheit des Kostenvergleichs und die Reserve. Das ZIP enthält zusätzlich das Sprechskript, den Studienbericht und das Management Summary.

## Trainingsdemo in 30 Sekunden

[ZIP mit HTML, Skript und Dokumentation](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.9.0/vortrag/Klickpraesentation.zip) · [PDF](Sprechskript.pdf) · [Word-Datei](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.9.0/vortrag/Sprechskript.docx)

| Zeitpunkt | Eingabe | Worauf das Publikum achten soll |
|---|---|---|
| 03:00 | Nach Folie 6 weiterklicken oder T drücken | Alle Mengen sind fast gleich wahrscheinlich. Das untrainierte Netz wählt 40’000 Stück. |
| 03:09 | Weiter | Nach 52’000 Schritten wählt das Netz 60’000 Stück. Der Bestand ändert sich erst beim Wareneingang in Woche 5. |
| 03:17 | Weiter | Nach 468’000 Schritten entfallen 98.42 % auf diese Menge. Das Modell hat die niedrigsten mittleren Validierungskosten. |
| 03:30 | Weiter zu Folie 7 | Training, Validierung und Test unterscheiden. |

Die rechte Grafik zeigt die ersten fünf Messwochen. Orange markiert den Rückstand in Woche 4. Die linke Kurve zeigt die Wahrscheinlichkeit **einer Aktion in einer festen Situation**. Für den Vergleich der Verfahren zählen die Jahresergebnisse. [Daten und Prüfablauf](../projekt/README.md#trainingsdemo-auf-folie-6b)

## Lagervergleich ab 05:44

Mit **L** zu Folie 12 springen. Zuerst den Bestand vergleichen. Dann mit dem ersten Klick die Lieferung an die Produktion und mit dem zweiten den Ausschuss zeigen. Die nächste Folie stellt das Beispiel dem Mittel von 1’000 Jahren gegenüber. Mehr Fälle gibt es im [frei steuerbaren Lager](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.9.0/projekt/Lager.html).

Folie 9 zeigt die ursprünglichen 500 Testjahre. Folie 10 prüft einen systematisch zu tiefen Forecast in einem separaten Test. Die Folien 11 bis 13 zeigen den [Nachtest](../dokumentation/Weitertraining.md). Die Lageranimation illustriert gespeicherte Bestellentscheidungen. Zum tatsächlichen Trainieren eignet sich das [Prüfpaket](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.9.0/dokumentation/Trainingspaket.zip).

## Serviceziel ab 06:40

**Z** zeigt zuerst die bisherige Reserve auf Folie 13b. Beim ersten Klick erscheint PPO. Der Ausschuss sinkt um 7.0 %, die Lagerkosten um 6.6 %. Beim zweiten Klick erscheint Regel 95. Sie spart gegenüber PPO jährlich CHF 709 und 3’414 Schachteln. Beim dritten Klick den Unterschied zwischen Mittelwert und einzelnen Jahren erklären. Der Schieberegler «Bestellkosten prüfen» in der Demo ist für Rückfragen nach dem Vortrag gedacht. Bei 07:20 beginnt das Fazit. [Test und Daten](../dokumentation/Serviceziel.md) · [Vorschläge für die Disposition](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.9.0/projekt/Bestellvorschlag.html)

## Frühere Fassung mit Zeitsteuerung


**[Teams-Paket mit Film und Dokumenten](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/vortrag/Teams-Paket.zip)** · [Alle Projektdateien](../DOWNLOADS.md)

[![Ausschnitte aus der Präsentation](Vorschau.webp)](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/vortrag/Vorschau.mp4)

[24 Sekunden als MP4](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/vortrag/Vorschau.mp4) zeigen eine Auswahl der Lagerszenen und Animationen. Die Kurzvorschau gehört nicht zur Vortragszeit.

Das frühere Teams-Paket enthält das zum Film passende Skript der Version 4.2. Die beiden Projektziele und die Trainingsdemo 6b sind in der aktuellen Klickpräsentation und der zugehörigen PDF-Fassung enthalten.

- [Bestellen im Blindflug?](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/vortrag/Vortrag_8min.mp4) ist die vollständige stumme Bildspur zur eigenen Moderation in Teams. Sie dauert genau acht Minuten, in Full HD mit 24 Bildern pro Sekunde.
- [Bestellprozess](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/vortrag/Bestellprozess.mp4) erklärt den Ist-Prozess in 44 Sekunden und zeigt den möglichen Beitrag von RL. Der Film kann separat abgespielt werden. Seine Laufzeit kommt nicht zu den acht Minuten hinzu.
- [Vortrag.html](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/vortrag/Vortrag.html) enthält beide 3D-Lagerfilme, neun KI-generierte Bildmotive und animierte Diagramme zu Prognosefehlern, Bestellmengen und Testergebnissen. Herunterladen und in einem aktuellen Browser mit H.264-Unterstützung öffnen.

## Szenen im Vortrag

| Filmzeit | Bild und Inhalt |
|---|---|
| 00:00 | Die Lagerfahrt zeigt den Weg einer Palette. Der Besteller prüft den Plan aus OMP. |
| 00:57 | Die Differenz zwischen Plan und Bedarf erscheint zuerst. Danach zeigt die Kurve den Prognosefehler für fünf Vorlaufzeiten. |
| 02:41 | Die sieben Säulen zeigen die vom Actor berechneten Wahrscheinlichkeiten. Der Critic bewertet dieselbe Woche. |
| 04:27 | Der Wechsel vom Druckbogen zum Ausschuss zeigt, was mit dem alten Aufdruck geschieht. |
| 05:02 | Die Kosten und die Ausschussmengen der fünf Verfahren erscheinen nacheinander. |
| 06:21 | Jedes der 500 Felder steht für ein Testjahr. Blau markiert die 384 Jahre, in denen die Variante mit Reserve das Serviceziel erreicht. |
| 07:19 | Der Besteller prüft den Vorschlag und behält die Freigabe. |

### Tasten der zeitgesteuerten Fassung

| Taste | Funktion |
|---|---|
| F | Vollbild |
| T oder Leertaste | Vortrag starten, pausieren oder fortsetzen |
| Pfeile links und rechts | Manuell zwischen Folien wechseln |
| Pos1 | Zurück zum Anfang |
| A | Methodischen Anhang öffnen |
| H | Steuerung einblenden |

## Wo die Theorie sichtbar wird

Auf den Folien 3 und 4 wird die Lagerentscheidung als Markov-Entscheidungsprozess modelliert. Die Folien 5 bis 6b verwenden die [erste Messwoche](../projekt/vergleich/lernbeispiel.csv) und [drei gespeicherte Zustände des Modells](../projekt/vergleich/trainingsdemo.json). Die 98.42 % sind die Wahrscheinlichkeit einer Aktion bei einer bestimmten Beobachtung.

Folie 7 trennt Training, Validierung und Test. Auf Folie 8 zeigt die Farbskala die Differenz der Gewichte in der ersten Actor-Schicht zwischen [Initialisierung](../projekt/trainingsstaende/stand_000000.zip) und [468’000 Schritten](../projekt/trainingsstaende/stand_468000.zip). Jede Spalte entspricht einem Neuron und jede Zeile einem Eingabemerkmal. Die Zahl der veränderten Parameter bezieht sich auf das gesamte Netz. Das [Prüfprotokoll](../projekt/fortsetzung/nachweis.txt) dokumentiert die Wiederholung mit identischen Zufallszahlen.

Auf den Folien 11 bis 13 wird die Belohnung variiert. Folie 13b ändert den Aktionsraum und die Zielsetzung. Die frühere Fassung mit Zeitsteuerung behält ihre ursprünglichen Foliennummern.

[Vorlesungsbezug mit PDF-Seiten und Code](../dokumentation/Vorlesungsbezug.md) · [Studienbericht](../dokumentation/Studienbericht.pdf) · [3D-Szenen](../medien/)

Die eingebettete Schrift DM Sans stammt aus Fontsource. Die Lizenz steht in der HTML-Datei sowie im Ordner `schriften`.
