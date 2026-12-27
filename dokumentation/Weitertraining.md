# Hat der Computer wirklich gelernt?

**Ja.** Im Projekt gibt es drei verschiedene Dinge. Die Simulation erzeugt die Übungsaufgaben. Im Training verändert ein Lernverfahren die Zahlen in einem neuronalen Netz. Die Lageranimation spielt ausgewählte Ergebnisse ab. Wer prüfen will, ob das Netz wirklich lernt, kann das Training mit dem untenstehenden Befehl wiederholen.

[Erklärung und Nachweis auf drei Seiten](Trainingsnachweis.pdf) · [Kleines Prüfprogramm mit Modellen herunterladen](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/dokumentation/Trainingspaket.zip) · [Protokoll der vollständigen Wiederholung](../projekt/fortsetzung/nachweis.txt) · [Lager öffnen nach Download](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/projekt/Lager.html)

## Was gleich langes Training zeigt

Der [Kontrolltest](Kontrolltest.md) vergleicht die Fortsetzungen mit Aufschlag 0 und 600 bei je 624’000 Schritten. Bei gleichem Trainingsumfang sinkt der Ausschuss um 13.7 %, die Lieferfähigkeit aber auch um 2.50 Prozentpunkte. Der zugehörige Zwischenstand ohne Aufschlag liegt in [Kosten624.zip](../projekt/kontrolle/Kosten624.zip). Seine Gewichte stimmen mit dem ursprünglichen [Gewichtsprotokoll](../projekt/fortsetzung/gewichte.json) überein. Beide Modelle werden im Kontrolltest nur ausgewertet.

## Wo der 95-%-Test anschliesst

Der folgende Nachweis behandelt das ursprüngliche PPO und die drei Fortsetzungen mit unterschiedlichen Gewichten für Ausschuss. Für das spätere Hybridmodell gibt es einen [eigenen Trainingsnachweis und Vergleich](Serviceziel.md). Die 13 % im ersten Materialversuch und die 7 % im Serviceversuch beziehen sich auf unterschiedliche Modelle. Im zweiten Versuch ist Regel 95 jährlich CHF 709 günstiger als das Hybridmodell und spart 3’414 Schachteln.

## Worum geht es in der Fabrik?

Eine Fabrik braucht bedruckte Schachteln, um ihre Produkte auszuliefern. Die Druckerei braucht drei bis fünf Wochen. Wer heute bestellt, kennt den genauen Bedarf bei Ankunft noch nicht. Eine Schätzung aus einem Planungssystem wie OMP hilft, kann aber danebenliegen.

- Zu wenig Schachteln bedeuten, dass Aufträge warten müssen.
- Zu viele Schachteln kosten Lagerplatz. Wechselt der Aufdruck, wird der alte Bestand im Modell unbrauchbar. Diesen Verlust nennen wir **Ausschuss**.
- Eine einfache Regel rechnet aus dem erwarteten Verbrauch und einer Reserve eine Bestellmenge aus. Der lernende Agent übt die Entscheidung über viele Wochen. Er kann in Schritten von 10’000 zwischen 0 und 60’000 Stück wählen.

Beim Üben bekommt der Agent für teure Bestellungen, Lagerung, Rückstände und Ausschuss Minuspunkte. Auch die Folgen späterer Wochen zählen. So lernt er eine Bestellstrategie. Der Forecast bleibt eine Eingabe. Wie gut er ist, misst man gesondert, indem man die alte Schätzung mit dem späteren Bedarf vergleicht.

## Was lässt sich in einer Prüfung live zeigen?

Das **kleine Prüfprogramm** enthält die benötigten Python-Dateien, Gewichte und Daten. ZIP entpacken. Im Ordner mit `requirements.txt` ein Terminal öffnen. Im vollständigen Git-Repository ist das der Unterordner `projekt`. Nur Modelldateien aus vertrauenswürdiger Quelle laden.

