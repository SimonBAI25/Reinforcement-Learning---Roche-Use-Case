# Bestandssteuerung für ein länderspezifisches Packmittel

Studienprojekt Business AI · Reinforcement Learning · Anwendungsfall Roche PTM Kaiseraugst

**Ergebnis.** Auf denselben 100 simulierten Testjahren kostet die Forecast-Regel durchschnittlich CHF 74’116 pro Jahr. PPO erreicht CHF 76’251, die statische Regel CHF 81’184. Bei den Wochen mit Rückstand ist der Abstand gering. Für einen Pilotversuch lohnt sich daher zuerst die Prüfung der Prognoseregel und der Kapazitätsannahme. Die Zahlen beschreiben ein synthetisches Modell eines einzelnen Packmittels. Die verwendete SAP-Regel ist ein theoretischer Vergleich. Echte Standortdaten und lokale Systemeinstellungen sind nicht eingeflossen.

## Ohne Installation

- `Studienbericht.pdf` enthält die fünfseitige Auswertung auf Deutsch.
- `Studienbericht.html` läuft lokal im Browser. Die Detailtabelle auf Seite 2 wechselt zwischen 100 Jahren und 52 Wochen. Der Regler auf Seite 4 bewertet dieselben Bestellungen mit anderen Rückstandspreisen. Beide Funktionen laufen offline.
- `figures/` enthält Kostenstruktur, Trainingskurven und den Wochenverlauf als PNG und SVG für die Präsentation.
- `results/kpi.csv` enthält die Ergebnistabelle. CSV-Dateien verwenden Kommas als Trennzeichen und den Punkt als Dezimalzeichen.

## Projekt ausführen

In den entpackten Projektordner wechseln. Getestet unter Linux mit Python 3.12.14 und PyTorch 2.9.1+cpu. Die Skripte schreiben relative Pfade. Modelle nur aus vertrauenswürdiger Quelle laden.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install torch==2.9.1 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
python -m unittest -v
python audit.py
```

Unter Windows PowerShell aktiviert `./.venv/Scripts/Activate.ps1` die Umgebung. Unter macOS kann PyTorch direkt mit den übrigen Paketen über die requirements-Datei installiert werden.

Die folgenden Befehle verwenden die gespeicherten Modelle, berechnen alle Testpfade neu und erstellen die Diagramme. Die Berichte dokumentieren den abgegebenen Lauf und bleiben statisch. Ergebnisse in `results/` und `figures/` werden dabei ersetzt. Für eigene Experimente am besten mit einer Kopie arbeiten.

```bash
python evaluate.py --reuse
python charts.py
python audit.py
```

Zur vollständigen Reproduktion inklusive Training und erneuter Auswahl in einer Arbeitskopie ausführen. Die CPU-Läufe umfassen zusammen 2’080’000 Trainingsschritte. Das Training überschreibt gleichnamige Modell- und Protokolldateien. Rechenplattform und Bibliotheksversion können zu kleinen oder bei erneutem Training auch grösseren Abweichungen führen.

```bash
python train.py
python train.py --run B --stockout 100
python train.py --run B --stockout 500
python evaluate.py
python charts.py
python audit.py
```

Wer nur den Basisvergleich trainiert, kann nach `python train.py` den Befehl `python evaluate.py --base-only` verwenden. Die Zusatzmodelle sind dann für diesen Lauf entbehrlich. Modell- und Dateinamen im Auswertungsskript beziehen sich auf den Studienlauf mit Seed 742.

## 1 · Umgebung

`inventory.py` stellt `RocheInventoryEnv`, `Config` und `Scenario` bereit. Die Klasse folgt der Gymnasium-API. Ein Beispiel für eine Episode mit der Prognoseregel steht hier.

```python
from inventory import RocheInventoryEnv
from baselines import Forecast

env = RocheInventoryEnv()
obs, info = env.reset(seed=2_000_000)
rule = Forecast(service=.95, gap=40)
while True:
    obs, reward, done, truncated, info = env.step(rule(env))
    if done or truncated:
        break
