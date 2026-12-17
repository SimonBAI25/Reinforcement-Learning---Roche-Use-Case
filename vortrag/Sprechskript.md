# Sprechskript für die Teams-Aufnahme

[Präsentation laden](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.9.0/vortrag/Praesentation.html) · [PDF mit Zeitmarken](Sprechskript.pdf) · [Word-Datei](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.9.0/vortrag/Sprechskript.docx) · [Alle Downloads](../DOWNLOADS.md)

Acht Minuten mit 14 Hauptfolien und den Einschüben 6b und 13b. Der Vortrag führt vom simulierten Lager über das Training zur Entscheidung für einen Praxistest.

### Präsentation vorbereiten

Öffne Praesentation.html in Edge, Chrome oder Firefox. Die heruntergeladene Datei funktioniert offline. Lege die Seiten 2 bis 5 dieses Skripts auf einen zweiten Bildschirm oder drucke sie aus. Die kursiven Regiehinweise liest du nicht vor.

Mit F schaltest du ins Vollbild. Ein Klick auf die Folie, die Leertaste oder der rechte Pfeil löst den nächsten Schritt aus. Mit dem linken Pfeil gehst du zurück. R wiederholt die Animation. Mit A wechselst du zum Anhang und wieder zurück.

### Die drei Versuche proben

T startet die Trainingsdemo. Mit L springst du zum Lager. Klicke jeweils zweimal weiter. Z zeigt auf Folie 13b die bisherige Reserve. Drei Klicks ergänzen PPO, Regel 95 und das Fazit. Mit Pos1 kehrst du zum Beginn zurück.

Zeitkontrolle für die Probe. Um 03:00 beginnt die Trainingsdemo, um 04:23 der Kostenvergleich und um 05:44 die Lagerszene. Das Serviceziel folgt bei 06:40, das Fazit bei 07:20.

### Aufnahme in Microsoft Teams

1. Starte über den Teams-Kalender eine eigene Besprechung. Prüfe Mikrofon und Kamera. Teile über «Freigeben» nur das Browserfenster mit der Präsentation. Computerton ist nicht nötig.

2. Wähle «Weitere Aktionen», «Aufzeichnen und transkribieren» und «Aufzeichnung starten». Die Bezeichnungen und Aufnahmerechte hängen von der Teams-Version und deiner Organisation ab.

3. Warte auf den Aufnahmehinweis. Starte deine Stoppuhr, beginne zu sprechen und klicke einmal auf den Titel. Pro Folie zählen die Hinweise nur die Klicks innerhalb der Folie. Ein weiterer Klick bringt dich zur nächsten Folie.

4. Beende zuerst die Aufzeichnung und dann die Besprechung. Prüfe im Besprechungschat oder in OneDrive die Lautstärke, die Lesbarkeit der Diagramme und die Dauer. Kürze bei Bedarf den Vor- und Nachlauf.

Plane für die Animationen kurze Pausen ein. Die 8 Minuten sind ein Richtwert. Falls du bei 06:40 im Rückstand bist, nenne auf Folie 13b nur das Ziel und den Vergleich mit Regel 95.

## Was ich gebaut und ausprobiert habe

### 00:00–00:23 · 01 · Bestellen im Blindflug?

*Ein Klick startet die Lagerfahrt. Nach dem ersten Satz kurz innehalten.*

Wer Verpackungen bestellt, muss sich heute festlegen, obwohl der genaue Bedarf erst Wochen später feststeht. Ich wollte Reinforcement Learning verstehen und herausfinden, ob ein lernender Agent den Einkauf dabei unterstützen kann. Dazu habe ich ein Lager simuliert.

### 00:23–00:50 · 02 · Wie viel soll ich heute bestellen?

*Zweimal klicken. Bei «später» den Verbrauch zeigen, beim neuen Aufdruck die Rollenbahn.*

Stellen wir uns vor, wir brauchen bedruckte Schachteln. Die Lieferung dauert drei bis fünf Wochen. Im Beispiel meldet das Planungssystem OMP rund zwanzigtausend Stück für Woche fünf. Später brauchen wir nur knapp dreizehntausend. Wechselt der Aufdruck, werden die übrigen alten Schachteln unbrauchbar. Das ist Ausschuss. Wie bestellen wir trotz dieser Unsicherheit?

