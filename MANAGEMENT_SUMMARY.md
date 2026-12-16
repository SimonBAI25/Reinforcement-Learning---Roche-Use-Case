# Management Summary zur Packmittelplanung

[Alle Dokumente und Downloads](DOWNLOADS.md) · [Einseitiges PDF](dokumentation/Management_Summary.pdf) · [Word](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/dokumentation/Management_Summary.docx)

Die Fallstudie verfolgt zwei Ziele. Sie zeigt an einer Bestellentscheidung, wie ein Agent aus den späteren Folgen seiner Aktionen lernt. Sie prüft ausserdem, ob seine Mengenvorschläge dem Unternehmen gegenüber einer einfachen Prognoseregel einen messbaren Vorteil bringen.

**Empfehlung.** Für den Praxistest die einfache Prognoseregel auf das vereinbarte Serviceziel abstimmen. PPO im Parallelbetrieb beobachten und Bestellungen durch eine Person freigeben.

## Entscheidung für 95 % Lieferfähigkeit

In [1’000 weiteren Testjahren](dokumentation/Serviceziel.md) liegt die Lieferfähigkeit der neu abgestimmten Regel bei 95.29 % und die des Hybridmodells mit PPO bei 95.33 %. Ein Servicevorteil für PPO ist statistisch unsicher. Bei vergleichbarer Versorgung spart die Regel im Jahresmittel CHF 709 Gesamtkosten und 3’414 Schachteln Ausschuss. Das Hybridmodell löst pro Jahr rund drei Bestellungen weniger aus.

Das Ziel wird für den Durchschnitt erreicht. Nur 611 der 1’000 Jahre erreichen mit der Regel mindestens 95 %, mit PPO sind es 605. Für eine jährliche Mindestvorgabe müssten Einkauf und Planung einen eigenen Risikogrenzwert definieren und erneut testen.

[Prozessfilm in 44 Sekunden](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/vortrag/Bestellprozess.mp4) · [Studienbericht](dokumentation/Studienbericht.pdf)

## Welche Entscheidung heute schwerfällt

Der Besteller nutzt unter anderem den Bedarf aus OMP, den verfügbaren Vorrat und offene Lieferungen. In der geschilderten Situation fehlt ihm eine Kennzahl dafür, wie zuverlässig der damalige Plan über die Lieferfrist war. Ein grosser Puffer kann Engpässe vermeiden. Beim Druckwechsel können die übrigen Schachteln jedoch wertlos werden.

Die erste Verbesserung wäre, zu jedem historischen Planstand den später fälligen Bedarf zu erfassen. Die Summe der absoluten Abweichungen geteilt durch den Gesamtbedarf (WAPE) zeigt die Grösse der Fehler. Der Bias zeigt ihre Richtung. Im Modell beträgt der WAPE vier Wochen im Voraus **36.65 %**, obwohl der Bias bei nur **−0.07 %** liegt. Diese Werte beschreiben simulierte Pläne. Über die Genauigkeit von OMP im Betrieb sagen sie nichts aus.

## Was die ursprünglichen 500 Jahre zeigen

Pro Jahr und Artikel, im Mittel über dieselben 500 simulierten Jahre. Die drei hervorgehobenen Werte zeigen, dass die günstigste, die lieferfähigste und die abfallärmste Variante unterschiedliche Regeln sind.

| Verfahren | Kosten in CHF | Vollständig gedeckte Bedarfswochen | Ausschuss in Stück |
|:--|--:|--:|--:|
| Dynamische Prognoseregel | **65’347** | 92.70 % | 51’093 |
| Lernender Agent PPO | 65’833 | 92.38 % | 50’403 |
| Lernender Agent A2C | 66’297 | 92.66 % | 52’209 |
| Prognoseregel mit Serviceziel | 68’096 | **96.78 %** | 62’870 |
| Feste Bestellregel | 81’804 | 88.32 % | **43’746** |

