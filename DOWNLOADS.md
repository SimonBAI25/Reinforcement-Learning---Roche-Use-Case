# Packmittelplanung · Dokumente und Downloads

## Animierter Vortrag und Skript · 5.0

[Präsentation und Skript herunterladen](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/vortrag/Klickpraesentation.zip) · [Skript direkt lesen](vortrag/Sprechskript.md) · [PDF-Folien](vortrag/Folien.pdf)

Die Präsentation zeigt, wie der Agent lernt, welche Folgen seine Entscheidungen haben und was ein fairer Vergleich mit einer einfachen Regel ergibt. Für die neue Kontrolle blieben die Gewichte unverändert.

## Bestellstrategien im Vergleich

Folie 13 vergleicht zwei gleich lange trainierte Modelle. Auf 13b stehen dieselbe Formel mit und ohne PPO sowie Regel 95. Beide Folien verwenden dieselben 2’000 simulierten Jahre. A10 erklärt, weshalb der erste Vergleich andere Werte ergibt. Die Empfehlung steht im [Management Summary](MANAGEMENT_SUMMARY.md) und im [Bericht](dokumentation/Studienbericht.pdf) auf S. 1, 10 und 15.

- [Bestellvorschläge und 95-%-Test · HTML](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/projekt/Bestellvorschlag.html) · [Methode und Ergebnisse](dokumentation/Serviceziel.md)
- [Hybridmodell](projekt/ziel95/PPO95.zip) · [Gewichte überprüft](projekt/ziel95/wiederholung.txt) · [Erster Servicetest](projekt/ziel95/ergebnis.csv)
- [Kontrolltest](dokumentation/Kontrolltest.md) · [Plan](projekt/kontrolle/Versuchsplan.md) · [Ergebnis](projekt/kontrolle/ergebnis.csv) · [Intervalle](projekt/kontrolle/differenzen.csv) · [Jahreswerte](projekt/kontrolle/jahre.csv.gz) · [Prüfcode](projekt/kontrolltest.py) · [Prüfprotokoll 5.0](dokumentation/Prueflauf_5.0.txt)
- **Z** öffnet Folie 13b. Das Trainingspaket enthält den Kurztest und die vollständige Kontrollrechnung. Im Browser führt «2’000 Kontrolljahre» zur aktuellen Auswertung, «Bestellkosten prüfen» zur Sensitivitätsanalyse des ersten Tests.

## Downloads und Trainingsnachweis

- [Einfach erklärt und Trainingsnachweis als PDF](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/dokumentation/Trainingsnachweis.pdf) · [Word](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/dokumentation/Trainingsnachweis.docx)
- [Prüfpaket mit Quellcode, Modellen und Daten](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/dokumentation/Trainingspaket.zip) · [Anleitung](dokumentation/Weitertraining.md) · [Ausgabe der Wiederholung](projekt/fortsetzung/nachweis.txt)
- [Interaktives Lager als einzelne HTML-Datei](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/projekt/Lager.html) · [Nachtest mit sechs Verfahren](projekt/fortsetzung/ergebnis.csv) · [Alle Druckwechsel](projekt/fortsetzung/wechsel.csv)
- [Präsentation mit Lager und Trainingsdemo](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/vortrag/Praesentation.html) · **L** für den Lagervergleich, **T** für die Trainingsdemo.

**[Gesamtes Projekt als ZIP](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/archive/refs/tags/v5.0.0.zip)** · **[Früheres Teams-Paket als ZIP](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/vortrag/Teams-Paket.zip)** · [Release 5.0](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/releases/tag/v5.0.0) · [Zur Projektübersicht](README.md)

Für die Beurteilung reichen die öffentlichen GitHub-Dateien. Das Gesamtpaket enthält auch die Simulation, die animierten Folien, den Code, die trainierten Modelle und alle synthetischen Testergebnisse. Die ZIP-Dateien vor dem Öffnen entpacken.

## Bericht und Entscheidung