### 00:50–01:20 · 03 · Ein digitales Lager zum Üben

*Den Pfeilen folgen. Bei «Agent», «bestellt» und «Kosten» je einmal klicken.*

In Python habe ich mit Gymnasium ein Lager nachgebaut. Die Daten sind künstlich. Der Agent ist der digitale Besteller. Er sieht den Plan und bestellt eine Menge. Das Lager berechnet die Kosten und zeigt ihm die nächste Woche. So habe ich in zwanzig Lagern parallel zwei Verfahren aus der Vorlesung trainiert, A2C und PPO.

### 01:20–01:49 · 04 · Was muss der Agent wissen?

*Drei Klicks für Prognose, Bestellmengen und Rückmeldung.*

Zwei Lager können gleich voll sein. Beim einen steht morgen ein Lastwagen vor der Tür, beim anderen kommt wochenlang nichts. Deshalb braucht der Agent auch Liefertermine und Prognosen. Jede Woche wählt er eine von sieben Mengen, auch null. So wird aus dem Markov-Entscheidungsprozess der Vorlesung eine konkrete Bestellaufgabe.

## Wie der Agent aus Erfahrung lernt

### 01:49–02:18 · 05 · Warum eine Woche zu kurz ist

*Kurz fragen und warten. Dann Kosten, Bestand und den Unterschied einblenden.*

Was würden Sie bestellen, vierzigtausend oder sechzigtausend? In der ersten Woche kosten beide Varianten genau gleich viel. Wir zahlen für die Bestellung und für das, was schon im Lager liegt. Erst vier Wochen später liegen rechts zwanzigtausend Schachteln mehr. Der Agent muss also auch die späteren Folgen seiner Entscheidung berücksichtigen.

### 02:18–03:00 · 06 · Wie Actor und Critic zusammenarbeiten

*Erst den Actor zeigen. Mit drei Klicks Critic, TD-Fehler und PPO ergänzen.*

Wie lernt der Agent ohne Musterlösung? Seine Strategie heisst Policy. Der Actor gibt jeder Menge eine Wahrscheinlichkeit. So probiert er im Training auch weniger naheliegende Mengen aus. Der Critic schätzt, wie gut die Lage langfristig ist. Nach einer Woche fällt die Bilanz samt Ausblick etwas besser aus als erwartet. Diese Abweichung heisst TD-Fehler. Mengen, die wiederholt besser abschneiden als erwartet, werden tendenziell wahrscheinlicher. PPO dämpft mit Clipping den Anreiz für sehr grosse Änderungen.

### 03:00–03:30 · 06b · Was PPO gelernt hat

*03:00 Start. 03:09 erster Klick. 03:17 zweiter Klick. Bei 03:30 weiter.*

Hier sehen Sie drei gespeicherte Modellstände in genau derselben Situation. Anfangs sind alle Mengen fast gleich wahrscheinlich. Nach dem ersten Trainingsabschnitt liegt die grosse Bestellung vorne. Später entfallen über achtundneunzig Prozent auf sechzigtausend Stück. Diese Zahl sagt, wie stark der Agent die Menge bevorzugt. Wie genau der Forecast ist, bleibt eine eigene Frage.

### 03:30–03:57 · 07 · Warum ich einen Zwischenstand wählte

*Zwei Klicks. Auf die markierten Punkte und dann auf die 500 Testjahre zeigen.*

Pro Verfahren gab es drei Starts mit je zehntausend simulierten Jahren. Auf vierzig separaten Jahren habe ich die Zwischenstände verglichen. Hier war PPO schon vor Trainingsende am günstigsten. Länger üben hilft also nicht immer. Erst danach kamen fünfhundert neue Jahre für den fairen Vergleich.

## Wie ich das Training geprüft habe

### 03:57–04:23 · 08 · Wie ich das Training nachweise

*Ein Feld steht für ein Gewicht. Parameterzahl, Wiederholung und Kostenfrage einblenden.*