- **Kosten und Abfall.** PPO kostet gegenüber der festen Regel CHF 15’972 weniger, verursacht aber 6’657 zusätzliche Schachteln Ausschuss. Der grösste Kosteneffekt kommt von weniger Rückständen. Die feste Regel ist eine Modellreferenz. Ein Vergleich mit den tatsächlichen Bestellungen steht aus.
- **Nutzen von Reinforcement Learning.** PPO kostet CHF 486 mehr als die dynamische Prognoseregel. Das gepaarte 95-%-Intervall reicht von CHF 249 Vorteil bis CHF 1’228 Mehrkosten. Keiner der sechs trainierten Modellstarts unterbietet die mittleren Kosten der Prognoseregel. Der Agent lernt die Bestellmenge. Die Prognose bleibt eine Eingabe.
- **Lieferfähigkeit.** Die Regel mit Reserve kostet CHF 2’749 mehr als die günstigste Regel und vermeidet im Mittel 2.06 Rückstandswochen. In 384 von 500 Jahren erreicht sie mindestens 95 % vollständig gedeckte Bedarfswochen. Ein Rückstand ist kein gemessener Produktionsstillstand.

## Wie viel Ausschuss spart zusätzliches Training?

Im [separaten Nachtest](dokumentation/Weitertraining.md) über 1’000 neue Jahresverläufe sinkt der Ausschuss mit PPO Material gegenüber dem bisherigen PPO um **6’561 Stück pro Jahr (13.0 %)**. Bei 14.2 % weniger Bestand bestellt der Agent häufiger. Die Jahreskosten steigen um CHF 1’634 und die Lieferfähigkeit sinkt von 92.39 % auf 90.27 %.

PPO Kosten reduziert den Ausschuss um 7.2 %. Der mittlere Kostenvorteil von CHF 386 gegenüber dem bisherigen PPO ist statistisch unsicher. Die Prognoseregel hat mit CHF 65’495 die tiefsten mittleren Kosten. Die feste Regel verursacht mit 41’724 Stück am wenigsten Ausschuss. Wer die Lieferfähigkeit erhalten will, sollte vorab eine verbindliche Untergrenze setzen.

[Einfach erklärt und überprüfbar](dokumentation/Trainingsnachweis.pdf) · [Jahreswerte](projekt/fortsetzung/ergebnis.csv) · [Trainingsprotokoll](projekt/fortsetzung/nachweis.txt)

## Was für einen Piloten entschieden werden muss

1. **Materials Management** wählt ein Packmittel und eine Länderfassung. Planung und Einkauf sichern die damaligen OMP-Planstände, fälligen Bedarfe, Zuläufe, tatsächlichen Entscheidungen und Lieferzeiten bis zur Freigabe.
2. **Disposition, Qualität und Controlling** vereinbaren vorab Mindestlieferfähigkeit, tolerierten Ausschuss und Kostenansätze. Der Einkauf klärt, ob Lieferanten überschüssige Ware tatsächlich zurückhalten können. Allein diese Annahme verändert die Jahreskosten in einem separaten Versuch um rund CHF 12’000.
3. **Das Projektteam** testet an einer späteren, getrennten Zeitspanne. Erst wenn eine Regel die Vorgaben erfüllt und die heutige Praxis übertrifft, sollte sie parallel Empfehlungen abgeben. Für RL zählt zusätzlich der Vergleich mit der einfachen Prognoseregel einschliesslich des Betriebsaufwands. Der Besteller gibt jede Bestellung selbst frei.

**Aussagegrenze.** Unabhängige Studienarbeit mit synthetischen Daten für einen Artikel. Die Studie belegt keine realen Einsparungen bei Roche. Sie enthält keine interne SAP-Konfiguration und keine Verbindung zu OMP. Beide Agenten stehen in der Tabelle mit dem vorab festgelegten Modellstart 742. Beträge und Stückzahlen wurden nach der Berechnung gerundet.

[Versuchsplan](projekt/README.md) · [Jahresmittel](projekt/vergleich/ergebnis.csv) · [Gepaarte Vergleiche](projekt/vergleich/kosten_und_ausschuss.csv) · [Prognosefehler](projekt/vergleich/prognose.csv) · [Bezug zu den Vorlesungen](dokumentation/Vorlesungsbezug.md)
