# Versuchsplan und Reproduktion

## Die beiden Fragen im Kontrolltest

[Zu den Ausgaben der Prüfprogramme und Kurztrainings](../dokumentation/Prueflauf_5.0.txt)

Der [vorab festgelegte Test](kontrolle/Versuchsplan.md) stellt zwei Materialmodelle bei derselben Trainingsdauer gegenüber und isoliert beim Serviceziel den Eingriff des lernenden Agenten. [Interpretation und Grenzen](../dokumentation/Kontrolltest.md) · [Mittelwerte](kontrolle/ergebnis.csv) · [Gepaarte Unterschiede](kontrolle/differenzen.csv)

Im Ordner `projekt` berechnet `python kontrolltest.py` alle 2’000 Jahresszenarien für sechs Verfahren neu und vergleicht die Jahreswerte samt Statistik mit den Referenzen. `--export lokal/kontrolle` schreibt stattdessen die Ergebnisse in einen neuen Ordner. Das Programm prüft die Netzgewichte vor der Auswertung. `python abgabecheck.py` vergleicht die Offline-Pakete mit den einzelnen Dateien und prüft die Werte im Vortrag.

## Preisvergleich im ersten Servicetest mit 1’000 Jahren

Die ungerundeten [Ergebnisse je Jahr](ziel95/jahre.csv) ergeben im Mittel 3.091 weniger Bestellungen mit PPO gegenüber Regel 95. Die simulierten Mehrkosten von CHF 708.89 entsprechen rund CHF 229 je vermiedener Bestellung zusätzlich zum heutigen Modellansatz von CHF 800. Der [Preisvergleich](../dokumentation/Serviceziel.md) hält die Bestellentscheidungen konstant. Er löst kein Training aus.

## Serviceziel und Hybridmodell

[Versuchsplan, Resultate und Reproduktion](../dokumentation/Serviceziel.md) · [Entscheidungsbeispiele](Bestellvorschlag.html) · [Datengrundlage](ziel95/)

Im Verzeichnis `projekt` startet `python testlauf95.py --kurz` die ersten 52’000 Lernschritte des gewählten Netzstarts. `python testlauf95.py` prüft die Ergebnisse auf 1’000 unabhängigen Jahren. Eine vollständige Wiederholung aus zufälligen Startgewichten in neuen Verzeichnissen ist wie folgt möglich.

```bash
python hybrid95.py lokal/service
python testlauf95.py --vergleich lokal/service
python testlauf95.py --quelle lokal/service --ziel lokal/resultate
```

`python vorschlag.py` erzeugt die interaktive HTML-Datei aus dem ersten Servicetest und der neuen Kontrolle. `python dashboard.py` integriert sie zusätzlich in die vollständige Simulation.

## Weitertraining und Reproduktion 4.6

Die [Anleitung mit Ergebnissen](../dokumentation/Weitertraining.md) erklärt die drei Trainingsvarianten. Im Ordner `projekt` stehen folgende Befehle bereit.

| Ziel | Befehl |
|---|---|
| Archivierte Gewichte, Optimierer und 33’000 Protokollzeilen prüfen | `python trainingsnachweis.py` |
| Ersten Rollout tatsächlich trainieren | `python trainingsnachweis.py --kurz` |
| Basis und drei Fortsetzungen neu lernen | `python trainingsnachweis.py --neu lokal/wiederholung` |
| Aus dem neuen Lauf auswählen und vergleichen | `python materialtest.py --quelle lokal/wiederholung --ziel lokal/nachtest` |
| Sechs publizierte Verfahren auf allen Testjahren prüfen | `python materialtest.py` |
| Standalone-Animation aus archivierten Beispielen erstellen | `python lager/bauen.py` |

Die [Modellauswahl](fortsetzung/auswahl.json) verwendet 250 Validierungsjahre. Die [Ergebnisse](fortsetzung/ergebnis.csv) beziehen sich auf 1’000 andere Testjahre. Die [Erststudie](vergleich/) und der Nachtest sind separate Versuche. Das Offline-Lager und Folie 12 greifen auf denselben [Datenauszug](fortsetzung/lager.json) zu.

[Alle Dokumente und Downloads](../DOWNLOADS.md)

## Trainingsdemo auf Folie 6b

