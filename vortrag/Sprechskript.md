# Sprechskript für die Teams-Aufnahme

[Präsentation laden](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.4.0/vortrag/Praesentation.html) · [PDF mit Zeitmarken](Sprechskript.pdf) · [Word-Datei](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.4.0/vortrag/Sprechskript.docx) · [Alle Downloads](../DOWNLOADS.md)

Acht Minuten mit 14 Hauptfolien und der Trainingsdemo 6b. Du steuerst jede Animation selbst. Die sechs Anhangfolien sind für Rückfragen gedacht.

### Präsentation vorbereiten

Öffne Praesentation.html in Edge, Chrome oder Firefox. Die heruntergeladene Datei funktioniert offline. Lege die Seiten 2 bis 5 dieses Skripts auf einen zweiten Bildschirm oder drucke sie aus. Die kursiven Regiehinweise liest du nicht vor.

Mit F schaltest du ins Vollbild. Ein Klick auf die Folie, die Leertaste oder der rechte Pfeil löst den nächsten Schritt aus. Mit dem linken Pfeil gehst du zurück. R wiederholt die Animation. Mit A wechselst du zum Anhang und wieder zurück.

### Trainingsdemo proben

Drücke T. Die Demo zeigt gespeicherte PPO-Modellstände in derselben simulierten Lagersituation. Beim ersten Aufruf siehst du das untrainierte Netz. Klicke zweimal weiter. Warte jeweils rund vier Sekunden, bis rechts der Bestand nach fünf Wochen steht. Ein weiterer Klick öffnet Folie 7. Mit Pos1 kommst du zurück zum Titel.

Plane 25 Sekunden für Folie 6b ein. Prüfe bei einer Probe drei Zeitmarken. Die Demo beginnt bei 03:13, der Lagervergleich auf Folie 8 bei 04:00 und das Fazit bei 07:19. Der Text entspricht rund 115 Wörtern pro Minute.

### Aufnahme in Microsoft Teams

1. Starte über den Teams-Kalender eine eigene Besprechung. Prüfe Mikrofon und Kamera. Teile über «Freigeben» nur das Browserfenster mit der Präsentation. Computerton ist nicht nötig.

2. Wähle «Weitere Aktionen», «Aufzeichnen und transkribieren» und «Aufzeichnung starten». Die Bezeichnungen und Aufnahmerechte hängen von der Teams-Version und deiner Organisation ab.

3. Warte auf den Aufnahmehinweis. Klicke auf den Titel, starte deine Stoppuhr und beginne zu sprechen. Achte beim Wechsel auf das erste Stichwort der nächsten Folie. Die Präsentation bleibt auf der Schlussfolie stehen.

4. Beende zuerst die Aufzeichnung und dann die Besprechung. Prüfe im Besprechungschat oder in OneDrive die Lautstärke, die Lesbarkeit der Diagramme und die Dauer. Kürze bei Bedarf den Vor- und Nachlauf.

Mache vorab eine kurze Probeaufnahme mit der Trainingsdemo. Die Zeiten gelten für die manuell gesteuerte HTML-Präsentation der Version 4.4.

## Vom Blindflug zur Entscheidung

### 00:00–00:17 · 01 · Bestellen im Blindflug?

*Auf die Titelfolie klicken. Die Lagerfahrt beginnt. Kurz in die Kamera schauen.*

Wie viel sollen wir heute bestellen? Der Lagerbestand ist bekannt, der Forecast liegt vor. Trotzdem bleibt die Entscheidung oft Gefühlssache. Woran erkennen wir, ob wir Engpässe vermeiden oder Material verschwenden?

### 00:17–00:57 · 02 · Wie heute bestellt wird

*Nach dem Besteller mit dem nächsten Klick die Rollenbahn zeigen.*

Stellen wir uns einen Besteller vor, der bedruckte Faltschachteln beschafft. Eine seiner Grundlagen ist der geplante Bedarf aus OMP. Für eine Woche im nächsten Monat sieht er hier rund zwanzigtausend Stück. Er prüft den Lagerbestand und die offenen Bestellungen. Doch wie verlässlich war der Forecast bisher? Ohne diese Kennzahl muss er die Reserve selbst einschätzen. Die Druckerei liefert erst in drei bis fünf Wochen. Wechselt dann der Aufdruck, kann der Rest der alten Version wertlos werden.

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

