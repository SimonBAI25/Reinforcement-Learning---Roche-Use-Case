# Sprechskript für die Teams-Aufnahme

[Präsentation laden](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.8.0/vortrag/Praesentation.html) · [PDF mit Zeitmarken](Sprechskript.pdf) · [Word-Datei](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.8.0/vortrag/Sprechskript.docx) · [Alle Downloads](../DOWNLOADS.md)

Acht Minuten mit 14 Hauptfolien und den Einschüben 6b und 13b. Du steuerst die Animationen selbst. Sechs Anhangfolien sind für Rückfragen vorgesehen.

### Präsentation vorbereiten

Öffne Praesentation.html in Edge, Chrome oder Firefox. Die heruntergeladene Datei funktioniert offline. Lege die Seiten 2 bis 5 dieses Skripts auf einen zweiten Bildschirm oder drucke sie aus. Die kursiven Regiehinweise liest du nicht vor.

Mit F schaltest du ins Vollbild. Ein Klick auf die Folie, die Leertaste oder der rechte Pfeil löst den nächsten Schritt aus. Mit dem linken Pfeil gehst du zurück. R wiederholt die Animation. Mit A wechselst du zum Anhang und wieder zurück.

### Trainingsdemo und Lager proben

T startet die Trainingsdemo. Mit L springst du zum Lager. Klicke jeweils zweimal weiter. Z zeigt auf Folie 13b die bisherige Reserve. Drei Klicks ergänzen PPO, Regel 95 und das Fazit. Mit Pos1 kehrst du zum Beginn zurück.

Kontrolliere die Zeitmarken. Die Trainingsdemo beginnt bei 03:13, das Lager bei 05:50, der Test zum Serviceziel bei 06:47 und das Fazit bei 07:27.

### Aufnahme in Microsoft Teams

1. Starte über den Teams-Kalender eine eigene Besprechung. Prüfe Mikrofon und Kamera. Teile über «Freigeben» nur das Browserfenster mit der Präsentation. Computerton ist nicht nötig.

2. Wähle «Weitere Aktionen», «Aufzeichnen und transkribieren» und «Aufzeichnung starten». Die Bezeichnungen und Aufnahmerechte hängen von der Teams-Version und deiner Organisation ab.

3. Warte auf den Aufnahmehinweis. Klicke auf den Titel, starte deine Stoppuhr und beginne zu sprechen. Achte beim Wechsel auf das erste Stichwort der nächsten Folie. Die Präsentation bleibt auf der Schlussfolie stehen.

4. Beende zuerst die Aufzeichnung und dann die Besprechung. Prüfe im Besprechungschat oder in OneDrive die Lautstärke, die Lesbarkeit der Diagramme und die Dauer. Kürze bei Bedarf den Vor- und Nachlauf.

Nimm vorab eine kurze Probe mit beiden Animationen auf. Die Zeitmarken gelten für die manuelle Präsentation 4.8.

## Vom Blindflug zur Entscheidung

### 00:00–00:17 · 01 · Bestellen im Blindflug?

*Auf den Titel klicken. Während der Lagerfahrt zuerst das Lernziel, dann die Praxisfrage nennen.*

Warum bestellen wir manchmal nach Gefühl, obwohl ein Forecast vorliegt? Ich wollte Reinforcement Learning an einem konkreten Beispiel verstehen und prüfen, wie und wann es sich im Unternehmen sinnvoll einsetzen lässt.

### 00:17–00:57 · 02 · Wie heute bestellt wird

*Nach dem Besteller mit dem nächsten Klick die Rollenbahn zeigen.*

Nehmen wir einen Besteller, der bedruckte Faltschachteln beschafft. Eine seiner Grundlagen ist der geplante Bedarf aus OMP. Für eine Woche im nächsten Monat sieht er hier rund zwanzigtausend Stück. Er prüft den Lagerbestand und die offenen Bestellungen. Doch wie verlässlich war der Forecast bisher? Ohne diese Kennzahl muss er die Reserve selbst einschätzen. Die Druckerei liefert erst in drei bis fünf Wochen. Wechselt dann der Aufdruck, kann der Rest der alten Version wertlos werden.

