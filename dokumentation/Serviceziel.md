# Erster Servicetest mit 1’000 Jahren

Der [anschliessende Kontrolltest mit 2’000 Jahren](Kontrolltest.md) ist die Grundlage für die Folien 13 und 13b und die aktuelle Empfehlung. Im Rücktest sollten Regel 95 und die Grundformel ohne PPO zuerst gegen die bisherige Praxis antreten.

## Ergebnisse der ersten Stichprobe

Regel 95 verursacht hier CHF 709 weniger Kosten und 3’414 weniger unbrauchbare Schachteln pro Jahr als das Hybridmodell. Beim mittleren Service ist der Unterschied in dieser Stichprobe unsicher. Der Kostenregler in der Demo verwendet ausschliesslich diese ersten 1’000 Jahre.

[Interaktive Bestellvorschläge als HTML](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/projekt/Bestellvorschlag.html) · [Trainingspaket](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/dokumentation/Trainingspaket.zip) · [Studienbericht S. 14](Studienbericht.pdf) · [Kontrolle in 13b und A10](../vortrag/Folien.pdf)

Gegenüber der bisherigen Reserve spart PPO 7.0 % Ausschuss und 6.6 % Lagerkosten. Die gesamten Modellkosten sinken um CHF 752 im Jahr. Die Lieferfähigkeit nimmt um 1.28 Prozentpunkte ab. Diese Reserve ist eine simulierte Vergleichsregel. Eine Aussage über die reale Bestellpraxis wäre erst mit Betriebsdaten möglich.

## Eine Woche im Lager

Die Druckerei braucht drei bis fünf Wochen für die Lieferung. Der Einkauf kennt den Vorrat und die offenen Bestellungen. Eine einfache Regel berechnet anhand der Bedarfsprognose eine Bestellgrenze. Liegt der verfügbare Bestand einschliesslich Zulauf auf oder unter dieser Grenze, wird nachbestellt.

Im Hybridmodell kann PPO die Grenze jede Woche um bis zu 15’000 Schachteln verändern. Die gleiche Formel rechnet diese Entscheidung in eine Menge um. Im ersten Testjahr, Woche 5, ergibt sich folgendes Beispiel.

| Grösse | Ohne Anpassung | Mit PPO |
|:--|--:|--:|
| Lager plus offene Lieferungen | 123’273 | 123’273 |
| Bestellgrenze | 121’237 | 126’237 |
| Bestellung in Stück | 0 | 50’000 |

PPO erhöht die Grenze um 5’000. Sobald die Bestellung ausgelöst wird, füllt die Regel bis zur Grenze plus 40’000 auf und rundet auf 10’000er-Lose. Jede Bestellung ist auf 60’000 begrenzt. Klicke in der Demo auf **Nächste Abweichung**. Die Entscheidung lässt sich vormerken oder für eine Rückfrage markieren. Die Wiedergabe folgt weiterhin dem gespeicherten Verlauf.

Für die Prognosegüte werden nur bereits verstrichene Wochen mit dem jeweils vier Wochen alten Plan verglichen. WAPE beschreibt die absoluten Abweichungen im Verhältnis zum Gesamtbedarf. Der Bias zeigt, in welche Richtung der Plan insgesamt abweicht. Diese beiden Kennzahlen unterstützen den Menschen bei der Prüfung. PPO nutzt die aktuellen Prognosen, Bestände und Lieferinformationen. Das Modell verändert keine OMP-Prognose. Sämtliche Daten sind synthetisch. Die Demo ist offline und verschickt keine Bestellungen.

## Was hat der Nachtest ergeben?

Mittelwerte über dieselben 1’000 neuen Testjahre mit jeweils zwölf Vorlauf- und 52 Messwochen. Alle Modelle wurden vor dem Test ausgewählt. Jede Strategie baut pro Jahr ihre eigenen Lagerbestände auf. Die Kosten enthalten Bestellung, Lagerung, Rückstand und Ausschuss. Sämtliche Strategien werden zu denselben Preisen bewertet.

| Verfahren | Wochen-OTIF | Jahre ≥ 95 % | CHF gesamt | davon Lager | Ausschuss in Stück | Bestellungen |
|:--|--:|--:|--:|--:|--:|--:|
| Regel 95 | 95.29 % | 611 | 67’047 | 37’149 | 55’328 | 22.95 |
| Hybrid mit PPO | 95.33 % | 605 | 67’756 | 39’974 | 58’742 | 19.86 |
| Ohne PPO | 95.86 % | 670 | 67’242 | 40’463 | 59’056 | 19.88 |
| Bisherige Reserve | 96.61 % | 736 | 68’508 | 42’778 | 63’166 | 19.92 |
| Prognoseregel | 92.67 % | 363 | 65’582 | 34’545 | 51’200 | 18.24 |
| PPO Material | 90.03 % | 218 | 68’056 | 29’248 | 44’928 | 22.06 |
| PPO Kosten | 91.64 % | 303 | 66’470 | 32’368 | 48’365 | 19.81 |