Ich zeige dieselbe Lagersituation vor und während des Trainings in Gymnasium. Anfangs bestellt der Agent vierzigtausend Stück. Nach zweiundfünfzigtausend Schritten wählt er sechzigtausend. Erst in Woche fünf trifft die grössere Lieferung ein. Beim günstigsten Modellstand entfallen auf diese Menge bereits über achtundneunzig Prozent. Weitertrainieren macht die Lösung wieder teurer.

### 03:38–04:00 · 07 · Wie ich die Verfahren vergleiche

*Trainingsjahre und Validierung zeigen. Dann auf die 500 Testjahre wechseln.*

Für PPO und A2C gab es je drei Trainingsläufe mit zehntausend simulierten Jahren. Vierzig weitere Jahre dienten der Modellauswahl. Danach habe ich die Modelle eingefroren. Alle fünf Verfahren mussten sich auf denselben fünfhundert neuen Bedarfspfaden bewähren.

## Lagergrenze und Druckwechsel

### 04:00–04:27 · 08 · Wann ist das Lager voll?

*Der frühere Versuch hält die Bestellregel konstant.*

Vor dem Hauptvergleich habe ich eine wichtige Annahme geprüft. Muss ich den Platz für eine Bestellung sofort reservieren? Oder reicht es, wenn er bei Ankunft verfügbar ist? Bei derselben Prognoseregel macht das rund zwölftausend Franken pro Jahr aus. Die zweite Variante funktioniert nur, wenn der Lieferant überschüssige Ware gegen Gebühr zurückhalten kann.

### 04:27–05:02 · 09 · Was beim Druckwechsel passiert

*Beim Stichtag kurz pausieren und alle drei Mengen vergleichen.*

Zurück zur Verschwendung. In einem ausgewählten Beispieljahr wird in Woche dreissig ein Druckwechsel angekündigt. Bei der festen Regel sind grosse Lieferungen bereits unterwegs. Am Ende von Woche dreiunddreissig bleiben rund neununddreissigtausend Schachteln übrig. Bei PPO sind es neuntausend. Die Prognoseregel vermeidet in dieser Woche jeden Ausschuss. Dafür fehlen ihr rund siebenhundertfünfzig Stück. Eine einzelne Woche kann also sehr überzeugend aussehen. Entscheidend ist der Durchschnitt über viele Jahre.

### 05:02–05:46 · 10 · Kosten und Ausschuss im Jahresvergleich

*Zuerst die günstigste Regel, dann die letzte Spalte zeigen. Den Richtungswechsel zum Einzeljahr betonen.*

Über fünfhundert neue Testjahre kostet die dynamische Prognoseregel am wenigsten, rund fünfundsechzigtausenddreihundert Franken im Jahr. PPO liegt knapp fünfhundert Franken darüber, A2C rund neunhundertfünfzig. Gegenüber der festen Regel spart PPO im Modell ungefähr sechzehntausend Franken, vor allem weil weniger Bedarf offen bleibt. Und jetzt kommt der überraschende Teil. Im Jahresmittel wirft PPO sogar rund sechstausendsechshundert Schachteln mehr weg als die feste Regel. Der Agent hat gelernt, die gewichteten Gesamtkosten zu senken. Weniger Abfall ist dabei nur eines von mehreren Zielen.

## Unsicherheit und Empfehlung

### 05:46–06:21 · 11 · Wie sicher ist der Unterschied?

*Den Nullpunkt und die beiden Intervalle erklären.*

Ist der kleine Kostenvorsprung der Prognoseregel belastbar? Ich vergleiche immer zwei Verfahren im selben Testjahr. Aus diesen Paaren ziehe ich zehntausend Mal neue Stichproben. Bei PPO reicht das Intervall von etwa zweihundertfünfzig Franken Vorteil bis zu rund zwölfhundert Franken Mehrkosten. Die Null liegt darin. Für A2C sind die Mehrkosten bei diesem Modellstart deutlicher. Bei anderen Trainingsstarts ändert sich auch die Reihenfolge der beiden Agenten.

### 06:21–06:53 · 12 · Wie viel Reserve sich lohnt

*Die Grenze von 95 Prozent ist eine Studienannahme.*

Wenn Lieferfähigkeit Vorrang hat, ist die Prognoseregel mit mehr Reserve interessant. Sie deckt knapp siebenundneunzig Prozent der Bedarfswochen vollständig. Das kostet rund zweitausendsiebenhundertfünfzig Franken mehr pro Jahr. In dreihundertvierundachtzig von fünfhundert Jahren erreicht sie das angenommene Ziel von fünfundneunzig Prozent. Die übrigen Jahre zeigen, weshalb ein guter Durchschnitt allein noch keine Garantie für die Produktion ist.