Die Spalte `episode_reward` im ursprünglichen Trainingsprotokoll summiert die negativen Modellkosten geteilt durch 1’000. Der Wrapper im Basislauf multipliziert diese Belohnungen beim Lernen mit 0.1. Der ungewichtete Reward am Netz entspricht deshalb den negativen Kosten geteilt durch 10’000. Die CHF-Beträge in den Vergleichen bleiben unverändert.

Die [manuelle Präsentation](../vortrag/README.md) spielt gespeicherte Zustände des PPO-Laufs `receipt_ppo_B_250_742` ab. Sie benötigt weder Python noch eine Netzwerkverbindung. Für die Reproduktion aus dem Ordner `projekt` die [Projektumgebung](../README.md#installation-und-prüfung) verwenden.

| Stand | Wahrscheinlichkeit für 60’000 Stück | Gewählte Menge | Lager Ende Woche 5 | Mittlere Jahreskosten der Validierung |
|---|---:|---:|---:|---:|
| Initialisierung | 14.27 % | 40’000 | 19’678 | CHF 277’521 |
| 52’000 Schritte | 34.75 % | 60’000 | 39’678 | CHF 62’281 |
| 468’000 Schritte | 98.42 % | 60’000 | 39’678 | CHF 60’832 |

PPO trainiert mit Stable-Baselines3 in 20 Gymnasium-Umgebungen. 250 Rollouts mit je 104 Schritten pro Umgebung ergeben 520’000 Übergänge. Die [zehn regulären Validierungen](results/receipt_ppo_B_250_742_valid.csv) decken jeweils dieselben 40 separaten Jahre ab. Sie bestimmen die Modellwahl. Am Ende kostet der Stand bei 520’000 Schritten im Mittel CHF 62’832. Die nachträglich ausgewertete Initialisierung dient nur der Veranschaulichung.

Der [Abspielcode](trainingsdemo.py) verwendet das erste synthetische Testjahr mit Seed 6’000’000. Die zwölf Vorlaufwochen folgen dem bereits ausgewählten Modell. Jeder Stand erhält danach eine Kopie derselben Umgebung. Die linke Kurve fragt jeden Actor für die **identische erste Beobachtung** ab. Die rechte Grafik simuliert fünf Wochen mit eigenen Folgeentscheidungen je Stand. Die Auswahl erfolgt deterministisch über das Maximum der sieben Wahrscheinlichkeiten. Der Reward im Training entspricht den negativen Wochenkosten geteilt durch 10’000. Modellwahl und Training verwenden keine Daten aus dem Testjahr.

- `python trainingsdemo.py --pruefen` lädt die [14 Stände](trainingsstaende/), prüft Gewichte und Validierung und gleicht die [Daten](vergleich/trainingsdemo.json) mit HTML und [Beispielwoche](vergleich/lernbeispiel.csv) ab. Nur vertrauenswürdige Modelle laden.
- `python trainingsdemo.py` wiederholt diesen einen Lauf auf der CPU, speichert die Stände in einem neuen Ordner `lokal/trainingsdemo` und vergleicht beide Protokolle und die ausgewählten Gewichte mit der Referenz. Für weitere Versuche einen neuen Ordner angeben, z. B. `python trainingsdemo.py lokal/wiederholung`. Andere Bibliotheksversionen oder CPU-Architekturen können zu abweichenden Rechenergebnissen führen.
- `python trainingsdemo.py --auswerten lokal/trainingsdemo` prüft den vorhandenen Lauf ohne erneutes Training. Die Referenzmodelle und die veröffentlichten Testdaten bleiben unverändert.

## Abschlussvergleich 4.0

Die Referenzmodelle und die Szenarien entsprechen der Version 3.0. Alle vier Ergebnisordner wurden mit den gespeicherten Modellen erneut berechnet und mit den ursprünglichen CSV-Dateien abgeglichen. Die Erweiterung ergänzt eine Auswertung zu Kosten und Materialverlust und den [Bezug zur Vorlesung](../dokumentation/Vorlesungsbezug.md).

- `python lernbeispiel.py` erzeugt `vergleich/lernbeispiel.csv` und `vergleich/kosten_und_ausschuss.csv`. Der erste Datensatz zeigt ein vollständiges Messjahr des PPO-Modells 742. Die zweite Datei enthält Mittelwertdifferenzen und 95-%-Intervalle mit 10’000 paarweise gezogenen Jahresstichproben. `scrap_units` steht in Tausend Stück. Bei der Interpretation in Stück mit 1’000 multiplizieren.
- `python dashboard.py` integriert die Werte des Actors und Critics für alle 100 sichtbaren Abschlussjahre in die Offline-Simulation. Der TD-Fehler verwendet die skalierte Trainingsbelohnung und das geschätzte V des Folgezustands. Er ist ein einzelner Schritt und keine vollständige GAE-Schätzung.
- [Management Summary](../MANAGEMENT_SUMMARY.md) und [Studienbericht](../dokumentation/Studienbericht.pdf) trennen Prognosefehler, Kosten und Ausschuss. Der beschriebene OMP-Prozess ist eine Illustration. Die Simulation hat keinen Zugriff auf OMP.

### Versuchsaufbau

Alle Befehle in diesem Dokument laufen im Ordner `projekt`. Für den aktuellen Stand zuerst `Simulation.html` öffnen und «Abgabe · PPO und A2C» wählen. Das vollständige Protokoll steht in `Pruefprotokoll.txt`. Von der Repository-Wurzel startet `python pruefen.py` alle 34 Tests und vier Rechenprüfungen.

- Die fünf Verfahren werden auf denselben 500 neuen Jahren mit Seeds 6’000’000–6’000’499 geprüft. Pro Pfad dienen zwölf Wochen als Vorlauf. Danach zählen 52 Messwochen. Die ausführbare Definition steht in `actor_critic.py`. Das Skript liest die festgelegten Regeln aus `review/eingang_regeln.json` und `servicecheck/auswahl.json`.
- Für PPO und A2C bestehen je drei Modellstarts mit 742 als vorab gewählter Referenz und 194 sowie 2026 als Kontrolle. Alle sehen dieselben 10’000 Trainingsjahre in 20 synchron verwalteten Gymnasium-Umgebungen. Die A2C-Implementierung in Stable-Baselines3 nutzt 13 Schritte pro Umgebung, 2’000 Updates, normalisierte Advantages, RMSprop und Lernrate 0.0007. Beide Algorithmen verwenden γ = 0.99, GAE λ = 0.95 und Entropiegewicht 0.005. Die Modellwahl verwendet 40 separate Validierungsjahre. Aufgrund unterschiedlicher Rolloutlängen prüft der Callback A2C alle 26’000 Schritte und PPO alle 52’000 Schritte. Der Vergleich kontrolliert das Datenbudget. Rechenaufwand und Anzahl der Modellprüfungen unterscheiden sich.
- `vergleich/ergebnis.csv` enthält neun Zeilen für drei Regeln und sechs Modellstarts. `jahre.csv` enthält alle Jahreswerte. `wochen.csv.gz` enthält fünf Verfahren für die ersten 100 Jahre. `differenzen.csv` dokumentiert gepaarte 95-%-Bootstrap-Intervalle gegen die kostenorientierte Prognoseregel. `prognose.csv` vergleicht pro Horizont nur Paare im gleichen Messjahr.
- `python actor_critic.py --reuse` berechnet den Abschlussvergleich mit den gespeicherten Modellständen. Ohne `--reuse` trainiert das Skript alle drei A2C-Modelle vorher. Anschliessend prüft `python audit_final.py` die Jahres- und Wochenwerte, den Validierungsentscheid, die zeitliche Zuordnung und die Reproduktion von fünf Jahren je Modell.

Die nachstehenden Details behandeln auch die früheren Experimente. Ihre PDF-Berichte und Abbildungen befinden sich unter `../dokumentation/archiv/`. Die aktuelle Simulation umfasst neun Szenarien. Sie ist offline nutzbar.

## Serviceprüfung 2.1

**Die neue Serviceprüfung auf Seite 5.** Wie teuer ist eine höhere Lieferbereitschaft? Im neuen Vergleich liegen 500 zusätzliche synthetische Jahre vor. Die Prognoseregel «Service bisher» erreicht 94.63 % Wochen-OTIF zu CHF 66’011 pro Jahr. «Service neu» erreicht 96.62 % zu CHF 68’707. Der Unterschied aus den ungerundeten Werten beträgt CHF 2’697. Die rein kostenorientierte Prognoseregel schneidet mit CHF 65’286 und 92.72 % günstiger ab als PPO mit CHF 66’596 und 92.15 %. Für die neue Serviceprüfung wurden die vorhandenen trainierten Modelle ausgewertet. Alle neun PPO-Modelldateien blieben unverändert.

**Eine Woche nachvollziehen.** In «Serviceziel · neuer Test» Testjahr 5 und Woche 28 wählen. PPO bevorzugt 50’000 Stück mit 72.2 % Wahrscheinlichkeit. Im deterministischen Test wird die wahrscheinlichste Aktion gewählt. Die Lieferung ist für Woche 31 geplant und der aktuelle Rückstand beträgt rund 4’300 Stück. Eine hohe Aktionswahrscheinlichkeit ist keine Schätzung des Liefererfolgs. Der angezeigte Reward beträgt rund −1.863 bei etwa CHF 1’863 Wochenkosten. `ppo_einblick.py` liest die Aktionsverteilung aus den gespeicherten Netzen vor einer möglichen Mengenkürzung. Beim Bau der Vorschau gleicht das Programm Bestellwunsch, effektive Bestellung und Kosten aller 46’800 sichtbaren PPO-Entscheidungen einschliesslich des Abschlussvergleichs mit dem Wochenprotokoll ab.

**Korrektur beim Druckwechsel.** Im Stresstest «druck» zählte eine bereits ausgebuchte Lieferung noch beim Überholverbot für neue Bestellungen mit. Nur tatsächlich ausstehende Lieferungen begrenzen jetzt den Termin. Die Entscheidung basiert weiterhin auf der Beobachtung vor der Ausbuchung. Dieser Stressfall war kein Bestandteil des Trainings. Die übrigen Szenarien behalten ihre bisherige Lieferlogik.

### Auswahl und unabhängiger Test

Die bisherige Auswahl hatte 40 Validierungsjahre ohne Vorlauf verwendet. Im neuen Zusatzversuch gilt für Auswahl und Test derselbe Ablauf mit zwölf Vorlaufwochen und 52 Messwochen. Für die Auswahl verwenden wir 250 neue Jahre mit Seeds 4’000’000–4’000’249. Für den abschliessenden Test sind 500 weitere Jahre mit Seeds 5’000’000–5’000’499 reserviert. Alle Verfahren sehen innerhalb eines Testjahres die gleichen externen Ereignisse. Die Lagergrenze greift wie bei «eingang» erst am Wareneingang. Die Kennzahlen von Seite 1 stammen aus der ersten Stichprobe. Die bisherige Regel ist auf Seite 5 nochmals mit den neuen Testdaten ausgewertet.

- Die 36 Varianten kombinieren sechs Quantile mit sechs Auffüllspannen. Wochen-OTIF zählt pro Jahr die Wochen mit vollständig und sofort bedientem Bedarf geteilt durch alle Wochen mit positivem Bedarf. Jedes Jahr erhält im Mittel das gleiche Gewicht. Das Ziel von 95 % ist ein Beispiel für die Studie.
- Das Programm wählt die günstigste Regel mit einem Mittelwert von mindestens 95 %. Als zweite Prüfung muss auch die approximative einseitige Untergrenze mindestens 95 % betragen. Sie entspricht dem Mittelwert abzüglich des Standardfehlers mal dem Standardnormalquantil bei 1 − 0.05/36. Die Bonferroni-Korrektur berücksichtigt die 36 Vergleiche. Diese Näherung gibt keine Garantie für einzelne Jahre.
- Beide Verfahren wählen das Planungsquantil 99 % und die Auffüllspanne 40’000 Stück. Die Kennzahlen der Auswahl sind 96.66 % im Mittel und 96.09 % als Untergrenze. Die frühere Einstellung mit 97.5 % Planungsquantil erzielt hier 94.68 %. Auch die reine Mittelwertprüfung wählt die neue Variante. Der Effekt der veränderten Stichprobe und der Effekt des Vorlaufs sind nicht einzeln identifiziert.
- Mit der neuen Regel erreichen 376 von 500 Testjahren mindestens 95 % Wochen-OTIF und 128 bleiben ganz ohne Rückstand. Gegenüber der bisherigen Regel steigt der mittlere Bestand um etwa 7’053 Stück. Die Intervalle für Jahresdifferenzen verwenden 10’000 gepaarte Bootstrap-Stichproben mit Zurücklegen auf Jahresebene. Die Unsicherheit über reale Betriebsparameter ist darin nicht enthalten.

Im Ordner `servicecheck/` liegen das Auswahlraster, die Parameter, Jahresdaten, Mittelwerte und Differenzen sowie die Wochenwerte für die Vorschau. `Mittelwert` und `Mit_Puffer` bezeichnen die zwei Auswahlverfahren. Bei identischer Wahl zeigt die Oberfläche nur `Mit_Puffer` als «Service neu». Die identischen Ergebnisse zählen nicht als zusätzliche Beobachtungen.

## Einordnung

Die statische (s, Q)-Regel dient als SAP-ähnliche Referenz. Weder die reale SAP-Einstellung noch Kosten- oder Auftragsdaten von Roche sind bekannt. Die Zielkonflikte und die genannten Parameter stammen aus der bereitgestellten Projektbeschreibung. Annahmen des Simulationsmodells und ihre Einschränkungen stehen auf Seite 2 des Prüfberichts. Der Standortkontext ist öffentlich beschrieben bei [Roche Schweiz](https://www.roche.ch/wo-wir-sind/basel). [EU-GMP, Kapitel 5, Abschnitte 5.45–5.48](https://health.ec.europa.eu/document/download/4a1fdb4f-6f6f-49c4-b264-8056e5bbe078_en?filename=chapter_5.pdf) behandelt bedrucktes Packmaterial und die dokumentierte Entsorgung veralteter Bestände. Der Zeitpunkt der Obsoleszenz eines konkreten Artikels gehört in die lokale Prüfung.

Die zentrale Frage für die Validierung ist, ob sämtliche offenen Lieferungen sofort Lagerplatz blockieren oder ob die Anlieferung gesteuert werden kann. Im Zusatzmodell bleiben überzählige Mengen bei der Druckerei und werden in der Folgewoche wieder angeboten. Das Modell rechnet pro aufgeschobener Woche CHF 15 je 1’000 Stück. Der Lieferant stellt bei physischem Eingang die gültige Version bereit. Diese Annahmen sind vor einer Übertragung auf den Betrieb vertraglich zu prüfen.

## Installation und Tests

Python 3.12, Linux, CPU. Alle Befehle im entpackten Projektordner ausführen. Die Modelle nur aus vertrauenswürdiger Quelle laden. Für Änderungen am besten eine Kopie verwenden. Ein Neulauf ersetzt die gleichnamigen Resultate. Die PDF-Berichte bleiben eine Momentaufnahme der hier ausgewerteten Läufe.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install torch==2.9.1 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
python -m unittest -v
python audit.py
python audit_review.py
python audit_service.py
python audit_final.py
```

Windows PowerShell verwendet `./.venv/Scripts/Activate.ps1` für die Aktivierung. Unter macOS kann PyTorch direkt über die requirements-Datei installiert werden.

46 Tests prüfen unter anderem Gymnasium und Stable-Baselines3, die Massenbilanz, überholungsfreie und achtwöchige Lieferungen, den Lieferantenpuffer, den Versionswechsel, die Qualität von Eingabedaten und die Trennung der Stichproben. Die vier oben aufgeführten Prüfprogramme kontrollieren Wochen- und Jahresdateien sowie die Auswahl der Serviceregel. Weitere 400 Testjahre je Szenario liegen als Jahreswerte vor. Die Wochen können mit den mitgelieferten Modellen reproduziert werden. Alle Auswertungen einschliesslich beider Nachtests, der Kontrolle und der Abgabepakete starten mit `python ../pruefen.py`.

## Reproduktion mit gespeicherten Modellen

```bash
python evaluate.py --reuse
python review.py
python transfer.py
python service.py
python servicecheck.py
python audit_review.py
python audit_service.py
python actor_critic.py --reuse
python audit_final.py
python lernbeispiel.py
python dashboard.py
```

`evaluate.py` reproduziert den ursprünglichen Test mit 100 Jahren. `review.py` wählt die Regeln für die physische Lagergrenze auf der Validierung neu und prüft die Szenarien auf den neuen Jahren. `transfer.py` hält die ursprünglichen Regeln und Modelle bei geänderter Kapazitätslogik unverändert. `service.py` wählt eine zusätzliche Regel für höhere Verfügbarkeit. `servicecheck.py` führt die neue Auswahl und den zweiten Test durch. `dashboard.py` baut die lokale Vorschau aus den Wochen- und Ergebnisdateien auf.

## Vollständiges Training

Die neun PPO- und drei A2C-Läufe sind in `models/` und `results/` gespeichert. Die ursprünglichen PPO-Modelle sind im [Erstlauf](../dokumentation/archiv/Erstlauf.md) erläutert. Die Auswahl der Trainingsstarts für das Review ist fixiert. Seed 742 ist Referenz, 194 und 2026 dienen der Streuungsprüfung. Jeder Lauf enthält 10’000 synthetische Trainingsjahre. Die verschiedenen Starts nutzen dieselben Trainingspfade. Über alle zwölf Läufe ergeben sich 120’000 Episoden auf denselben 10’000 synthetischen Jahresszenarien.

```bash
python train.py
python train.py --run B --stockout 100
python train.py --run B --stockout 500
python train.py --run B --seed 194
python train.py --run B --seed 2026
python train.py --run B --receipt --seed 742
python train.py --run B --receipt --seed 194
python train.py --run B --receipt --seed 2026
python evaluate.py
python charts.py
python review.py
python transfer.py
python service.py
python servicecheck.py
python audit.py
python audit_review.py
python audit_service.py
python actor_critic.py
python audit_final.py
python lernbeispiel.py
python dashboard.py
```

Die Ergebnisse einer erneuten Optimierung können je nach PyTorch-Version und Rechner leicht abweichen. Die Basisprüfung verwendet das Netzwerk B mit Modell-Seed 742. Die Validierung prüft alle 52’000 Schritte auf 40 Jahren und speichert pro Start das preisgünstigste Modell. Trainingsdaten und Validierung sind in beiden Versuchen identisch. Die Ergebnisdateien enthalten auch die Streuung über die drei Modellstarts. Es erfolgt keine Auswahl nach Testkosten.

## Versuchsanordnung der ersten sieben Szenarien

Je Szenario gelten Seeds 3’000’000–3’000’499. Zwölf Vorlaufwochen bringen die Regel in Betrieb, danach zählen 52 Messwochen. Die ursprünglichen Trainings- und Validierungsepisoden dauern unverändert 52 Wochen ohne Vorlauf. Das ist insbesondere für Serviceziele relevant. Die 95-%-Hürde ist eine illustrative Vorgabe des Zusatzversuchs. Dieselben Wochenpfade gelten innerhalb eines Szenarios für alle drei bzw. vier Regeln. Die Experimente teilen sich die Seeds. Unterschiede zwischen den Szenarien sind bewusst gesetzt und die Szenarien sind keine unabhängigen Stichproben.

| Kürzel | Veränderung |
|---|---|
| basis | Summe aus Nettobestand und allen offenen Mengen auf 150 Tsd. beschränkt. |
| eingang | Grenze von 150 Tsd. bei Annahme der Lieferung. SAP-Los 50, Forecast-Quantil 95 %, Spanne 50, PPO neu trainiert. |
| abrufe | Nullwochen im Erwartungswert von 4 auf 40 %, verbleibende positive Mengen mit 0.96 / 0.60 skaliert. |
| lieferzeit | Gleichverteilung von 3 bis 8 Wochen vor Überholverbot. Der Simulator verwaltet acht Positionen. Bestehende Regeln sehen ab fünf Wochen eine Sammelposition. Die Forecast-Formel bleibt auf 3 bis 5 Wochen ausgelegt. |
| prognose | Alle fünf Prognosewerte mit 0.8 multipliziert, gleicher tatsächlicher Bedarf. |
| druck | Bei Ankündigung werden offene Bestellungen mit Fälligkeit ab dem Stichtag ausgebucht und als Ausschuss berechnet. Neu ausgelöste Aufträge ab Meldung werden bis zur Lieferung angepasst. |
| stabil | Keine Meldung eines Druckwechsels. |

Die erste Servicevariante verwendet dieselbe Lagerannahme wie «eingang». Unter 36 Kombinationen aus sechs Planungsquantilen und sechs Auffüllspannen erfüllen 23 die illustrative Mindestanforderung von 95 % mittlerem Wochen-OTIF in der Validierung. Die kostengünstigste davon verwendet das Planungsquantil 97.5 % und die Spanne 40 Tsd. Ein Planungsquantil ist kein garantierter Servicegrad. Die erste Servicevariante erreichte 94.70 % auf der unabhängigen Testmenge.

## Ergebnisdateien

- `results/` enthält die ursprüngliche Auswahl, Testdaten sowie Trainingsverläufe aller Modelle. `review/` enthält die zusätzlichen Szenarien.
- `base_kpi.csv` und `receipt_kpi.csv` enthalten die Jahresmittel einschliesslich des 95. Kostenperzentils. Die Dateien mit Endung `_intervalle.csv` zeigen paarweise Differenzen und 95-%-Bootstrap-Intervalle.
- `*_seeds.csv` dokumentiert die Modellstarts. `*_daten.csv` beschreibt die gemessenen simulierten Bedarfe und Prognosefehler.
- `*_wochen.csv.gz` ist mit Pandas direkt lesbar. `*_jahre.csv` deckt alle 500 Testjahre ab. `net_end` ist der Nettobestand nach Verbrauch und Entsorgung, `inventory` der physische Bestand vor Entsorgung. `obsolete_incoming` ist die Abschreibung noch offener Altversionen. Diese wird in `scrap` mitgezählt und nicht zusätzlich vom Lagerbestand abgezogen.
- `transfer_kpi.csv` isoliert die Änderung der Platzreservierung. `service_valid.csv` und `service_kpi.csv` enthalten Auswahl und Prüfung der Zusatzregel.
- Ein Beispiel für das Lesen der Wochendaten ist `pd.read_csv("review/basis_wochen.csv.gz")` nach `import pandas as pd`.

## Historische Daten lokal prüfen

`vorlagen/` enthält zwei leere CSV-Strukturen für autorisierte, pseudonymisierte Daten. Vorzugsweise lokal in einem freigegebenen Bereich arbeiten. Der Prüfer nimmt keine automatische Übertragung und kein Training auf Betriebsdaten vor. Keine Namen, Patientendaten, Lieferantennamen oder Produktbezeichnungen erforderlich.

1. Eine stabile Artikelkennung pro Material und Länderfassung vergeben. In `wochen.csv` eine Zeile pro Montag (JJJJ-MM-TT) eintragen. `bedarf_stk` ist der ursprünglich fällige, unzensierte Bedarf in Stück, auch wenn Verpackung wegen fehlenden Materials verschoben wurde. Wochen ohne Abruf mit 0 kennzeichnen. Unbekannte Wochen sind keine Nullwochen.
2. `f0` bis `f4` sind die am Entscheidungstag tatsächlich verfügbaren Prognosen in Stück für die laufende bis vierte Folgewoche. Fehlende Prognosen leer lassen. `wechsel` ist 1 in der letzten Woche der alten Fassung, sonst 0. Niemals einen später aktualisierten Plan als frühere Prognose verwenden.
3. `lieferungen.csv` enthält eine Zeile je betrachteter Bestellposition mit Bestell- und vollständigem Freigabedatum. Teillieferungen, ausstehende Bestellungen und externe Wartezeiten separat prüfen. Die Verteilung abgeschlossener Positionen kann zu kurze Laufzeiten nahelegen.
4. Mit dem folgenden Befehl die Kennzahlen je Artikel ermitteln.

```bash
python datencheck.py vorlagen/wochen.csv --lieferungen vorlagen/lieferungen.csv
```

WAPE ist die Summe absoluter Prognosefehler geteilt durch den zugehörigen Ist-Bedarf. Bias behält das Vorzeichen der Abweichungen. Je Horizont wird die zum Zeitpunkt t verfügbare Prognose mit dem späteren Bedarf t+h verglichen. Unbekannte Paare werden ausgelassen und ihre Anzahl als gültige Paare ausgewiesen.

**Für einen belastbaren Rücktest zusätzlich beschaffen.** Historische Bestandsbewegungen, initiale offene Bestellungen und Rückstände, Druckfreigabe und Versionsgültigkeit, Bestellparameter je Zeitraum, Expedite- und Entsorgungskosten, tatsächliche Unterbrechungen samt Ursache. Ältere Wochen zur Parameterschätzung nutzen, spätere Wochen für die Validierung und die jüngste abgeschlossene Periode einmalig für den Test reservieren. Reale SAP-Empfehlungen mit identischen Stichtagsinformationen auswerten. Keine automatische Beschaffung aus dieser Simulation auslösen.
