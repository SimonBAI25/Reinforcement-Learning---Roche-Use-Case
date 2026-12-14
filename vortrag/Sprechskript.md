# Sprechskript für die Teams-Aufnahme

[Alle Downloads](../DOWNLOADS.md) · [PDF mit Zeitmarken](Sprechskript.pdf) · [Word-Datei](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.1.0/vortrag/Sprechskript.docx) · [Film herunterladen](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.1.0/vortrag/Vortrag_8min.mp4)

Der gesprochene Teil dauert acht Minuten. Die 14 Hauptfolien wechseln automatisch. Sechs zusätzliche Folien stehen für Rückfragen bereit.

## Vor der Aufnahme

Öffne Vortrag_8min.mp4 lokal in einem Videoplayer. Die Datei ist absichtlich stumm. Stelle die Wiedergabe auf 1×, deaktiviere Wiederholung und blende die Steuerelemente aus. Deine Stimme kommt beim Aufzeichnen über das Mikrofon in Teams hinzu.

Lege dieses Skript auf ein zweites Gerät oder drucke die Seiten 2 bis 5 aus. Die kursiven Regiehinweise werden nicht mitgesprochen. Übe den Einstieg mit laufender Uhr. Du hast im Mittel rund 115 Wörter pro Minute. Zahlen darfst du runden.

## Aufnahme in Microsoft Teams

1. Öffne Teams auf dem Desktop. Wähle im Kalender «Jetzt besprechen» und starte eine eigene Besprechung. Prüfe Mikrofon und Kamera. Die Namen der Menüpunkte können je nach Version abweichen.

2. Teile über «Freigeben» nur das Fenster des Videoplayers. Schalte die Optimierung für Video ein, falls sie angeboten wird. Computerton kann ausbleiben. Die Aufnahme soll nur dein Mikrofon erfassen.

3. Wähle unter «Weitere Aktionen» die Funktion «Aufzeichnen und transkribieren» und dann «Aufzeichnung starten». Warte auf den sichtbaren Hinweis. Starte den Film bei 00:00 und beginne gleichzeitig zu sprechen.

4. Beende nach der Schlussfolie zuerst die Aufzeichnung und dann die Besprechung. Öffne die Datei im Besprechungschat oder in OneDrive unter «Aufzeichnungen». Prüfe Anfang, Diagramme, Ton und Ende. Bei einer festen Zeitgrenze kürze den Vor- und Nachlauf auf die acht Minuten des Films.

5. Mache vor dem Hauptversuch eine kurze Testaufnahme. Fehlt die Schaltfläche, kläre die Aufnahmerechte mit der Organisation. Ein externer Freigabelink für die fertige Aufnahme braucht passende Zugriffsrechte.

## Alternative mit den interaktiven Folien

Öffne Vortrag.html in Edge oder Chrome. F aktiviert Vollbild. Pos1 springt an den Anfang. T oder die Leertaste startet und pausiert den Ablauf. Die Pfeiltasten wechseln manuell. H blendet die Steuerung ein, A öffnet den Anhang. Der automatische Vortrag endet auf Folie 14. Lass den Mauszeiger während der Aufnahme am Rand.

Die MP4 ist für die Aufnahme am einfachsten. Die HTML-Datei eignet sich zur Probe und für Rückfragen. Die PDF-Folien zeigen Standbilder. Der Kurzfilm Bestellprozess.mp4 ist als separate Erläuterung gedacht und gehört nicht zur Laufzeit von acht Minuten.

## 00:00–00:17 · 01 · Bestellen im Blindflug?

*Die Lagerfahrt beginnt sofort. Einmal kurz in die Kamera schauen.*

Wie viel sollen wir heute bestellen? Der Lagerbestand ist bekannt, der Forecast liegt vor. Trotzdem bleibt die Entscheidung oft Gefühlssache. Woran erkennen wir, ob wir Engpässe vermeiden oder Material verschwenden?

## 00:17–00:57 · 02 · Wie heute bestellt wird

*Die drei Schritte erscheinen nacheinander. Nach dem Besteller folgt die Rollenbahn.*

Stellen wir uns einen Besteller vor, der bedruckte Faltschachteln beschafft. Eine seiner Grundlagen ist der geplante Bedarf aus OMP. Für eine Woche im nächsten Monat sieht er hier rund zwanzigtausend Stück. Er prüft den Lagerbestand und die offenen Bestellungen. Doch wie verlässlich war der Forecast bisher? Ohne diese Kennzahl muss er die Reserve selbst einschätzen. Die Druckerei liefert erst in drei bis fünf Wochen. Wechselt dann der Aufdruck, kann der Rest der alten Version wertlos werden.

