# Packmittelplanung mit Reinforcement Learning

Mit diesem Projekt wollte ich die Konzepte des Reinforcement Learning (RL) an einer konkreten Bestellentscheidung verstehen. Gleichzeitig wollte ich herausfinden, wie ein Unternehmen RL in der Packmittelplanung einsetzen könnte und wann sich der Aufwand lohnt.

## Erreicht PPO die angestrebten 95 % Lieferfähigkeit?

Das neu trainierte **Hybridmodell** passt die Reserve einer Prognoseregel an. Im Mittel über 1’000 neue simulierte Jahre deckt es 95.33 % der Bedarfswochen vollständig. Eine separat abgestimmte Regel kommt auf 95.29 % und spart gegenüber dem Hybridmodell CHF 709 sowie 3’414 Schachteln Ausschuss pro Jahr. Für den ersten betrieblichen Test empfiehlt sich die einfache Regel. Das Ziel gilt im Durchschnitt. Das Hybridmodell erreicht es in 605 von 1’000 Jahren.

**[Bestellvorschlag interaktiv prüfen · HTML herunterladen](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.7.0/projekt/Bestellvorschlag.html)** · [Versuchsplan, Resultate und Reproduktion](dokumentation/Serviceziel.md) · [Wiederholung des ausgewählten Laufs](projekt/ziel95/wiederholung.txt)

Nach dem Download die Datei im Browser öffnen. «Nächste Abweichung» zeigt in Testjahr 1, Woche 5, wie die Anpassung der Reserve aus einer Bestellmenge von null einen Vorschlag über 50’000 Schachteln macht. Die Auswertung enthält keine Betriebsdaten und löst keine Bestellungen aus.

## Präsentation und Abgabe

**[Präsentation zum Weiterklicken als HTML herunterladen](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.7.0/vortrag/Praesentation.html)** · [Bedienung](vortrag/README.md)

**[Präsentation, Skript und Bericht als ZIP](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.7.0/vortrag/Klickpraesentation.zip)** · [Sprechtext für acht Minuten](vortrag/Sprechskript.md) · [Trainingsdaten der Demo](projekt/vergleich/trainingsdemo.json)

**[Einfach erklärt · zwei Seiten](dokumentation/Trainingsnachweis.pdf)** · [Trainingsnachweis und Ergebnisse](dokumentation/Weitertraining.md) · [Kleines Trainingspaket als ZIP](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.7.0/dokumentation/Trainingspaket.zip)

**[Interaktives Lager herunterladen](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.7.0/projekt/Lager.html)** · Je zwei von sechs Verfahren und 15 Druckwechseln vergleichen. In der Präsentation führt **Z** zum Serviceziel auf Folie 13b und **L** direkt zum Lager. Zweimal weiterklicken, um Verbrauch und Druckwechsel zu sehen.

Nach dem Download die HTML-Datei im Browser öffnen. Mit **T** direkt zu Folie 6b springen. Zwei Klicks zeigen, wie sich die Bestellentscheidung in derselben Lagersituation nach 52’000 und 468’000 PPO-Schritten verändert. Die Datei funktioniert offline.

**[Alle Dokumente, Videos und Links](DOWNLOADS.md)** · **[Früheres Teams-Paket mit Film](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/vortrag/Teams-Paket.zip)** · [Gesamtprojekt als ZIP](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/archive/refs/tags/v4.7.0.zip)

**[Management Summary lesen](MANAGEMENT_SUMMARY.md)** · [Einseitiges PDF](dokumentation/Management_Summary.pdf) · [Prozessfilm laden](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/vortrag/Bestellprozess.mp4) · [Vorlesung und Code](dokumentation/Vorlesungsbezug.md)

## Wie lassen sich Basislauf und Weitertraining prüfen?