| Unterlage | Lesen | Herunterladen |
|---|---|---|
| Management Summary · 1 Seite | [Kurzfassung auf GitHub](MANAGEMENT_SUMMARY.md) | [PDF](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/dokumentation/Management_Summary.pdf) · [Word](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/dokumentation/Management_Summary.docx) |
| Studienbericht · 15 Seiten | [PDF-Vorschau](dokumentation/Studienbericht.pdf) | [PDF](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/dokumentation/Studienbericht.pdf) · [Word](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/dokumentation/Studienbericht.docx) |
| Theorie aus acht Vorlesungswochen | [Vorlesungsseiten, Folien und Code](dokumentation/Vorlesungsbezug.md) | [Markdown](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/dokumentation/Vorlesungsbezug.md) |
| Ergebnisse und Prüfungen | [Versuchsplan](projekt/README.md) · [Anleitung](ANLEITUNG.md) | [Prüfprotokoll](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/projekt/Pruefprotokoll.txt) |

## Präsentation zum Weiterklicken

Die Titelfolie benennt das Lernziel und die Praxisfrage. Das Fazit ordnet die Ergebnisse für einen möglichen Einsatz im Unternehmen ein.

**[Praesentation.html herunterladen](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/vortrag/Praesentation.html)** und in einem aktuellen Browser öffnen. Alle Bilder, Animationen und Schriften sind in dieser einen Datei enthalten.

