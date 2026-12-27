# Was bringt Reinforcement Learning beim Bestellen?

**Entscheidung für einen Rücktest** · Bei einem Ziel von mindestens 95 % Lieferfähigkeit im Mittel würde ich zuerst zwei einfache Regeln prüfen. Regel 95 ist in diesem Vergleich am günstigsten. Die Grundformel ohne PPO deckt mehr Wochen vollständig ab. Vor einer betrieblichen Entscheidung muss klar sein, wie teuer ein Engpass ist und wie oft das Ziel verfehlt werden darf.

[Studienbericht, S. 15](Studienbericht.pdf) · [Folien 13, 13b und A10](../vortrag/Folien.pdf) · [Management Summary](../MANAGEMENT_SUMMARY.md) · [Daten zum Nachrechnen](../projekt/kontrolle/) · [Ausgabe der Prüfprogramme](Prueflauf_5.0.txt)

## Was hat sich gegenüber den früheren Versuchen geändert?

| Stichprobe | Was wird verglichen? | Wo ist das sichtbar? |
|---|---|---|
| 500 Jahre | PPO, A2C und drei Regeln mit verschiedenen Trainingsstarts für die Agenten | [Erster Vergleich](../projekt/vergleich/ergebnis.csv) und Folie 9 |
| 1’000 Jahre | Weitertraining für weniger Ausschuss. Der ursprüngliche Referenzstand hatte weniger Lernschritte. | [Materialtest](Weitertraining.md), Bericht S. 13 und Lagerbeispiel auf Folie 12 |
| Andere 1’000 Jahre | Die gelernte Anpassung der Bestellgrenze gegen verschiedene Regeln | [Erster Servicetest](Serviceziel.md), Bericht S. 14 und Kostenregler in der Demo |
| 2’000 neue Jahre | Gleiche Trainingsdauer beim Materialversuch, dieselbe Formel mit und ohne PPO beim Serviceziel | [Kontrolltest](../projekt/kontrolle/ergebnis.csv), Bericht S. 15 und Folien 13 und 13b |

Die [Fragestellungen und Modellstände](../projekt/kontrolle/Versuchsplan.md) wurden [vor der Berechnung festgehalten](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/commit/df5752f78b8bdcf3fe5a477091e8125fc810b1b2). Der Test verwendet eingefrorene Modelle. Keines wurde anhand der 2’000 Kontrolljahre ausgewählt oder nachtrainiert.

## 1. Wirkt die zusätzliche Strafe für unbrauchbare Schachteln?

Beim ersten Versuch war der Ausschuss um 13.0 % gesunken. Das Materialmodell hatte aber 624’000 Schritte hinter sich und sein Vergleichspartner erst 468’000. Um den Einfluss der Trainingsdauer auszuschliessen, vergleiche ich jetzt beide Fortsetzungen bei 624’000 Schritten. Die Netzgewichte und der Optimierer zu Beginn sowie die Trainingsszenarien waren gleich. Beide Modelle haben seit dem gemeinsamen Start je 156’000 Schritte gelernt. Im Test kostet die Entsorgung für beide CHF 60 pro 1’000 Stück.

| Zusatzstrafe je 1’000 Stück im Training | Ausschuss in Stück | CHF pro Jahr | Wochen-OTIF |
|---|---:|---:|---:|
| CHF 0 | 49’004 | 65’715 | 92.73 % |
| CHF 600 | 42’302 | 67’632 | 90.23 % |

**Die zusätzliche Strafe verändert das Verhalten.** Pro Jahr sinkt der Ausschuss um 6’702 Schachteln oder 13.7 %. Das gepaarte 95-%-Intervall reicht von 5’698 bis 7’719 weniger. Die Lagerkosten sinken um CHF 5’322. Dem stehen rund CHF 5’000 höhere Rückstandskosten und CHF 2’641 zusätzliche Bestellkosten gegenüber. Inklusive Entsorgung steigen die Kosten um CHF 1’917 (CHF 1’491 bis 2’343). Die Lieferfähigkeit fällt um 2.50 Prozentpunkte (2.32 bis 2.68).

**Lehre aus dem Reward** · Wer nur den Materialverlust stärker bestraft, kann häufigere Fehlmengen bekommen. Deshalb zuerst festlegen, welche Mindestversorgung die Produktion braucht.

## 2. Bringt die wöchentliche Anpassung der Bestellgrenze etwas?

Das Hybridmodell verbindet eine Bestellformel mit PPO. Der Agent ändert die Schwelle für eine Bestellung wöchentlich um bis zu 15’000 Stück. Die Grundformel ohne PPO verwendet dieselben Parameter. Regel 95 wurde separat abgestimmt und füllt weniger weit auf. Die Reserve hält mehr Sicherheit vor. Die Bezeichnungen stehen für simulierte Regeln.

| Verfahren | Quantil | Auffüllspanne | CHF pro Jahr | Ausschuss | Wochen-OTIF | Jahre ≥ 95 % |
|---|---:|---:|---:|---:|---:|---:|
| Grundformel ohne PPO | 0.985 | 40’000 | 66’639 | 56’970 | 96.03 % | 1’367 |
| Grundformel mit PPO | 0.985 | 40’000 | 66’974 | 56’172 | 95.75 % | 1’285 |
| Regel 95 | 0.985 | 30’000 | 66’535 | 53’370 | 95.56 % | 1’256 |
| Bisherige Reserve | 0.990 | 40’000 | 68’178 | 60’188 | 96.82 % | 1’555 |