print(round(info["cumulative_chf"], 2), info["service_level"])
```

Die Einheit ist 1’000 Stück. Ein Schritt umfasst eine Woche. Der Nettobestand verrechnet Restmengen mit offenen Rückständen. Beim Entscheid sind heutige Eingänge bereits eingebucht. Die Bestellung trifft frühestens in drei Wochen ein. Der Verbrauch kommt nach der Entscheidung. Offene Nachfrage verfällt nie. Physischer Lagerbestand und Rückstand sind der positive bzw. negative Teil des Saldos nach Verbrauch. Eine angekündigte Umstellung erfolgt nach vier Entscheidungen vor der nächsten Lieferung. Altbestand verfällt vollständig. Lagerkosten fallen in der letzten Nutzungswoche auch für anschliessend entsorgte Restmengen an. Die neue Version ist ab dem Stichtag für alle dann eintreffenden Mengen verfügbar. Diese Lieferantenannahme ist in der Praxis besonders zu prüfen.

Die Modellvorlage nennt 10 Dimensionen. Die Einzelkomponenten ergeben 1 + 5 + 4 + 1 = 11. Die Umsetzung ergänzt die aktuelle Prognose und drei abgeleitete Merkmale. Der Agent sieht keine künftigen Bedarfsschocks. Die offene Pipeline enthält Informationen über den Zeitpunkt des Nachschubs. Ein reiner Gesamtsaldo könnte Bestellungen mit unterschiedlicher Fälligkeit verwechseln und unnötiges Nachbestellen begünstigen. Ein Rückgang des Bullwhip-Effekts ist damit noch nicht empirisch nachgewiesen.

| Index | Beobachtung vor der Bestellung |
|---|---|
| 0 | Nettobestand nach Wareneingang |
| 1–5 | Bestätigte Eingänge in 1 bis 5 Wochen |
| 6–10 | Aktuelle bedingte Nachfrageerwartung und Vorschau für 1 bis 4 Wochen |
| 11 | Countdown in Wochen geteilt durch 4, null ohne Meldung |
| 12 | Bestandsposition (Nettobestand plus offene Mengen), um 115 zentriert |
| 13 | Position abzüglich der fünf sichtbaren Nachfrageerwartungen |
| 14 | Positiver Rest vor dem Wechsel nach Abzug der prognostizierten Nachfrage bis dahin |

Die Normalisierung nutzt für Mengen die monotone Funktion x / (Skala + |x|). Die Skalen stehen in `_observe`. Die letzte Pipeline-Komponente bleibt an den üblichen Entscheidungszeitpunkten null, weil fünf Wochen Lieferzeit nach einem Wochenschritt bereits vier Wochen Restzeit bedeuten. Der fünfte Platz bleibt als Buchungsslot verfügbar. Die Markov-Annahme gilt für den fortlaufenden synthetischen Prozess. Woche 52 ist ein Beobachtungsende (`truncated=True`). Es gibt keine Information zum Jahresende, keine erzwungene Liquidation und keinen Endwert. Endrückstände werden separat protokolliert.

**Exogene Pfade.** Für jede Bedarfswoche werden sechs unabhängige Gamma-Beiträge mit Skala 1 und Formen (0.60, 0.55, 0.60, 0.70, 0.80, 1.75) gezogen. Die Formen summieren sich auf 5. Der Bedarf ist die Summe mal 4/0.96, mit unabhängiger Wahrscheinlichkeit 4 % ist er null. Damit gelten E[D] = 20, SD[D] = 10 und CV = 0.5. Die erste Meldung vier Wochen voraus zeigt nur den ersten Beitrag. Bei jeder Revision wird ein weiterer Beitrag sichtbar. Unbekannte Teile gehen mit ihrem Mittelwert ein, der letzte Beitrag erst beim Verbrauch. Aufnahme und Auswertung über dieselben Wochen verursachen keinen Zugriff auf unbekannte Ist-Werte.

Die Lieferzeit wird auch bei Nullbestellungen je Woche vorab gezogen. Die Verteilung 3/4/5 mit 20/60/20 % ist die Verteilung vor dem Überholverbot. Als realisierte Lieferzeit gilt mindestens die grösste offene Restlaufzeit. Gleichzeitige Zugänge sind zulässig. Freie Wochen haben eine Ankündigungswahrscheinlichkeit von 2 %. Während der Vorwarnzeit gibt es keine weitere Meldung.

**Kosten und Kapazität.** Die Aktion ist ein Index 0 bis 6. Die Menge beträgt 10 mal Index, begrenzt auf ganze Lose im freien Raum unter der maximalen Bestandsposition 150. Platz wird für alle Zuläufe ohne erwarteten Verbrauch reserviert. Die konservative Regel verhindert selbst bei Nullverbrauch einen Überlauf. Sie schränkt die feste Sollmenge ein. `requested` dokumentiert den ursprünglichen Wunsch und `order` die Ausführung. Es gibt keine künstliche Strafzahlung für die Kürzung. Die vier CHF-Kosten sind 800 je ausgelöster Bestellung, 15 je Lager-, 250 je Rückstands- und 60 je verschrotteter Mengeneinheit. Der Reward ist minus Gesamtkosten geteilt durch 1’000.

## 2 · Vergleichsregeln

`baselines.py` verwendet ausschliesslich zur Entscheidung verfügbare Grössen. Beide Regeln erhalten dieselbe Mengenbegrenzung wie PPO.

- Die SAP-ähnliche (s, Q)-Regel hat s = 20 × 4 + 1.64485 × √(4 × 10² + 20² × 0.4) ≈ 118.924. Bei Position ≤ s fordert sie Q an. Aus sechs Losen von 10 bis 60 gewann Q = 60 auf der Validierung.
- Die (sₜ, Sₜ)-Regel summiert für jede mögliche Lieferzeit L die Prognosen von heute bis L−1. Bei bedingtem Mittelwert f und noch unbekannter Gamma-Form k ist die Varianz pro Woche (16k + 0.04f²)/0.96. Das Gesetz der totalen Varianz berücksichtigt auch die Streuung der Lieferzeiten. Die Schwelle sₜ entspricht dem Erwartungswert des Lieferzeitbedarfs plus z × Standardabweichung plus erwartetem Altbestand. Das Auffüllziel Sₜ liegt um eine feste Spanne höher. Bei Position ≤ sₜ wird auf das nächste Zehnerlos aufgerundet. Aus sechs Quantilen und sechs Spannen gewann das 95-%-Quantil mit Spanne 40.
- Die erwartete Verschrottung ist eine Näherung mit Punktprognosen für den Bedarf und allen bereits zugesagten Eingängen vor dem Wechsel. Sie wird ohne aktive Meldung auf null gesetzt.

## 3 · Training und Auswahl

`train.py` trainiert PPO aus Stable-Baselines3. Je Lauf durchlaufen 20 Umgebungen mit je 104 Schritten pro Rollout genau 10’000 abgeschlossene Jahre. Zwei Netze mit je 2 × 64 Neuronen und Tanh liefern Aktionswahrscheinlichkeiten und Wertschätzung. γ = 0.99, GAE λ = 0.95, Clip = 0.2, Entropiekoeffizient = 0.005, fünf Epochen, Mini-Batch = 416. Für das Optimierungsverfahren wird der Reward zusätzlich mit 0.1 multipliziert. Die CSV-Trainingskurven verwenden stets den unmodifizierten Gym-Reward.

| Teilmenge | Szenario-Seeds | Zweck |
|---|---|---|
| Training | 0–9’999 | PPO-Updates je Lauf |
| Validierung | 1’000’000–1’000’039 | 42 Regelvarianten und Modellwahl für PPO |
| Test | 2’000’000–2’000’099 | Identische exogene Wochenpfade für alle Regeln |

Die Lernraten der Basisläufe A und B sind 0.0003 und 0.001. Alle 52’000 Schritte zählt der Mittelwert der CHF-Kosten auf der Validierung. Der beste Prüfpunkt pro Lauf liegt in `models/`. Das gewählte Basismodell ist `ppo_B_250_742.zip` nach 364’000 Schritten. Die beiden Zusatzmodelle verwenden B und geänderte Rückstandspreise. Die Auswahl erfolgt getrennt je Kostenannahme. Mit einem Modell-Seed ist die Trainingsstreuung nicht quantifiziert.

## 4 · Auswertung und Interpretation

`evaluate.py` vergleicht deterministische Aktionen, prüft die Gleichheit der exogenen Pfade und berechnet gepaarte 95-%-Perzentilintervalle mit 10’000 Wiederholungen auf Ebene ganzer Jahre. Sie erfassen die Zufälligkeit der Testjahre bei festem Modell. Das Beispiel ist der erste Test-Seed mit genau einem Wechsel in Woche 12 bis 40 und keinem weiteren im Jahr. Es gibt zwei verschiedene Tests zum Informationswert der Ankündigung. Einmal wird nur die Entscheidung im selben Zustand erneut berechnet. Im zweiten Versuch wird bei jedem Schritt eines ganzen Jahres die Meldung ausgeblendet, wodurch sich auch spätere Bestände ändern können. Das Ausblenden betrifft Countdown und prognostizierten Ausschuss. Die tatsächliche Entsorgung bleibt in Kraft.

| Datei in `results/` | Inhalt |
|---|---|
| `selection.json`, `heuristic_validation.csv` | Auswahl der Regeln und Lernraten sowie Validierungsraster |
| `ppo_*_train.csv`, `ppo_*_valid.csv` | Episode-Reward und Kosten je Prüfpunkt |
| `weeks.csv.gz`, `example.csv` | 15’600 Testwochen bzw. 156 Zeilen für die Beispieltrajektorie |
| `years.csv`, `kpi.csv`, `paired.csv` | Jahreswerte, Mittelwerte und gepaarte Differenzen |
| `switch_signal.csv`, `blind_years.csv` | Einzelentscheidungen mit und ohne Signal sowie ganze Jahre ohne sichtbares Signal |
| `sensitivity.csv`, `years_ppo_100.csv`, `years_ppo_500.csv` | Neue Bewertung fester Aktionen und Testläufe neu trainierter Agenten |
| `capacity.csv` | Basis und exploratives Szenario mit 180 statt 150 Tsd. Plätzen, ohne neue Parameterauswahl |

**Kennzahlen.** OTIF ist der Anteil der Bedarfswochen, in denen die gesamte neue Nachfrage termingerecht bedient wird. Wochen ohne Bedarf zählen hier nicht. Die Füllrate misst die sofort bediente Menge geteilt durch die Jahresnachfrage. Das Feld `service_level` in `info` enthält die laufende Füllrate. Beide Prozentsätze werden über Jahre gleich gewichtet. Rückstandswochen zählen alle Wochen mit positivem Rückstand am Ende, auch bei fortbestehenden Altaufträgen. Das ist ein Risikoindikator. Tatsächliche Maschinenstillstände, Auftrags-OTIF, Expresstransporte und Produktionsumplanungen modelliert das Projekt nicht. `inventory` misst den physischen Bestand vor der Entsorgung, `net_end` den Saldo danach. `change=1` markiert die letzte Woche der alten Version.

**Grenzen und nächster Versuch.** Die Qualität der Prognosen, der Versionsstatus offener Lieferungen und die Kapazitätsreservierung prägen die Ergebnisse. Reale Abrufe, Liefertermine, Lagerplatz und Freigaberegeln sollten vor einem Pilotversuch kalibriert werden. Ein verbindliches Serviceziel erfordert eine separate Nebenbedingung. Ein hoher Rückstandspreis allein garantiert keinen bestimmten Servicegrad.

## Fachliche Verweise

- Ausgangspunkt ist die bereitgestellte deutschsprachige Projektbeschreibung zum Reinforcement Learning im Materials Management.
- [Gymnasium Env API](https://gymnasium.farama.org/api/env/) und [Zeitlimits](https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/).
- [Stable-Baselines3, PPO](https://stable-baselines3.readthedocs.io/en/v2.7.1/modules/ppo.html).
- Schulman et al. (2017), [Proximal Policy Optimization Algorithms](https://arxiv.org/abs/1707.06347).