[Präsentation, neutrales Skript, Bericht und Management Summary als ZIP](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/vortrag/Klickpraesentation.zip) · [Modellstände](projekt/trainingsstaende/) · [PPO-Lauf prüfen](projekt/README.md#trainingsdemo-auf-folie-6b)

Mit **T** beginnt die Trainingsdemo auf Folie 6b. Zwei weitere Klicks zeigen den ersten geprüften und den ausgewählten Stand. Ein Klick, die Leertaste oder die rechte Pfeiltaste löst den nächsten Schritt aus. **F** öffnet das Vollbild, **R** wiederholt eine Animation und **A** wechselt zwischen Vortrag und Anhang. Die Folien wechseln ausschliesslich auf Eingabe. Die acht Minuten im Sprechskript dienen der Orientierung.

[Weitere Tasten und Bedienung](vortrag/README.md) · [Private Browserfassung mit Anmeldung](https://packmittel-simulation-kau-7h2q.dear-degu-1307.chatgpt.site/abgabe/Praesentation.html)

## Weitere Dateien für Vortrag, Teams und Simulation

[Einen ersten Eindruck in 24 Sekunden gewinnen](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/vortrag/Vorschau.mp4) oder die [bewegte Vorschau auf GitHub](vortrag/Vorschau.webp) öffnen. Die zeitgesteuerte Fassung aus Version 4.2 verwendet das damalige Skript ohne Folie 6b.

Das frühere [Teams-Paket](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/vortrag/Teams-Paket.zip) enthält den stummen Acht-Minuten-Film, die PDF-Folien, das Skript, den Studienbericht, das Management Summary und eine Starthilfe. Die drei Textdokumente liegen als PDF und Word-Datei bei.

| Datei | Wofür sie gedacht ist |
|---|---|
| [Sprechskript auf GitHub](vortrag/Sprechskript.md) · [PDF](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/vortrag/Sprechskript.pdf) · [Word](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/vortrag/Sprechskript.docx) | Seite 1 erklärt die Teams-Aufnahme. Auf den Seiten 2 bis 5 stehen die Zeitmarken und der Text. Seite 6 beantwortet Rückfragen. |
| [Vortrag · MP4 · 08:00](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/vortrag/Vortrag_8min.mp4) | Archivfassung von Version 4.2. Das aktuelle Skript gehört zur Klickpräsentation. |
| [Folien ansehen](vortrag/Folien.pdf) · [PDF laden](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v5.0.0/vortrag/Folien.pdf) | Die 26 Seiten enthalten 14 Hauptfolien, die Einschübe 6b und 13b sowie zehn Anhangfolien für Rückfragen. |
| [Zeitgesteuerte Fassung · HTML](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/vortrag/Vortrag.html) | Mit **F** ins Vollbild, mit **T** starten oder pausieren und mit **A** den Anhang öffnen. [Alle Tasten](vortrag/README.md) |
| [Interaktive Simulation · HTML](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/projekt/Simulation.html) | In «Abgabe · PPO und A2C» das «Beispiel aus dem Vortrag» wählen. Die erste Testwoche zeigt die Bestellwahrscheinlichkeiten und die Bewertung des Critics. |

**Falls beim Klick auf HTML nur Text erscheint**, die Datei mit der Endung `.html` speichern oder das Gesamtpaket entpacken. Für die manuelle Präsentation `vortrag/Praesentation.html` in Chrome oder Edge öffnen. Für die Simulation `projekt/Simulation.html` wählen.

## Filme und Bilder einzeln verwenden

| Download | Inhalt |
|---|---|
| [Bestellprozess · MP4 · 00:44](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/vortrag/Bestellprozess.mp4) | Vom OMP-Bedarf über die Einschätzung der Reserve bis zur Bestellempfehlung. Dieser Kurzfilm läuft separat. |
| [Lagerfahrt · MP4 · 00:13](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/medien/Lagerfahrt.mp4) | Ein autonomer Transporter bewegt eine Palette durch die Lagergasse. |
| [Druckwechsel · MP4 · 00:11](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/medien/Druckwechsel.mp4) | Auf der Rollenbahn wechseln die Packmittel von Version 1 auf Version 2. |
| [Besteller](medien/Besteller.png) · [Titelbild](dokumentation/bilder/titel.png) · [Druckwechsel](dokumentation/bilder/wechsel.png) | Einzelbilder als PNG. Person, Lager und Beispielwerte sind fiktiv. |

[Entstehung der Lagerszenen](medien/README.md) · [3D-Renderer](medien/lager.py) · [Render-Skript](medien/render.sh) · [Schriftlizenzen](vortrag/schriften/)

## Code, Modelle und Daten prüfen

- **Reproduzieren** mit der [Installationsanleitung](ANLEITUNG.md), den [Paketversionen](projekt/requirements.txt), dem [Prüfprogramm](pruefen.py) und dem [Testprotokoll](projekt/Pruefprotokoll.txt).
- **Methoden nachlesen** im [Simulator](projekt/inventory.py), bei den [Vergleichsregeln](projekt/baselines.py), im [PPO-Training](projekt/train.py), im [A2C- und PPO-Vergleich](projekt/actor_critic.py) und im [Lernbeispiel](projekt/lernbeispiel.py).
- **Modelle abrufen** aus dem [Verzeichnis aller zwölf Modellstände](projekt/models/). Die Referenzmodelle für die Auswertung sind [PPO 742](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/projekt/models/receipt_ppo_B_250_742.zip) und [A2C 742](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/projekt/models/receipt_a2c_742.zip).
- **Ergebnisse vergleichen** über [Jahresmittel](projekt/vergleich/ergebnis.csv), [Kosten und Ausschuss](projekt/vergleich/kosten_und_ausschuss.csv), [gepaarte Differenzen](projekt/vergleich/differenzen.csv), [Prognosefehler](projekt/vergleich/prognose.csv) und die [Beispielwoche](projekt/vergleich/lernbeispiel.csv).
- **Rohwerte herunterladen** als [Jahresdaten · CSV](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/projekt/vergleich/jahre.csv) oder [Wochenverläufe · CSV.GZ](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/projekt/vergleich/wochen.csv.gz). Sämtliche Werte sind simuliert.
- **Eigene Daten lokal prüfen** mit [leeren Wochen-](projekt/vorlagen/wochen.csv) und [Liefervorlagen](projekt/vorlagen/lieferungen.csv) sowie dem [Datencheck](projekt/datencheck.py). Betriebsdaten gehören ausserhalb des öffentlichen Repositorys.

## Quellen und Unterricht

Die [Zuordnung zur Vorlesung](dokumentation/Vorlesungsbezug.md) verweist auf die verwendeten Seiten der FHNW-Folien. Die Kursdateien und der fremde Beispielvortrag bleiben im Kurs. Die folgenden Originalquellen sind öffentlich zugänglich.

- Till Zemann, [Speeding up A2C Training with Vector Envs](https://gymnasium.farama.org/tutorials/training_agents/vector_a2c/) zum Unterrichtsbeispiel `vector_a2c.py`.
- Mnih et al., [Asynchronous Methods for Deep Reinforcement Learning](https://arxiv.org/abs/1602.01783v2) und Schulman et al., [Proximal Policy Optimization Algorithms](https://arxiv.org/abs/1707.06347).
- [Gymnasium Env API](https://gymnasium.farama.org/api/env/) und Stable-Baselines3 2.7.1 für [PPO](https://stable-baselines3.readthedocs.io/en/v2.7.1/modules/ppo.html) und [A2C](https://stable-baselines3.readthedocs.io/en/v2.7.1/modules/a2c.html).
- Europäische Kommission, [EudraLex Band 4](https://health.ec.europa.eu/medicinal-products/eudralex/eudralex-volume-4_en), [Kapitel 5, Abschnitt 5.48 · PDF](https://health.ec.europa.eu/document/download/4a1fdb4f-6f6f-49c4-b264-8056e5bbe078_en?filename=chapter_5.pdf) zur dokumentierten Vernichtung veralteten Packmaterials.
- Roche Schweiz, [Basel und Kaiseraugst](https://www.roche.ch/wo-wir-sind/basel) als Standortkontext. Alle Kosten und Leistungswerte sind Studienannahmen oder Simulationsergebnisse.

## Ergänzende Arbeitslinks mit Zugriffsbeschränkungen

Diese Links öffnen externe Dienste. Je nach Dienst sind Anmeldung und bestehende Projektberechtigungen erforderlich. Die GitHub-Dateien oben sind frei zugänglich.

- **ChatGPT Sites** · [Simulation im Browser](https://packmittel-simulation-kau-7h2q.dear-degu-1307.chatgpt.site/) · [Geschützter Abgabebereich](https://packmittel-simulation-kau-7h2q.dear-degu-1307.chatgpt.site/abgabe/) · [Zeitgesteuerte Folien](https://packmittel-simulation-kau-7h2q.dear-degu-1307.chatgpt.site/abgabe/Vortrag.html)
- **InVideo, früherer Stand 4.0** · [Projektübersicht](https://invideo.io/@sim-745881/packmittelplanung-teams-vortrag-8-minuten/notebook/page-2) · [Bestellprozess](https://invideo.io/@sim-745881/packmittelplanung-teams-vortrag-8-minuten/notebook/seq-3.1) · [Acht-Minuten-Vortrag](https://invideo.io/@sim-745881/packmittelplanung-teams-vortrag-8-minuten/notebook/seq-4.1)
- **Frühere Entwürfe aus Version 3** · [Canva-Folien](https://www.canva.com/d/Uhg8EFzCOTOBCgp) · [Erster Videoschnitt](https://invideo.io/@sim-745881/packmittelplanung-teams-vortrag-8-minuten/tree/main/seq-1.1) · [Zweiter Videoschnitt](https://invideo.io/@sim-745881/packmittelplanung-teams-vortrag-8-minuten/notebook/seq-2.1)

## Frühere Versuche und Versionen

Die frühen Versuche verwenden andere Testjahre und teilweise andere Lagerregeln. Für die aktuellen Zahlen gilt der [Abschlussvergleich](projekt/vergleich/).

[Erstbericht als PDF](dokumentation/archiv/Erstbericht.pdf) · [Erstbericht als HTML](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/tags/v4.2.0/dokumentation/archiv/Erstbericht.html) · [Erstlauf](dokumentation/archiv/Erstlauf.md) · [Modellprüfung](dokumentation/archiv/Modellpruefung.pdf) · [Abbildungen](dokumentation/archiv/figures/) · [Release 3.0](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/releases/tag/v3.0.0) · [Release 4.0](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/releases/tag/v4.0.0) · [Release 4.1](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/releases/tag/v4.1.0) · [Release 4.2](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/releases/tag/v4.2.0)