Der Agent übt in einer simulierten Fabrik, wie viele bedruckte Schachteln er wöchentlich bestellen soll. In PyTorch wurden die Gewichte des PPO-Netzes tatsächlich verändert. Beim erneuten Training mit denselben Zufallszahlen stimmten die Gewichte an allen 47 gespeicherten oder per Prüfsumme erfassten Ständen bitgenau überein. [Protokoll](projekt/fortsetzung/nachweis.txt) · [Reproduktion](dokumentation/Weitertraining.md)

Nach der Installation trainiert `python projekt/trainingsnachweis.py --kurz` den ersten Abschnitt in 20 Gymnasium-Umgebungen neu. Der Kurztest vergleicht alle 10’888 Parameter vor und nach 25 Optimierungsschritten. Die Präsentation spielt ausgewählte Zwischenstände ab.

## Vorversuch zum Ausschuss auf einer separaten Stichprobe

Drei Varianten üben je 572’000 Wochen ab dem bisherigen PPO-Modell. Im [Nachtest](dokumentation/Weitertraining.md) reduziert die Materialvariante den Ausschuss gegenüber diesem Modell um 13.0 % und den mittleren Bestand um 14.2 %. Die jährlichen Modellkosten steigen um CHF 1’634. Die Lieferfähigkeit sinkt um 2.12 Prozentpunkte. Die einfache Prognoseregel bleibt am günstigsten. Die festen Regeln und Modelle sind keine Abbildung einer realen Roche-Bestellpraxis.

## Was ich an einer Bestellung gelernt habe

Die Druckerei liefert erst nach drei bis fünf Wochen. Im [Beispiel](projekt/vergleich/lernbeispiel.csv) kosten 40’000 und 60’000 Schachteln in der ersten Woche gleich viel. Erst bei der Lieferung unterscheiden sich die Bestände. An diesem Fall lässt sich nachvollziehen, wie der Agent den heutigen Aufwand und die späteren Folgen einer Bestellung berücksichtigt.

## Wann sich RL im Unternehmen lohnt

Ein Agent könnte der Disposition wöchentlich eine Bestellmenge vorschlagen. Vor einem Einsatz sollte das Unternehmen seine Vorschläge mit der bisherigen Praxis und einer einfachen Prognoseregel vergleichen. Entscheidend ist, ob sich bei ausreichender Lieferfähigkeit Kosten oder Ausschuss so weit senken lassen, dass sich der Betrieb des Modells lohnt.

In 500 simulierten Jahren kostet die dynamische Prognoseregel im Mittel am wenigsten. Die auf Verfügbarkeit ausgelegte Variante erfüllt mehr Bedarfswochen vollständig. PPO kostet gegenüber der festen Regel CHF 15’972 weniger, verursacht aber 6’657 zusätzliche Schachteln Ausschuss pro Jahr. Der Besteller nutzt unter anderem die Bedarfsplanung aus OMP. Der Prototyp trennt die Messung der Prognosegüte von der Wahl der Bestellmenge. Die Daten sind **vollständig synthetisch**. Der Anwendungsfall orientiert sich an der Packmittelplanung in Kaiseraugst. Die Referenzregel bildet keine reale SAP-Konfiguration ab. Dies ist ein unabhängiges Studienprojekt.

[![24 Sekunden aus dem Vortrag über Packmittelplanung](vortrag/Vorschau.webp)](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/vortrag/Vortrag_8min.mp4)

[Vorschau als MP4 · 24 Sekunden](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/vortrag/Vorschau.mp4) · [Zeitgesteuerte Fassung](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/vortrag/Vortrag.html) · [PDF-Folien](vortrag/Folien.pdf)

## Abgabe

