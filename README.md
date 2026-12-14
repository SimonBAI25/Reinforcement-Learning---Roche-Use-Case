# Packmittelplanung mit Reinforcement Learning

Wie viel bedrucktes Verpackungsmaterial soll die Disposition heute bestellen, wenn die Lieferung erst in drei bis fünf Wochen eintrifft und das Druckbild wechseln kann?

In 500 simulierten Jahren kostet die dynamische Prognoseregel im Mittel am wenigsten. Die auf Verfügbarkeit ausgelegte Variante erfüllt mehr Bedarfswochen vollständig. PPO und A2C liefern eine lernende Vergleichsbasis. Die Daten sind **vollständig synthetisch**. Der Anwendungsfall orientiert sich an der Packmittelplanung in Kaiseraugst. Die Referenzregel bildet keine reale SAP-Konfiguration ab. Dies ist ein unabhängiges Studienprojekt.

[![Bestellen im Blindflug? Fiktives 3D-Lager](dokumentation/bilder/titel.png)](vortrag/Vortrag_8min.mp4)

## Abgabe

| Für wen | Einstieg |
|:--|:--|
| Fachliche Beurteilung | [Studienbericht als PDF](dokumentation/Studienbericht.pdf) · [Word-Fassung](dokumentation/Studienbericht.docx) |
| Video | [Achtminütige Bildspur mit zwei Lageranimationen](vortrag/Vortrag_8min.mp4) · ohne Ton für die eigene Moderation |
| Präsentation | [14 Folien und vier Anhangseiten](vortrag/Folien.pdf) · [Animierter Vortrag für acht Minuten](vortrag/Vortrag.html) · [Bedienung](vortrag/) |
| Interaktiver Vergleich | [Offline-Simulation](projekt/Simulation.html) · [Abschlussdaten](projekt/vergleich/) |
| Technische Prüfung | [Testablauf](ANLEITUNG.md) · [Versuchsplan](projekt/README.md) · [Blender-Szenen](medien/) |

GitHub zeigt PDFs direkt an. Für die beiden HTML-Dateien die Datei herunterladen und im Browser öffnen. Beide enthalten ihre Daten und funktionieren offline.

## In zwei Minuten ausprobieren

1. [Repository herunterladen](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/archive/refs/heads/main.zip) und entpacken oder den Git-Befehl unten verwenden.
2. [Simulation](projekt/Simulation.html) lokal im Browser öffnen. Die HTML-Datei enthält alle Daten. In «Abgabe · PPO und A2C» mit **Start** durch ein Jahr gehen. Die Tabelle unten vergleicht 500 Jahre. Die Animation zeigt die ersten 100 davon.
3. Für den Druckwechsel «Platz bei Wareneingang», Testjahr 50 und Woche 33 wählen. Die Spalte «Ausschuss» zeigt, wie viel die verschiedenen Regeln am Stichtag abschreiben. Das Beispiel stammt aus dem früheren Stresstest.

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

[Alle Modellstarts](projekt/vergleich/ergebnis.csv) · [Gepaarte Differenzen](projekt/vergleich/differenzen.csv) · [Prognosequalität](projekt/vergleich/prognose.csv) · [Prüfprotokoll](projekt/Pruefprotokoll.txt)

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

Für die erneute Auswertung reichen nach der Installation zwei Befehle im Ordner `projekt`.

```bash
python actor_critic.py --reuse
python dashboard.py
```

Diese Befehle schreiben die Vergleichsdateien und die lokale Simulation neu. Die älteren Studienstände in [dokumentation/archiv](dokumentation/archiv/) nutzen andere Testpfade. Ihre Kennzahlen sind getrennt zu interpretieren.

## Umgang mit Daten

Das öffentliche Repository enthält Modellannahmen, synthetische Zeitreihen und leere Vorlagen. Vertrauliche Bedarfe, Prognosen, Preise oder Produktionsdaten gehören ausschliesslich in eine freigegebene lokale Umgebung ausserhalb des Git-Ordners. Die Simulation löst keine Bestellungen aus.