### 06:53–07:19 · 13 · Was bei einem verzerrten Plan passiert

*Den separaten Stresstest vom Hauptvergleich abgrenzen.*

Wie abhängig ist das Ergebnis vom Forecast? In einem separaten Stresstest habe ich den Plan um zwanzig Prozent gesenkt. Der tatsächliche Bedarf blieb gleich. Jetzt war die feste Regel am günstigsten. Sie nutzt die verzerrte Prognose gar nicht. Deshalb würde ich neben der Grösse des Fehlers auch seine Richtung überwachen.

### 07:19–08:00 · 14 · Was der Besteller morgen sehen sollte

*Mit der Entscheidung des Bestellers schliessen. Die letzten Sekunden für Blickkontakt nutzen.*

Was hilft also gegen den Blindflug? Ich würde dem Besteller zu jedem Plan den bisherigen Prognosefehler zeigen, und zwar passend zur Lieferzeit. Daneben sieht er einen Mengenvorschlag und die Folgen für Kosten, Verfügbarkeit und Ausschuss. Mit freigegebenen historischen Planständen würde ich zuerst die einfache Prognoseregel gegen die heutige Praxis testen. Anschliessend kann ein RL-Agent parallel Vorschläge machen. Die Freigabe bleibt beim Menschen. Mein Fazit ist, dass sich schon mit messbaren Prognosen und einer nachvollziehbaren Regel viel gewinnen lässt. Den zusätzlichen Nutzen von RL müssen echte Daten erst zeigen.

## Fragen nach dem Vortrag

Diese Antworten gehören nicht zu den acht Minuten. Die Anhangfolien A1 bis A6 helfen bei fachlichen Nachfragen.

### Warum überhaupt Reinforcement Learning?

Die heutige Aktion verändert den Bestand erst später. Die günstigste Entscheidung für eine einzelne Woche kann später einen Engpass auslösen. Ein lernendes Verfahren kann über mehrere Wochen abwägen. Ob sich der Aufwand lohnt, muss der Vergleich mit einer guten Regel zeigen.

### Lernt das System einen besseren Forecast?

Nein. Der Plan ist eine Eingabe. WAPE und Bias zeigen historische Fehler je Horizont. Das Netz lernt eine Bestellregel unter dieser Unsicherheit. Ein besserer Forecast bräuchte ein eigenes Prognosemodell.

### Was ist der Unterschied zwischen PPO und A2C?

Beide nutzen einen Actor und einen Critic. A2C aktualisiert das Modell synchron mit neu gesammelten Erfahrungen. PPO verwendet die Daten für mehrere Optimierungsschritte und begrenzt den Anreiz für grosse Änderungen der Aktionswahrscheinlichkeiten.

### Warum gibt es im Bericht mehrere Kostenniveaus?

Die Versuche unterscheiden sich in Lagerregel und Testjahren. Folie 8 isoliert die Kapazitätsannahme. Folie 9 illustriert einen früheren Einzelfall. Die Hauptergebnisse auf den Folien 10 bis 12 stammen aus den gleichen 500 neuen Jahren. Folie 13 ist ein separater Stresstest.

### Sind das echte Roche Daten?

Nein. Die Zahlen sind synthetisch. Die statische Regel ist eine vereinfachte Referenz. Der Pilot braucht reale Planstände, fällige Bedarfe, Wareneingänge, Druckfreigaben und Kosten in einer dafür freigegebenen Umgebung.

### Was bedeutet das Serviceziel?

Der Anteil vollständig bedienter Wochen wird zuerst je Jahr und dann über alle Jahre gemittelt. 96.78 % bedeuten daher weder 96.78 % vollständig belieferte Aufträge noch eine Garantie in jedem Jahr.

### Was zeigt die Trainingskurve auf Folie 6b?

Sie zeigt, wie stark der Actor im selben Zustand 60’000 Stück bevorzugt. Die Höhe der Kurve sagt nichts über den wirtschaftlichen Erfolg aus. Für die Auswahl zählen die mittleren Kosten in 40 Validierungsjahren. Bei 468’000 Schritten sind sie unter den zehn geprüften Ständen am niedrigsten.

### Wo lässt sich das Beispiel nachspielen?

Unter «Abgabe · PPO und A2C» zeigt die Simulation in Testjahr 1, Woche 1 die Werte des Actors und Critics. Für den Druckwechsel «Platz bei Wareneingang», Testjahr 50, Woche 33 wählen.