Jedes farbige Feld zeigt, wie sich eine Verbindung im Netz verändert hat. Insgesamt haben sich fast alle Parameter verändert. Beim erneuten Training mit denselben Zufallszahlen stimmten die Gewichte an allen vierzehn Prüfpunkten überein. Damit ist das Training nachvollziehbar. Aber spart die Strategie auch Geld?

### 04:23–04:56 · 09 · Welche Regel muss der Agent schlagen?

*Zuerst die feste Regel. Dann die beiden Agenten und zuletzt die Prognoseregel zeigen.*

Hätte ich nur die feste Bestellregel getestet, wäre mein Urteil schnell gefallen. PPO spart im Vergleich fast sechzehntausend Franken pro Jahr. Doch eine einfache Regel kann ebenfalls die Prognose und die Lieferzeit nutzen. Gegen diese Regel kostet PPO im Mittel knapp fünfhundert Franken mehr. Die Differenz ist statistisch unsicher. Mein Fazit hängt also entscheidend davon ab, womit ich den Agenten vergleiche.

### 04:56–05:19 · 10 · Was ein verzerrter Plan verändert

*Beim Wort «senke» klicken. Danach die feste Regel hervorheben.*

In einem separaten Test senke ich alle Prognosen um zwanzig Prozent. Der Bedarf bleibt gleich. Jetzt gewinnt die feste Regel, weil sie keine Prognose braucht. Meine Lehre daraus ist, alte Planstände mit dem tatsächlichen Verbrauch zu vergleichen.

## Was ich aus zwei weiteren Versuchen lerne

### 05:19–05:44 · 11 · Was passiert, wenn Ausschuss stärker zählt?

*Erst die Zusatzstrafe zeigen, dann die beiden gleichen Preise im Test.*

Für den zweiten Versuch habe ich dasselbe PPO-Modell mit verschiedenen Belohnungen weitertrainiert. Grundsätzlich gibt es für Kosten Minuspunkte. In der Materialvariante habe ich für weggeworfene Schachteln zusätzliche Punkte abgezogen. Im Test rechne ich wieder für alle mit denselben Preisen. Was ändert sich im Lager?

### 05:44–06:08 · 12 · Zwei Lager vor dem Druckwechsel

*05:44 Lager. Bei «Produktion» klicken. Beim Wechsel erneut klicken und die Szene auslaufen lassen.*

Links sehen wir den bisherigen Agenten. Rechts hat das Materialmodell weniger Vorrat aufgebaut. Beide beliefern die Produktion in dieser Woche vollständig. Jetzt wechselt der Aufdruck. Rechts landen zwanzigtausend Schachteln weniger im Ausschuss. Das ist eine einzelne Woche. Hält der Vorteil über viele Jahre?

### 06:08–06:40 · 13 · Was weniger Ausschuss kostet

*PPO Kosten und PPO Material ergänzen. Beim dritten Klick auf die drei Unterschiede zeigen.*

Dafür habe ich tausend neue Jahre ausgewertet. Schon das Weitertraining mit den üblichen Kosten reduziert den Ausschuss. Mit der Zusatzstrafe sinkt er gegenüber dem ursprünglichen Modell um dreizehn Prozent. Allerdings steigen die Kosten und die Lieferfähigkeit sinkt um gut zwei Prozentpunkte. Heute würde ich schon vor dem Training festlegen, wie zuverlässig wir liefern müssen.

### 06:40–07:20 · 13b · Hilft PPO bei einem festen Serviceziel?

*06:40 Reserve. Bei «PPO» klicken, danach Regel 95 zeigen. Zuletzt die Jahreszahlen einblenden.*

Mein dritter Versuch hatte deshalb ein klares Ziel. In mindestens fünfundneunzig Prozent der Bedarfswochen soll alles sofort verfügbar sein. Jetzt darf PPO nur die Bestellgrenze einer bestehenden Regel verschieben. Als Vergleich habe ich eine einfache Regel auf dasselbe Ziel abgestimmt. Beide schaffen es im Mittel über tausend weitere Jahre. Regel 95 kostet jährlich rund siebenhundert Franken weniger und spart gut dreitausend Schachteln. In einzelnen Jahren verfehlen beide das Ziel.

### 07:20–08:00 · 14 · Was ich aus den Versuchen mitnehme