Das Quantil steuert, wie vorsichtig die Regel den künftigen Bedarf ansetzt. Die Auffüllspanne gibt den Abstand zwischen Bestellgrenze und Zielbestand an. Sie ist keine feste Bestellmenge.

| PPO minus Vergleichsregel | Mehrkosten in CHF | Ausschuss in Stück | Lieferfähigkeit in Prozentpunkten |
|---|---:|---:|---:|
| Identische Formel ohne PPO | +335 [62, 605] | −798 [−1’773, 158] | −0.28 [−0.40, −0.17] |
| Regel 95 | +440 [163, 711] | +2’802 [1’858, 3’715] | +0.19 [0.07, 0.31] |
| Bisherige Reserve | −1’204 [−1’453, −952] | −4’015 [−4’974, −3’064] | −1.08 [−1.19, −0.97] |

**Die Wahl des Vergleichs entscheidet über die Aussage.** Nur die erste Zeile isoliert den Eingriff des trainierten Agenten in die Grundformel. Die um CHF 398 niedrigeren Lagerkosten gleichen die um CHF 806 höheren Rückstandskosten nicht aus. Nach Einbezug der Bestell- und Entsorgungskosten bleiben CHF 335 Mehrkosten. Beim Ausschuss sind sowohl ein Rückgang als auch ein leichter Anstieg mit den Daten vereinbar.

**Ein höherer Mittelwert sichert kein einzelnes Jahr ab.** PPO gewinnt gegenüber Regel 95 im Mittel 0.19 Prozentpunkte bei den vollständig belieferten Bedarfswochen. Bei der Quote der Jahre mit mindestens 95 % sind es 1.45 Prozentpunkte. Das Intervall für diese zweite Kennzahl reicht von −0.60 bis +3.50 Prozentpunkten. Ein verlässlicher Vorteil bei der jährlichen Zielerreichung bleibt offen.

**Wert vermiedener Bestellungen** · PPO löst gegenüber Regel 95 durchschnittlich 3.1035 Bestellungen pro Jahr weniger aus. Bei unveränderten Entscheidungen gleichen sich die Kosten rechnerisch bei etwa CHF 942 je Bestellung aus (800 + 439.52 / 3.1035). Der Preisregler in der Demo verwendet den ersten Servicetest. Dort liegt der Schnittpunkt bei rund CHF 1’029. Beide Werte sind paarweise Modellrechnungen. Die Grundformel ohne PPO bleibt bei diesen Preisen eine Alternative. Für einen geänderten Kostensatz müssten Auswahl und Training neu geprüft werden.

## So lässt sich der Kontrolltest wiederholen

Nach der [Installation](../README.md#installation-und-prüfung) im Ordner `projekt` oder im entpackten Trainingspaket ausführen.

```bash
python kontrolltest.py
```

Der [Code](../projekt/kontrolltest.py) prüft die Gewichte gegen die archivierten Protokolle, berechnet alle Verläufe und vergleicht die Ergebnisse mit den gespeicherten Referenzen. Für ein eigenes, neues Ausgabeverzeichnis dient `python kontrolltest.py --export lokal/kontrolle`. Das vollständige Projekt lässt sich aus dem Stammverzeichnis mit `python pruefen.py` prüfen.

- [Jahreswerte](../projekt/kontrolle/jahre.csv.gz) enthalten 12’000 Zeilen mit Kostenbestandteilen, Bestellungen, Bedarfswochen und Zielerreichung. Sechs Verfahren sehen dieselben 2’000 Szenarien. Pro Jahr folgen auf zwölf Vorlaufwochen 52 Messwochen. Die Bestände und Bestellungen entwickeln sich je Verfahren eigenständig.
- [Mittelwerte](../projekt/kontrolle/ergebnis.csv) sind Jahresdurchschnitte pro Artikel. Wochen-OTIF ist der mittlere jährliche Anteil der Bedarfswochen mit sofortiger Volllieferung. Wochen ohne Bedarf bleiben im Nenner unberücksichtigt. `years_at_target` zählt die Jahre, in denen der Anteil mindestens 95 % erreicht. Differenzen werden vor dem Runden gebildet.
- [Intervalle](../projekt/kontrolle/differenzen.csv) beruhen auf 10’000 Bootstrap-Wiederholungen ganzer Jahrespaare. Für jedes Paar werden dieselben Jahre mit Zurücklegen gezogen. Die Grenzen sind die Perzentile 2.5 und 97.5. Die Klammern in der Tabelle zeigen punktweise 95-%-Intervalle der Unterschiede. Die Striche auf Folie 13b zeigen dagegen Intervalle der einzelnen Mittelwerte. Aus der Überlappung der Striche folgt keine Aussage über die gepaarte Differenz.

Alle Ergebnisse gelten für die festgelegten Modelle und die synthetische Umgebung. Die Intervalle erfassen weder die Streuung durch neue Trainingsstarts noch die Unsicherheit einer Übertragung auf reale Betriebsdaten. Das Modell bewertet Bestellmengen. Es verbessert den Forecast selbst nicht.