## 00:57–01:33 · 03 · Wie gut war der Forecast?

*Erst Plan und Verbrauch für Woche 5 vergleichen, dann den Blick auf die Kurve lenken.*

Ich trenne zwei Fragen. Die erste ist, wie gut der Plan war. In meinem simulierten Beispiel stehen den zwanzigtausend geplanten Schachteln später knapp dreizehntausend tatsächlich benötigte gegenüber. Über alle Testjahre addiere ich die absoluten Fehler und teile sie durch den Gesamtbedarf. Das ergibt den WAPE. Vier Wochen im Voraus liegt er bei fast siebenunddreissig Prozent. Die zweite Frage lautet, wie viel man bei dieser Unsicherheit bestellen sollte. Hier setzt Reinforcement Learning an.

## 01:33–02:08 · 04 · Was der Agent entscheiden kann

*Den Weg vom Lager über die Bestellmenge zur Rückmeldung verfolgen.*

In der Vorlesung haben wir solche Folgen von Entscheidungen als Markov-Entscheidungsprozess kennengelernt. Der Agent braucht dafür mehr als den heutigen Lagerbestand. Es macht einen Unterschied, ob eine offene Lieferung nächste Woche oder in einem Monat eintrifft. Der Agent sieht deshalb auch die Liefertermine, fünf Prognosewerte und die Warnung vor einem Druckwechsel. Er wählt eine von sieben Bestellmengen. Nach dem Verbrauch meldet der Simulator die Kosten und den neuen Zustand zurück.

## 02:08–02:41 · 05 · Eine Woche im Modell

*Das erste Testjahr bleibt bis Folie 6 dasselbe. Auf den Unterschied zwischen Bestellung und Eingang hinweisen.*

Schauen wir uns die erste Messwoche an. Der PPO-Agent bestellt sechzigtausend Stück. Diese Menge kommt erst in Woche fünf. Nach dem aktuellen Verbrauch bleiben rund achtundzwanzigtausendsechshundert Stück übrig. Die Bestellung kostet achthundert Franken, die Lagerung rund vierhundertdreissig. Es gibt weder Rückstand noch Ausschuss. Der Simulator macht daraus eine negative Belohnung. Um zu beurteilen, ob sich die Bestellung lohnt, müssen wir auch die kommenden Wochen berücksichtigen.

## 02:41–03:26 · 06 · Wie der Agent lernt

*Den Actor zuerst erklären. Beim Critic die positive Abweichung zeigen. Keine Formel vorlesen.*

Der Actor verteilt die Wahrscheinlichkeit auf die sieben Mengen. Hier entfallen gut achtundneunzig Prozent auf sechzigtausend Stück. Das ist seine Präferenz, keine Liefergarantie. Der Critic schätzt den Wert der aktuellen Lage. Er berücksichtigt auch künftige Kosten und gewichtet sie mit der Zeit etwas weniger. In unserer Woche fällt die Rückmeldung zusammen mit dem neuen Wert etwas besser aus als erwartet. Das ist ein positiver TD-Fehler. Beim Training werden mehrere solcher Fehler kombiniert. A2C lernt synchron aus zwanzig Umgebungen. PPO nutzt die Daten mehrfach und dämpft mit Clipping den Anreiz für grosse Änderungen.

## 03:26–04:00 · 07 · Wie ich die Verfahren vergleiche

*Die drei Stichproben getrennt erklären. Die Serviceauswahl hat eine eigene Stichprobe.*

Das Netz darf im Training verschiedene Mengen ausprobieren. Pro Start durchläuft es zehntausend simulierte Jahre. Ich habe für beide Verfahren je drei Starts verglichen. Vierzig separate Jahre dienen dazu, einen Modellstand auszuwählen. Im Abschlusstest werden die Netze eingefroren und wählen jeweils die wahrscheinlichste Aktion. Alle Verfahren sehen die gleichen fünfhundert neuen Bedarfspfade. Als Vergleich dienen eine feste Bestellregel und zwei Prognoseregeln, eine davon mit zusätzlicher Reserve.

## 04:00–04:27 · 08 · Wann ist das Lager voll?

*Der frühere Versuch hält die Bestellregel konstant.*