*Drei Klicks. Bei «Zweitens», «Drittens» und «Praxistest» weiterklicken. Den Schlusssatz in die Kamera sprechen.*

Was nehme ich aus dem Projekt mit? Erstens muss ich dem Agenten Zeit geben, die Folgen einer Bestellung zu erleben. Zweitens beeinflusse ich mit der Belohnung, welche Kompromisse er eingeht. Drittens braucht jedes lernende System eine gute Vergleichsregel. Für einen Praxistest würde ich deshalb mit Regel 95 beginnen. PPO würde parallel Bestellvorschläge machen. Mit echten Daten könnten wir dann prüfen, wo PPO hilft. Die Entscheidung bleibt beim Besteller.

## Fragen nach dem Vortrag

Zusatzmaterial für Fragen. A1 bis A6 erklären die Theorie. A7 bis A9 zeigen Prognosefehler, statistische Unsicherheit und die Kosten der Reserve.

### Warum überhaupt Reinforcement Learning?

Eine Bestellung verändert den späteren Lagerbestand. Der Agent lernt, die Summe heutiger und abgezinster künftiger Belohnungen zu erhöhen. Bei uns sind das negative Kosten. Der Vergleich mit einer guten Regel zeigt, ob der Aufwand sinnvoll ist.

### Lernt das System einen besseren Forecast?

Der Plan ist eine Eingabe. Die Policy ordnet einer Lagersituation Wahrscheinlichkeiten für die Bestellmengen zu. Für den Test wählt der Agent die wahrscheinlichste Menge. Die Prognosegüte messe ich separat mit früheren Planständen und dem späteren Bedarf.

### Was ist der Unterschied zwischen PPO und A2C?

A2C steht für Advantage Actor-Critic. Es nutzt synchron gesammelte Erfahrungen. PPO heisst Proximal Policy Optimization. Es nutzt dieselben neuen Erfahrungen für mehrere Updates. Clipping dämpft den Anreiz für sehr grosse Änderungen. Es garantiert keine feste Grenze.

### Warum gibt es im Bericht mehrere Kostenniveaus?

Folie 9 zeigt den ersten Test mit 500 Jahren. Folie 10 ist ein separater Stresstest. Für Folie 13 und 13b gab es je 1’000 neue Jahre mit anderen Zielsetzungen. Kosten und Material nur innerhalb desselben Versuchs vergleichen.

### Sind das echte Roche-Daten?

Nein. Die Zahlen sind synthetisch. Die statische Regel ist eine vereinfachte Referenz. Der Pilot braucht reale Planstände, fällige Bedarfe, Wareneingänge, Druckfreigaben und Kosten in einer dafür freigegebenen Umgebung.

### Warum reicht ein Mittelwert von 95 Prozent nicht aus?

Die Lieferfähigkeit ist der Anteil der Bedarfswochen, in denen sofort die gesamte Menge verfügbar war. Regel 95 erreicht die Zielquote in 611 von 1’000 Jahren. Wer jedes Jahr absichern will, muss das ausdrücklich als Ziel formulieren und neu prüfen.

### Was zeigt die Trainingskurve auf Folie 6b?

Die Kurve zeigt, wie stark der Actor bei derselben Beobachtung 60’000 Stück bevorzugt. Für die Auswahl zählen die mittleren Kosten auf 40 Validierungsjahren. Bei 468’000 Schritten waren sie am tiefsten. Die Präsentation spielt gespeicherte Stände ab.

### Wie kann ich das Training nachweisen?

Unter projekt startet python trainingsnachweis.py --kurz den ersten Trainingsabschnitt erneut. Das Protokoll unter fortsetzung/nachweis.txt belegt die vollständige Wiederholung. Die Grafik auf Folie 8 vergleicht die Gewichte der ersten Actor-Schicht bei 0 und 468’000 Schritten.

### Wann wären weniger Bestellungen finanziell interessant?

PPO spart gegenüber Regel 95 etwa drei Bestellungen im Jahr. Bei unveränderten Entscheidungen wäre der Kostenvorteil der Regel erst bei rund CHF 1’029 je Bestellung aufgebraucht. CHF 800 sind bereits eingerechnet. Das ist eine Modellrechnung für diese zwei Varianten.