**Was bedeuten 95 %?** Eine Bedarfswoche zählt als erfüllt, wenn die gesamte benötigte Menge sofort geliefert wird. Zuerst wird der Anteil je Jahr berechnet, dann dessen Mittelwert. Beim Hybridmodell reicht das 95-%-Intervall für diesen Mittelwert von 95.08 bis 95.57 %, bei Regel 95 von 95.04 bis 95.52 %. Das ist keine jährliche Garantie. In 395 bzw. 389 einzelnen Jahren liegt die Quote unter dem Ziel.

### Welcher Teil des Ergebnisses kommt von PPO?

Die Verfahren verwenden die Prognose für die Beschaffungszeit und berücksichtigen den bis zum Druckwechsel erwarteten Rest. Die folgenden Differenzen ergeben sich aus ungerundeten Jahreswerten, jeweils Hybrid minus Vergleich.

| Vergleich | Gesamtkosten | Lagerkosten | Ausschuss | Wochen-OTIF |
|:--|--:|--:|--:|--:|
| Gleiche Formel ohne PPO | +514 CHF | −489 CHF | −313 Stück | −0.53 Prozentpunkte |
| Bisherige Regel mit Reserve | −752 CHF | −2’804 CHF | −4’424 Stück | −1.28 Prozentpunkte |
| Neu gewählte Regel 95 | +709 CHF | +2’826 CHF | +3’414 Stück | +0.04 Prozentpunkte |

- **Gleiche Formel ohne PPO** isoliert den Effekt der gelernten Anpassung. Das Intervall für den Ausschuss reicht von −1’678 bis +1’030 Stück. Ein verlässlicher Vorteil beim Ausschuss ist hier nicht belegt.
- **Bisherige Reserve** priorisiert Lieferfähigkeit. Das Hybridmodell hält weniger auf Lager und wirft weniger weg, deckt aber auch weniger Bedarfswochen vollständig.
- **Regel 95** wurde für dieselbe Zielsetzung abgestimmt. Die Mehrkosten mit PPO liegen im 95-%-Intervall von CHF 289 bis 1’127, der zusätzliche Ausschuss zwischen 1’922 und 4’869 Stück. Beim Service reicht das Intervall von −0.14 bis +0.23 Prozentpunkten. Die drei eingesparten Bestellungen reichen zu den angesetzten CHF 800 je Bestellung nicht aus, um die Mehrkosten auszugleichen.

Die Intervalle beruhen auf 10’000 Bootstrap-Stichproben ganzer Jahrespaare. Die Unsicherheit bezieht sich auf die Testjahre bei festen Modellen. Die Studie kann keine Einsparungen für einen Betrieb belegen. Eine hohe Lieferfähigkeit in jedem einzelnen Jahr müsste als eigenes Ziel geprüft werden.

## Wie viel müssten die eingesparten Bestellungen wert sein?

Das Hybridmodell löst 19.859 statt 22.950 Bestellungen pro Jahr aus. Bei CHF 800 pro Bestellung entspricht das CHF 2’473 weniger Bestellkosten. Gleichzeitig steigen die Lagerkosten um CHF 2’826, die Ausschusskosten um CHF 205 und die Kosten für Rückstände um CHF 151. Aus diesen ungerundeten Beträgen ergeben sich CHF 708.89 Mehrkosten für PPO.

Bei unveränderten Entscheidungen und Mengen gilt für die Differenz zwischen PPO und Regel 95 mit Bestellkosten `p` in CHF

```text
Jahreskosten PPO − Jahreskosten Regel 95 = 708.89 − 3.091 × (p − 800)
Kostengleichheit bei 800 + 708.89 / 3.091 ≈ CHF 1’029 je Bestellung
```

Die Schwelle ist eine nachträgliche Modellrechnung mit Mittelwerten. Sie gilt für genau diese zwei Strategien. Bei diesem Preis ist die zugrunde liegende Formel ohne PPO weiterhin günstiger als beide. Für einen belastbaren Entscheid bei veränderten Kosten müsste man erneut trainieren, die Vergleichsregeln neu abstimmen und unabhängig testen.

In [Bestellvorschlag.html](../projekt/Bestellvorschlag.html) führt der Link «Bestellkosten prüfen» zum Schieberegler. Die vier Verfahren, die das mittlere Serviceziel erfüllen, werden für den gewählten Preis neu bewertet. Ausgangspunkt sind die [ungerundeten Jahresmittel](../projekt/ziel95/ergebnis.csv). Kosten für Betrieb und Wartung eines Lernsystems sind nicht enthalten. Der rechnerische Schnittpunkt mit Regel 95 liegt für die separate Kontrolle bei CHF 942. Die Unterschiede zwischen den Stichproben sind kein neuer Preisvorschlag.

## Wie wurde trainiert?