Vor dem Hauptvergleich habe ich eine wichtige Annahme geprüft. Muss ich den Platz für eine Bestellung sofort reservieren? Oder reicht es, wenn er bei Ankunft verfügbar ist? Bei derselben Prognoseregel macht das rund zwölftausend Franken pro Jahr aus. Die zweite Variante funktioniert nur, wenn der Lieferant überschüssige Ware gegen Gebühr zurückhalten kann.

## 04:27–05:02 · 09 · Was beim Druckwechsel passiert

*Beim Stichtag kurz pausieren und alle drei Mengen vergleichen.*

Zurück zur Verschwendung. In einem ausgewählten Beispieljahr wird in Woche dreissig ein Druckwechsel angekündigt. Bei der festen Regel sind grosse Lieferungen bereits unterwegs. Am Ende von Woche dreiunddreissig bleiben rund neununddreissigtausend Schachteln übrig. Bei PPO sind es neuntausend. Die Prognoseregel vermeidet in dieser Woche jeden Ausschuss. Dafür fehlen ihr rund siebenhundertfünfzig Stück. Eine einzelne Woche kann also sehr überzeugend aussehen. Entscheidend ist der Durchschnitt über viele Jahre.

## 05:02–05:46 · 10 · Kosten und Ausschuss im Jahresvergleich

*Zuerst die günstigste Regel, dann die letzte Spalte zeigen. Den Richtungswechsel zum Einzeljahr betonen.*

Über fünfhundert neue Testjahre kostet die dynamische Prognoseregel am wenigsten, rund fünfundsechzigtausenddreihundert Franken im Jahr. PPO liegt knapp fünfhundert Franken darüber, A2C rund neunhundertfünfzig. Gegenüber der festen Regel spart PPO im Modell ungefähr sechzehntausend Franken, vor allem weil weniger Bedarf offen bleibt. Und jetzt kommt der überraschende Teil. Im Jahresmittel wirft PPO sogar rund sechstausendsechshundert Schachteln mehr weg als die feste Regel. Der Agent hat gelernt, die gewichteten Gesamtkosten zu senken. Weniger Abfall ist dabei nur eines von mehreren Zielen.

## 05:46–06:21 · 11 · Wie sicher ist der Unterschied?

*Den Nullpunkt und die beiden Intervalle erklären.*

Ist der kleine Kostenvorsprung der Prognoseregel belastbar? Ich vergleiche immer zwei Verfahren im selben Testjahr. Aus diesen Paaren ziehe ich zehntausend Mal neue Stichproben. Bei PPO reicht das Intervall von etwa zweihundertfünfzig Franken Vorteil bis zu rund zwölfhundert Franken Mehrkosten. Die Null liegt darin. Für A2C sind die Mehrkosten bei diesem Modellstart deutlicher. Bei anderen Trainingsstarts ändert sich auch die Reihenfolge der beiden Agenten.

## 06:21–06:53 · 12 · Wie viel Reserve sich lohnt

*Die Grenze von 95 Prozent ist eine Studienannahme.*

Wenn Lieferfähigkeit Vorrang hat, ist die Prognoseregel mit mehr Reserve interessant. Sie deckt knapp siebenundneunzig Prozent der Bedarfswochen vollständig. Das kostet rund zweitausendsiebenhundertfünfzig Franken mehr pro Jahr. In dreihundertvierundachtzig von fünfhundert Jahren erreicht sie das angenommene Ziel von fünfundneunzig Prozent. Die übrigen Jahre zeigen, weshalb ein guter Durchschnitt allein noch keine Garantie für die Produktion ist.

## 06:53–07:19 · 13 · Was bei einem verzerrten Plan passiert

*Den separaten Stresstest vom Hauptvergleich abgrenzen.*

Wie abhängig ist das Ergebnis vom Forecast? In einem separaten Stresstest habe ich den Plan um zwanzig Prozent gesenkt. Der tatsächliche Bedarf blieb gleich. Jetzt war die feste Regel am günstigsten. Sie nutzt die verzerrte Prognose gar nicht. Deshalb würde ich neben der Grösse des Fehlers auch seine Richtung überwachen.

## 07:19–08:00 · 14 · Was der Besteller morgen sehen sollte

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

### Wo lässt sich das Beispiel nachspielen?

Unter «Abgabe · PPO und A2C» zeigt die Simulation in Testjahr 1, Woche 1 die Werte des Actors und Critics. Für den Druckwechsel «Platz bei Wareneingang», Testjahr 50, Woche 33 wählen.