### 00:57–01:33 · 03 · Wie gut war der Forecast?

*Erst Plan und Verbrauch für Woche 5 vergleichen, dann den Blick auf die Kurve lenken.*

Ich trenne zwei Fragen. Die erste ist, wie gut der Plan war. In meinem simulierten Beispiel stehen den zwanzigtausend geplanten Schachteln später knapp dreizehntausend tatsächlich benötigte gegenüber. Über alle Testjahre addiere ich die absoluten Fehler und teile sie durch den Gesamtbedarf. Das ergibt den WAPE. Vier Wochen im Voraus liegt er bei fast siebenunddreissig Prozent. Die zweite Frage lautet, wie viel man bei dieser Unsicherheit bestellen sollte. Hier setzt Reinforcement Learning an.

### 01:33–02:08 · 04 · Was der Agent entscheiden kann

*Den Weg vom Lager über die Bestellmenge zur Rückmeldung verfolgen.*

In der Vorlesung haben wir solche Folgen von Entscheidungen als Markov-Entscheidungsprozess kennengelernt. Der Agent braucht dafür mehr als den heutigen Lagerbestand. Es macht einen Unterschied, ob eine offene Lieferung nächste Woche oder in einem Monat eintrifft. Der Agent sieht deshalb auch die Liefertermine, fünf Prognosewerte und die Warnung vor einem Druckwechsel. Er wählt eine von sieben Bestellmengen. Nach dem Verbrauch meldet der Simulator die Kosten und den neuen Zustand zurück.

## Wie PPO die Bestellmenge lernt

### 02:08–02:41 · 05 · Eine Woche im Modell

*Dasselbe Testjahr bis 6b. Bestellung und späteren Wareneingang unterscheiden.*

Schauen wir uns die erste Messwoche an. Der PPO-Agent bestellt sechzigtausend Stück. Diese Menge kommt erst in Woche fünf. Nach dem aktuellen Verbrauch bleiben rund achtundzwanzigtausendsechshundert Stück übrig. Die Bestellung kostet achthundert Franken, die Lagerung rund vierhundertdreissig. Es gibt weder Rückstand noch Ausschuss. Der Simulator macht daraus eine negative Belohnung. Um zu beurteilen, ob sich die Bestellung lohnt, müssen wir auch die kommenden Wochen berücksichtigen.

### 02:41–03:13 · 06 · Wie der Agent lernt

*Actor, Critic und TD-Fehler nacheinander zeigen. Dann zu Folie 6b wechseln.*

Der Actor verteilt die Wahrscheinlichkeit auf sieben Bestellmengen. Hier bevorzugt er sechzigtausend Stück. Der Critic schätzt, was uns die aktuelle Lage langfristig kostet. Die Rückmeldung und der neue Schätzwert fallen zusammen etwas besser aus als erwartet. Das ergibt einen positiven TD-Fehler. Aus solchen Signalen lernt der Agent. PPO nutzt die Erfahrungen mehrfach und begrenzt mit Clipping den Anreiz für grosse Änderungen.

### 03:13–03:38 · 06b · Wie verändert sich die Bestellung?

*03:13 Start. 03:21 Klick auf 52’000. 03:28 Klick auf 468’000. 03:38 weiter zu Folie 7.*

Das sind gespeicherte Modellstände aus echtem Training in einem simulierten Lager. Anfangs wählt der Agent vierzigtausend Stück. Nach zweiundfünfzigtausend Schritten bestellt er sechzigtausend. Erst in Woche fünf kommt die grössere Lieferung an. Beim ausgewählten Modell bevorzugt er in dieser Lage sechzigtausend Stück mit rund achtundneunzig Prozent.

### 03:38–04:00 · 07 · Wie ich die Verfahren vergleiche

*Trainingsjahre und Validierung zeigen. Dann auf die 500 Testjahre wechseln.*

Für PPO und A2C gab es je drei Trainingsläufe mit zehntausend simulierten Jahren. Vierzig weitere Jahre dienten der Modellauswahl. Danach habe ich die Modelle eingefroren. Alle fünf Verfahren mussten sich auf denselben fünfhundert neuen Bedarfspfaden bewähren.

## Was kostet eine bessere Versorgung?