1. **Umgebung.** Die bestehende [Gymnasium-Simulation](../projekt/inventory.py) prüft die Lagergrenze beim Wareneingang. Zusätzlich zu 15 bestehenden Beobachtungen sieht der Agent drei abgeleitete Werte. Sie beschreiben die Lage relativ zur Bestellgrenze, den geschätzten Rest nach fünf Wochen und den Bedarf in vier Wochen. Die sieben Aktionen verschieben den Meldebestand von −15’000 bis +15’000 Stück in 5’000er-Schritten.
2. **Trainingsverfahren.** Drei neue PPO-Netze mit Zufallsstarts 742, 194 und 2026 lernen unabhängig von zufälligen Anfangsgewichten. Jedes erhält dieselben 8’000 Trainingsjahre mit den Nummern 30’000 bis 37’999. 416’000 Schritte je Lauf ergeben 1’248’000 Trainingsentscheidungen. Die Netze üben in 20 Umgebungen mit je 104 Schritten pro Rollout, fünf Epochen und fünf Teilmengen. Die Lernrate beträgt 0.0007, Gamma 0.99 und GAE-Lambda 0.95.
3. **Lernziel.** Der Vergleichswert ist Gesamtkosten plus 0.5 mal Lagerkosten plus 100 Punkte je 1’000 entsorgte Schachteln. Lagerhaltung und Abfall erhalten dadurch zusätzliches Gewicht. Diese Modellannahmen sind keine Roche-Kostensätze. Für jede unvollständig belieferte Bedarfswoche kommt im Training eine Strafe hinzu. Sie beginnt bei 4’000 und ändert sich nach jeweils 40 Trainingsjahren um 160 Punkte pro Prozentpunkt Abstand zu 96 %. Bei zu tiefer Lieferfähigkeit steigt sie, sonst sinkt sie bis auf null. Die Obergrenze beträgt 12’000. Der Puffer von einem Prozentpunkt dient der Stabilisierung. PPO erhält den negativen Wochenwert geteilt durch 10’000.
4. **Auswahl vor dem Test.** Je 24 PPO-Stände und Prognoseregeln werden auf denselben 500 neuen Jahren ab 9’000’000 verglichen. Das Kriterium ist eine untere einseitige Normalapproximation für den Mittelwert mit Bonferroni-Korrektur über 48 Kandidaten. Die ungerundete Untergrenze muss mindestens 95 % erreichen. 18 PPO-Stände und 16 Regeln erfüllen diese Vorgabe. Je Familie gewinnt der geringste mittlere Vergleichswert ohne die Trainingsstrafe.
5. **Gewählte Varianten.** Bei PPO gewinnt Start 2026 bei Schritt 416’000. Die zugrunde liegende Formel verwendet einen Quantilparameter von 0.985 und eine Auffüllmenge von 40’000. Bei Regel 95 gewinnt 0.985 mit 30’000, bei der bisherigen Reserve galten 0.99 und 40’000. Der Quantilparameter ist keine gemessene Lieferquote. Getestet wird separat auf den Jahren 10’000’000 bis 10’000’999.

## Wie lässt sich das nachprüfen?

Die Befehle laufen nach der [Installation](Weitertraining.md) im Ordner `projekt` oder im entpackten Trainingspaket. Modelldateien nur aus vertrauenswürdigen Quellen laden.

```bash
python -m unittest -v test_hybrid
python testlauf95.py --kurz
python testlauf95.py
python vorschlag.py
```

Der Kurztest trainiert die ersten 52’000 Wochen des ausgewählten Laufs neu und vergleicht alle Gewichte. Der anschliessende Test überprüft die publizierte Auswahl, die Rückmeldungen in allen 24’000 Trainingsjahren, die Resultate und die Daten der Demo. Für eine vollständige Wiederholung mit neuen Zielordnern gelten folgende Befehle.

```bash
python hybrid95.py lokal/service
python testlauf95.py --vergleich lokal/service
python testlauf95.py --quelle lokal/service --ziel lokal/resultate
```

Bei der vollständigen Wiederholung des ausgewählten Laufs stimmten alle neun Gewichtsstände bitgenau und die 8’000 Jahresprotokolle innerhalb numerischer Toleranz überein. Die Reproduktion gilt für die verwendete Linux-CPU-Umgebung mit Python 3.12 und [diesen Paketversionen](../projekt/requirements.txt). Andere Plattformen können numerisch abweichen.

[Training](../projekt/hybrid95.py) · [Auswertung](../projekt/testlauf95.py) · [Tests](../projekt/test_hybrid.py) · [Modell](../projekt/ziel95/PPO95.zip) · [Wiederholung](../projekt/ziel95/wiederholung.txt) · [Prüfung](../projekt/ziel95/pruefung.txt)

[Trainingsdaten](../projekt/ziel95/training.csv.gz) · [Prüfsummen](../projekt/ziel95/gewichte.json) · [Validierung](../projekt/ziel95/validierung.csv) · [Auswahl](../projekt/ziel95/auswahl.json) · [Jahreswerte](../projekt/ziel95/jahre.csv) · [Mittelwerte](../projekt/ziel95/ergebnis.csv) · [Intervalle](../projekt/ziel95/intervalle.csv) · [Beispiele](../projekt/ziel95/demo.csv)