Mit Python 3.12 auf Linux oder Windows in einer neuen virtuellen Umgebung installieren. Die zweite Zeile unter Windows PowerShell durch `.\.venv\Scripts\Activate.ps1` ersetzen.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install torch==2.9.1 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
python trainingsnachweis.py --kurz
```

**Was passiert dabei?** Das Programm prüft die vorhandenen Protokolle und trainiert zusätzlich ein neu initialisiertes Netz in einem temporären Ordner. Es vergleicht den Start und die ersten 2’080 simulierten Wochen mit den archivierten Gewichten. Bei der Prüfung in der hier verwendeten Umgebung lautete das [Ergebnis](../projekt/fortsetzung/kurztest.txt)

```text
0 Wochen, 0 Adam-Schritte. Alle Gewichte bitgleich mit stand_000000.zip.
2080 Wochen, 25 Adam-Schritte. Alle Gewichte bitgleich mit stand_002080.zip.
```

Eine Demonstration in 30 Sekunden nach der Installation beginnt mit dem Kurztest. Anschliessend in der Präsentation **T** drücken und zweimal klicken. Am selben Lagerzustand erhält die Bestellung von 60’000 Stück zuerst 14.27 %, dann 34.75 % und schliesslich 98.42 % Wahrscheinlichkeit. Das zeigt ein verändertes Entscheidungsverhalten. Zur Beurteilung des Nutzens braucht es zusätzlich die Auswertung ganzer Jahre.

## Was wurde nachgerechnet?

Die vollständige Wiederholung startete bei zufällig initialisierten Gewichten mit festem Zufallsstart 742. Aus den neu gelernten Gewichten des besten Basisstands wurden alle drei Fortsetzungen gerechnet. Für **14 Ausgangsstände und 33 zusätzliche Stände** ergab der Vergleich genau dieselben Gewichte. Die [Rohmeldungen](../projekt/fortsetzung/wiederholung.txt) enthalten zehn Prüfungen im ersten Lauf und pro Fortsetzung einen Startwert sowie elf neue Prüfungen. Die Reihenfolge der Ausgaben kann bei parallelen Läufen wechseln.

| Stand | Simulierte Wochen | Adam-Schritte | Gegenüber dem Bezug veränderte Parameter | Beginn der SHA-256-Prüfsumme |
|---|---:|---:|---:|---|
| Zufällig initialisiert | 0 | 0 | – | ec022c52a223 |
| Bisheriges PPO | 468’000 | 5’625 | 10’760 von 10’888 gegenüber Start | 52603664618d |
| PPO Kosten | 1’040’000 | 12’500 | 10’760 von 10’888 gegenüber bisher | 9da5f8df27ad |
| PPO Material | 624’000 | 7’500 | 10’760 von 10’888 gegenüber bisher | efa4a9c7b6fd |

Eine simulierte Woche ist eine Bestellentscheidung. Ein Adam-Schritt korrigiert die Gewichte anhand vieler Entscheidungen. Für PPO sammeln 20 Umgebungen je 104 Schritte. Diese 2’080 Beispiele werden in fünf Gruppen zu je 416 aufgeteilt. Fünf Durchgänge ergeben 25 Adam-Schritte. Die Zähler stammen aus den gespeicherten Optimiererzuständen. Die Prüfsumme umfasst die sortierten Netzparameter mit Namen, Form und Datentyp. Zeitstempel in ZIP-Dateien bleiben aussen vor.

- [Prüfcode](../projekt/trainingsnachweis.py), [erste 14 Netzstände](../projekt/trainingsstaende/), [33 Prüfsummen](../projekt/fortsetzung/gewichte.json), [vollständiger Vergleich](../projekt/fortsetzung/nachweis.txt)
- [Referenzmodell](../projekt/models/receipt_ppo_B_250_742.zip), [Kostenmodell](../projekt/fortsetzung/Kosten.zip), [Materialmodell](../projekt/fortsetzung/Material.zip)
- [Erste 10’000 Trainingsjahre](../projekt/results/receipt_ppo_B_250_742_train.csv), [erste Auswahl](../projekt/results/receipt_ppo_B_250_742_valid.csv), [33’000 weitere Episoden](../projekt/fortsetzung/training.csv.gz), [Validierung](../projekt/fortsetzung/validierung.csv), [Auswahl](../projekt/fortsetzung/auswahl.json)

Die Wiederholung belegt, dass der veröffentlichte Lernweg diese Gewichte erzeugt. Sie ist keine externe Beglaubigung, wer den Code geschrieben hat. Die Ergebnisse gelten für denselben Zufallsstart unter Python 3.12.14, PyTorch 2.9.1 CPU, Gymnasium 1.2.3 und Stable-Baselines3 2.7.1 auf Linux. Andere Prozessoren oder Bibliotheksversionen können zu abweichenden Bits und mit der Zeit zu anderen Entscheidungen führen.

## So lässt sich alles wiederholen

Jeder neue Trainingslauf braucht einen frischen Zielordner. Die drei Schritte starten im selben Ordner wie der Kurztest. Die erste Zeile trainiert den gesamten PPO-Referenzlauf und alle drei Fortsetzungen ab Anfang. Die zweite wertet die neuen Dateien aus. Die dritte prüft die publizierten Auswertungen aus den mitgelieferten Modellen.

```bash
python trainingsnachweis.py --neu lokal/wiederholung
python materialtest.py --quelle lokal/wiederholung --ziel lokal/neuer-test
python materialtest.py
```

Wer nur die drei Fortsetzungen rechnen will, kann `python weiterlernen.py lokal/fortlauf` und danach `python materialtest.py --quelle lokal/fortlauf --ziel lokal/vergleich` ausführen. Das Programm überschreibt keine publizierten Ergebnisse. Die separate Prüfung der Wiederholung ist mit `python trainingsnachweis.py --lauf lokal/wiederholung` möglich.

## Was wurde für das Weitertraining geändert?

1. **Erster Vergleich.** Die Studie vergleicht auch den Lernalgorithmus A2C mit PPO und drei einfachen Regeln. Die Folien 8 bis 10 verwenden 500 gemeinsame Testjahre. Für den Nachweis wird der PPO-Lauf mit Startwert 742 wiederholt. Die Auswahl auf 40 Validierungsjahren ergibt den Stand bei 468’000 von 520’000 Schritten.
2. **Drei Fortsetzungen.** Gleiche gelernte Gewichte und gleicher Optimierer zu Beginn. Jede Variante trainiert weitere 572’000 Wochen mit den Jahresnummern 10’000 bis 20’999, Lernrate 0.00035 und Zufallsstart 8742. Insgesamt 1’716’000 zusätzliche Entscheidungen über alle Varianten. Das sind 11’000 verschiedene Übungsjahre, die jede Variante sieht.
3. **Lernziel.** Die Belohnung ist der negative Wert aus regulären Kosten plus Zusatzgewicht mal Ausschuss in Tausend Stück, geteilt durch 10’000. Das Zusatzgewicht beträgt 0, 180 oder 600. Ein höherer Wert macht Abfall beim Üben schmerzhafter. Die offizielle Kostenrechnung bleibt für alle gleich. Sie umfasst CHF 800 pro Bestellung, 15 je 1’000 gelagerte, 250 je 1’000 rückständige und 60 je 1’000 entsorgte Stück. Lager- und Rückstandskosten fallen wöchentlich an.
4. **Modellwahl.** Auf den 250 getrennten Jahren ab 7’000’000 wird alle 52’000 Schritte geprüft. Von elf neuen Ständen ohne Zusatzgewicht gewinnt der mit tiefsten Kosten. Unter den 22 mit Zusatzgewicht gewinnt der mit niedrigstem Ausschuss bei mindestens 90 % Wochen-OTIF und höchstens 5 % Mehrkosten zum bisherigen PPO. Das sind Lernprojekt-Annahmen. Gewählt wird bei Zusatzgewicht 600 der Zwischenstand 624’000. Die letzte Trainingswoche ist kein automatisches Auswahlkriterium.
5. **Nachtest.** Die sechs Verfahren sehen dieselben 1’000 bisher ungenutzten Szenarien ab 8’000’000, jeweils zwölf Wochen Vorlauf und 52 Messwochen. Die Modellwahl ist dann abgeschlossen. Der Nachtest steht für sich. Vergleiche erfolgen innerhalb derselben Testreihe. Der Zusatzversuch deckt nur einen gemeinsamen Start ab, die drei Fortsetzungen sind keine unabhängigen Trainingsstarts.

## Wie viel Material spart das Modell im ersten Nachtest?

Mittel je Artikel und simuliertem Jahr. Bestand bezeichnet die durchschnittlich gelagerte Stückzahl. Lieferfähigkeit ist hier der Anteil der Bedarfswochen mit vollständiger und sofortiger Lieferung.

| Verfahren | Kosten in CHF | Ausschuss in Stück | Bestand in Stück | Lieferfähigkeit |
|---|---:|---:|---:|---:|
| Feste Regel | 80’468 | **41’724** | 42’677 | 88.93 % |
| Prognoseregel | **65’495** | 51’494 | 44’897 | 92.92 % |
| Mit Reserve | 68’716 | 60’354 | 55’702 | **96.71 %** |
| PPO bisher | 66’663 | 50’553 | 44’383 | 92.39 % |
| PPO Kosten | 66’277 | 46’909 | 42’297 | 91.94 % |
| PPO Material | 68’297 | 43’992 | **38’080** | 90.27 % |

Differenzen aus ungerundeten Jahreswerten gegenüber dem bisherigen PPO. In Klammern stehen die 95-%-Intervalle aus 10’000 gemeinsamen Ziehungen der Jahrespaare.

| Modell | Ausschuss in Stück | Kosten in CHF | Lieferfähigkeit in Prozentpunkten |
|---|---:|---:|---:|
| Kosten | −3’644 (−5’073 bis −2’196) | −386 (−955 bis +165) | −0.44 (−0.67 bis −0.21) |
| Material | −6’561 (−8’052 bis −5’108) | +1’634 (+1’021 bis +2’248) | −2.12 (−2.38 bis −1.86) |

Beim Kostenmodell sinkt der Ausschuss um 7.2 %, der Kostenvorteil ist statistisch unsicher. Das Materialmodell reduziert den Ausschuss um 13.0 % und den Bestand um 14.2 %. Es bestellt im Mittel 21.93 statt 18.64 Mal pro Jahr. Zusätzliche Bestellungen und Rückstände kosten mehr, als Lagerung und Entsorgung einsparen. Die Intervalle erfassen die Schwankungen der Testjahre für die gewählten Modelle. Weitere Trainingsstarts und ein Praxistest wären nötig, um diese Ergebnisse zu verallgemeinern.

[Auswertung](../projekt/materialtest.py) · [Jahreswerte](../projekt/fortsetzung/jahre.csv) · [Mittelwerte](../projekt/fortsetzung/ergebnis.csv) · [Alle Intervalle](../projekt/fortsetzung/differenzen.csv)

## Was zeigt die Animation?

**L** in der Präsentation zeigt Testjahr 392, Messwoche 45. Beide Varianten liefern 8’558 Schachteln an die Produktion. Bei einem Druckwechsel bleiben 64’998 und 44’998 Stück mit altem Aufdruck übrig. Die Differenz von 20’000 ergibt sich aus den früheren Bestellentscheidungen. Paletten und Fahrzeuge sind symbolisch. Die Mengen kommen aus dem Test und sind einzeln auf ganze Stück gerundet.

Bei 531 von 974 Wechseln verursacht PPO Material weniger Ausschuss, bei 241 mehr und bei 202 denselben. Das [interaktive Lager](../projekt/Lager.html) bietet 15 Fälle. Die ersten drei wurden nach dem Test zu Lehrzwecken möglichst nahe am mittleren Wert (Median) der jeweiligen Gruppe gewählt. Bei den beiden ungleichen Beispielen bleibt auf beiden Seiten Material übrig. Es folgen die ersten zwölf chronologischen Wechsel. Die Auswahl der Beispiele beeinflusst weder das Modell noch die Gesamtzahlen.

[Alle Druckwechsel](../projekt/fortsetzung/wechsel.csv) · [Animationsdaten](../projekt/fortsetzung/lager.json) · [Quellcode der Lageransicht](../projekt/lager/) · [Vorlesungsbezug](Vorlesungsbezug.md)

Im Unternehmen wären der nächste Schritt ein Vergleich historischer Prognosen mit dem späteren Bedarf und ein Parallelbetrieb mit menschlicher Freigabe. Alle hier verwendeten Daten sind synthetisch. Es gibt keine Verbindung zum OMP-System, keine automatischen Bestellungen und keinen Beleg für reale Einsparungen bei Roche.