| Für wen | Einstieg |
|:--|:--|
| Fachliche Beurteilung | [Studienbericht als PDF](dokumentation/Studienbericht.pdf) · [Word-Fassung](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/dokumentation/Studienbericht.docx) |
| Entscheidung | [Management Summary](MANAGEMENT_SUMMARY.md) · [PDF](dokumentation/Management_Summary.pdf) · [Word](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/dokumentation/Management_Summary.docx) |
| Praxisfall | [44 Sekunden vom Bedarf aus OMP zur Entscheidung](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/vortrag/Bestellprozess.mp4) · [Transfer aus acht Vorlesungswochen](dokumentation/Vorlesungsbezug.md) |
| Frühere Filmfassung | [Achtminütiger Vortrag mit Lagerfilmen und animierten Diagrammen](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/vortrag/Vortrag_8min.mp4) · ohne Ton für die eigene Moderation |
| Teams-Aufnahme | [Skript mit Zeitmarken und Anleitung](vortrag/Sprechskript.md) · [PDF](vortrag/Sprechskript.pdf) · [Word](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/vortrag/Sprechskript.docx) |
| Präsentation | [Manuell mit Animationen](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.7.0/vortrag/Praesentation.html) · [PDF mit Trainingsdemo](vortrag/Folien.pdf) · [Vortrag mit Zeitsteuerung](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/vortrag/Vortrag.html) · [Bedienung](vortrag/) |
| Interaktiver Vergleich | [Offline-Simulation](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/projekt/Simulation.html) · [Abschlussdaten](projekt/vergleich/) |
| Technische Prüfung | [Testablauf](ANLEITUNG.md) · [Versuchsplan](projekt/README.md) · [3D-Szenen](medien/) |

GitHub zeigt PDFs direkt an. Die HTML-Dateien herunterladen und im Browser öffnen. Sie enthalten ihre Daten und funktionieren offline.

## In zwei Minuten ausprobieren

1. [Repository herunterladen](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/archive/refs/heads/main.zip) und entpacken oder den Git-Befehl unten verwenden.
2. [Simulation](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/projekt/Simulation.html) lokal im Browser öffnen. Die HTML-Datei enthält alle Daten. Im Abschnitt «Wie bewertet der Critic diese Woche?» die erste Bestellung aus dem Vortrag nachrechnen. In «Abgabe · PPO und A2C» mit **Start** durch ein Jahr gehen. Die Tabelle unten vergleicht 500 Jahre. Die Animation zeigt die ersten 100 davon.
3. Über den Lagervergleich das neue Beispiel in Testjahr 392, Woche 45 nachspielen. Der Knopf «1’000 Jahre» führt zum Nachtest.
4. Für den früheren Druckwechsel «Platz bei Wareneingang», Testjahr 50 und Woche 33 wählen. Die Spalte «Ausschuss» zeigt, wie viel die verschiedenen Regeln am Stichtag abschreiben. Das Beispiel stammt aus dem früheren Stresstest.

## Was der Algorithmus lernt

Die Prognose ist eine Eingabe. WAPE und Bias beschreiben, wie gross und in welche Richtung die Planwerte vom Bedarf abweichen. Der Agent lernt aus Bestell-, Lager-, Rückstands- und Ausschusskosten. Das [Lernbeispiel](projekt/lernbeispiel.py) liest die Aktionswahrscheinlichkeiten und Wertschätzungen aus dem eingefrorenen PPO-Netz aus. Die [erste Testwoche](projekt/vergleich/lernbeispiel.csv) ist auf Seite 5 des Berichts und in den Folien 5 und 6 erläutert.

## Ergebnis des Abschlussvergleichs

Die Lagergrenze greift bei Anlieferung. Je Jahr vergehen zwölf Vorlaufwochen, danach zählen 52 Messwochen. Die Modelle mit Startwert 742 waren vor dem Test als Referenz festgelegt.

| Bestellverfahren | CHF pro Jahr | Wochen-OTIF | Rückstandswochen | Mittlerer Bestand in Tsd. |
|:--|--:|--:|--:|--:|
| Dynamische Prognoseregel | 65’347 | 92.70 % | 3.67 | 44.66 |
| PPO | 65’833 | 92.38 % | 3.83 | 43.95 |
| A2C | 66’297 | 92.66 % | 3.69 | 45.51 |
| Prognose mit Serviceziel | 68’096 | 96.78 % | 1.61 | 55.14 |
| Statische Regel | 81’804 | 88.32 % | 5.91 | 42.00 |