### 04:00–04:37 · 08 · Kosten und Ausschuss im Jahresvergleich

*Zuerst die günstigste Regel, dann die Spalte mit dem Ausschuss zeigen.*

Über fünfhundert Testjahre ist die Prognoseregel im Mittel am günstigsten. Sie kostet rund fünfundsechzigtausenddreihundert Franken pro Jahr. PPO liegt knapp fünfhundert Franken darüber. Die feste Bestellregel ist viel teurer, wirft aber am wenigsten weg. Das erklärt sich durch die kleineren Vorräte. Wer wenig auf Lager hat, hat beim Druckwechsel wenig zu entsorgen. Dafür fehlt häufiger Material für die Produktion.

### 04:37–05:05 · 09 · Wie sicher ist der Unterschied?

*Auf den Nullpunkt und die Intervalle zeigen.*

Wie sicher ist dieser Kostenunterschied? Ich vergleiche immer zwei Verfahren im selben Jahr. Aus diesen Jahrespaaren ziehe ich zehntausend neue Stichproben. Die Spanne für PPO reicht von einem kleinen Vorteil bis zu Mehrkosten. Deshalb ist offen, ob PPO wirklich günstiger oder teurer ist als die einfache Prognoseregel.

### 05:05–05:31 · 10 · Wann sich eine Reserve lohnt

*Die Zielgrenze von 95 Prozent als Studienannahme benennen.*

Wenn die Produktion zuverlässig beliefert werden muss, hilft eine zusätzliche Reserve. Damit lässt sich der Bedarf in knapp siebenundneunzig Prozent der Bedarfswochen vollständig decken. Die Reserve kostet allerdings rund zweitausendsiebenhundertfünfzig Franken mehr im Jahr. Und bei einem Druckwechsel bleibt mehr übrig.

## Weitertraining und Druckwechsel

### 05:31–05:50 · 11 · Was ein verzerrter Plan verändert

*Den Stresstest vom Ergebnis der 500 Jahre abgrenzen.*

Was, wenn der Plan systematisch zu tief liegt? In einem separaten Versuch senke ich die Prognose um zwanzig Prozent. Der tatsächliche Bedarf bleibt gleich. Jetzt gewinnt die feste Regel. Deshalb sollten wir die Planqualität regelmässig messen.

### 05:50–06:19 · 12 · Zwei Lager vor dem Druckwechsel

*Beim Verbrauch und beim Wechsel je einmal klicken.*

Kann PPO lernen, weniger wegzuwerfen? Ich habe drei Varianten weitertrainiert. Bei zwei davon zählt Abfall stärker. Rechts liegt durch frühere Entscheidungen weniger auf Lager. Beide liefern die benötigten Schachteln. Beim neuen Aufdruck werden die Reste unbrauchbar. Rechts entsorgen wir in diesem Beispiel zwanzigtausend Stück weniger. Andere Wechsel können anders ausgehen.

### 06:19–06:47 · 13 · Der Preis für weniger Ausschuss

*Kostenmodell, Materialmodell und abschliessend die Unterschiede einblenden.*

In tausend neuen Jahren spart das Materialmodell gegenüber dem bisherigen PPO dreizehn Prozent Ausschuss. Dafür steigen die jährlichen Kosten um rund sechzehnhundert Franken. Die Lieferfähigkeit fällt auf neunzig Prozent. Das wäre problematisch, wenn wir mindestens fünfundneunzig Prozent der Bedarfswochen vollständig beliefern wollen. Also habe ich die Aufgabe verändert.

### 06:47–07:27 · 13b · Was bringt PPO im Vergleich?

*Reserve zeigen. Dann PPO, Regel 95 und zuletzt die Jahreszahlen einblenden.*

Jetzt berechnet eine Regel, wann bestellt wird. PPO darf die Reserve anpassen. Gegenüber der bisherigen Reserve spart es sieben Prozent Ausschuss und rund siebenhundertfünfzig Franken im Jahr. Die Lieferfähigkeit sinkt auf gut fünfundneunzig Prozent. Ich habe auch eine einfache Regel auf dasselbe Ziel abgestimmt. Sie spart gegenüber PPO nochmals siebenhundertneun Franken und rund dreitausendvierhundert Schachteln. Beide erreichen das Ziel im Durchschnitt. PPO schafft es aber nur in sechshundertfünf von tausend Jahren.