Wochen-OTIF bezeichnet den mittleren Anteil vollständig und sofort gedeckter Bedarfswochen. Der Kostenvorsprung der Prognoseregel gegenüber PPO beträgt CHF 486. Das gepaarte 95-%-Intervall reicht von −249 bis +1’228 CHF für PPO abzüglich Prognoseregel. Ein Kostenvorteil von RL ist damit in diesem Versuch nicht belegt.

[Kosten und Ausschuss](projekt/vergleich/kosten_und_ausschuss.csv) · [Alle Modellstarts](projekt/vergleich/ergebnis.csv) · [Gepaarte Differenzen](projekt/vergleich/differenzen.csv) · [Prognosequalität](projekt/vergleich/prognose.csv) · [Prüfprotokoll](projekt/Pruefprotokoll.txt)

<details>
<summary>Wie entsteht Ausschuss bei einem Druckwechsel?</summary>

![Bestand vor dem Druckwechsel im ausgewählten Testjahr](dokumentation/bilder/wechsel.png)

Dieses Beispiel illustriert den Zielkonflikt. Beim Wechsel vermeidet die Prognoseregel die Entsorgung, hat aber 751 Stück Rückstand. PPO verschrottet 9’249 Stück und die statische Regel 39’249 Stück. Schon die vorherigen Lieferungen unterscheiden sich. Eine einzelne Woche belegt keinen allgemeinen Vorteil des Lernverfahrens.

</details>

## Installation und Prüfung

Getestet mit Python 3.12 auf Linux und CPU. Der Befehl für PyTorch verwendet das CPU-Paket für Linux und Windows. Unter macOS kann die separate PyTorch-Zeile entfallen.

```bash
git clone https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case.git
cd Reinforcement-Learning---Roche-Use-Case
python -m venv .venv
source .venv/bin/activate
python -m pip install torch==2.9.1 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r projekt/requirements.txt
python pruefen.py
```

Unter Windows PowerShell aktiviert `.\.venv\Scripts\Activate.ps1` die Umgebung. Die Prüfung läuft mit den mitgelieferten Modellen ohne erneutes Training. Nur vertrauenswürdige Modelldateien laden.

## Weg durch den Code

| Frage | Einstieg |
|:--|:--|
| Wie entstehen Bedarf, Prognosen und Lieferzeiten? | [Gymnasium-Umgebung](projekt/inventory.py) |
| Wie bestellen die Vergleichsregeln? | [Statische und dynamische Regel](projekt/baselines.py) |
| Wie lernen die Agenten? | [PPO](projekt/train.py) · [A2C und Abschlussvergleich](projekt/actor_critic.py) |
| Wie robust sind die Ergebnisse? | [Stresstests](projekt/review.py) · [Serviceauswahl](projekt/servicecheck.py) |
| Welche Aktion bevorzugt der Agent? | [PPO-Verteilung](projekt/ppo_einblick.py) · [Vorschau bauen](projekt/dashboard.py) |
| Wie reproduziere ich die Rechnungen? | [Anleitung und Versuchsplan](projekt/README.md) |
| Was wäre für einen Praxistest nötig? | [Lokale Datenprüfung](projekt/datencheck.py) · [Leere Datenvorlagen](projekt/vorlagen/) |

Für die erneute Auswertung reichen nach der Installation drei Befehle im Ordner `projekt`.

```bash
python actor_critic.py --reuse
python lernbeispiel.py
python dashboard.py
```

Diese Befehle schreiben die Vergleichsdateien und die lokale Simulation neu. Die älteren Studienstände in [dokumentation/archiv](dokumentation/archiv/) nutzen andere Testpfade. Ihre Kennzahlen sind getrennt zu interpretieren.

## Umgang mit Daten

Das öffentliche Repository enthält Modellannahmen, synthetische Zeitreihen und leere Vorlagen. Vertrauliche Bedarfe, Prognosen, Preise oder Produktionsdaten gehören ausschliesslich in eine freigegebene lokale Umgebung ausserhalb des Git-Ordners. Die Simulation löst keine Bestellungen aus.