### 07:27–08:00 · 14 · Was ich gelernt habe

*Auf die Praxisfrage vom Anfang zurückkommen. Beim letzten Klick zur Kamera schauen.*

Was nehme ich mit? PPO bestellt seltener. Die zusätzlichen Lagerkosten sind aber höher als die Einsparung. Im Unternehmen würde ich für einen Artikel frühere OMP-Prognosen mit dem tatsächlichen Bedarf vergleichen. Dann würde ich Regel fünfundneunzig testen und PPO parallel Vorschläge machen lassen. Bei Druckwechseln würde ich besonders auf die Reste achten. Der Besteller entscheidet.

## Fragen nach dem Vortrag

Diese Antworten gehören nicht zu den acht Minuten. Die Anhangfolien A1 bis A6 helfen bei fachlichen Nachfragen.

### Warum überhaupt Reinforcement Learning?

Die heutige Aktion verändert den Bestand erst später. Die günstigste Entscheidung für eine einzelne Woche kann später einen Engpass auslösen. Ein lernendes Verfahren kann über mehrere Wochen abwägen. Ob sich der Aufwand lohnt, muss der Vergleich mit einer guten Regel zeigen.

### Lernt das System einen besseren Forecast?

Nein. Der Plan ist eine Eingabe. WAPE und Bias zeigen historische Fehler je Horizont. Das Netz lernt eine Bestellregel unter dieser Unsicherheit. Ein besserer Forecast bräuchte ein eigenes Prognosemodell.

### Was ist der Unterschied zwischen PPO und A2C?

Beide nutzen einen Actor und einen Critic. A2C aktualisiert das Modell synchron mit neu gesammelten Erfahrungen. PPO verwendet die Daten für mehrere Optimierungsschritte und begrenzt den Anreiz für grosse Änderungen der Aktionswahrscheinlichkeiten.

### Warum gibt es im Bericht mehrere Kostenniveaus?

Folien 8 bis 10 verwenden 500 Jahre. Folie 11 ist ein Stresstest. Die Werte auf 12 und 13 stammen aus einem ersten Nachtest, jene auf 13b aus einem zweiten. Die 13 % auf Folie 13 und die 7 % auf Folie 13b haben unterschiedliche Vergleichsmodelle.

### Sind das echte Roche Daten?

Nein. Die Zahlen sind synthetisch. Die statische Regel ist eine vereinfachte Referenz. Der Pilot braucht reale Planstände, fällige Bedarfe, Wareneingänge, Druckfreigaben und Kosten in einer dafür freigegebenen Umgebung.

### Was bedeutet das Serviceziel?

Wir berechnen für jedes Jahr, wie viele Bedarfswochen vollständig beliefert wurden. Die 95.33 % sind der Mittelwert dieser Anteile. PPO liegt in 395 Jahren unter 95 %, Regel 95 in 389.

### Was zeigt die Trainingskurve auf Folie 6b?

Sie zeigt, wie stark der Actor im selben Zustand 60’000 Stück bevorzugt. Die Höhe der Kurve sagt nichts über den wirtschaftlichen Erfolg aus. Für die Auswahl zählen die mittleren Kosten in 40 Validierungsjahren. Bei 468’000 Schritten sind sie unter den zehn geprüften Ständen am niedrigsten.

### Wie kann ich das Training nachweisen?

Im Ordner projekt prüft python trainingsnachweis.py --kurz den ersten PPO-Lernschritt. Für das Hybridmodell trainiert python testlauf95.py --kurz die ersten 52’000 Wochen neu. Beide Programme vergleichen die Gewichte mit gespeicherten Referenzen.

### Wann wären weniger Bestellungen finanziell interessant?

PPO spart gegenüber Regel 95 etwa drei Bestellungen im Jahr. Bei unveränderten Entscheidungen wäre der Kostenvorteil der Regel erst bei rund CHF 1’029 je Bestellung aufgebraucht. CHF 800 sind bereits eingerechnet. Das ist eine Modellrechnung für diese zwei Varianten.
