# Von der Vorlesung zur Bestellentscheidung

[Alle Dokumente und Downloads](../DOWNLOADS.md)

## Lernziel und Anwendung im Unternehmen

Ich wollte verstehen, wie aus einer betrieblichen Entscheidung eine Lernaufgabe wird. Im Simulator beobachtet der Agent unter anderem Bestand und Liefertermine, wählt eine Menge und erhält die negativen Wochenkosten als Belohnung. Das Beispiel auf den Folien 5 bis 6b zeigt, warum der Agent spätere Folgen einbeziehen muss.

Mein zweites Ziel war zu prüfen, wie RL im Unternehmen die Disposition unterstützen könnte. Dazu vergleiche ich die Vorschläge der Agenten mit einfachen Bestellregeln. Die Folien 9 bis 14 zeigen, wie Kosten, Lieferfähigkeit und Ausschuss die Empfehlung beeinflussen. Der [Studienbericht](Studienbericht.pdf) greift beide Ziele auf den Seiten 1 und 10 auf.

Die nachstehenden Seitenzahlen beziehen sich auf die PDF-Zählung der bereitgestellten FHNW-Vorlesungen. Die [Folien](../vortrag/Folien.pdf) und der [Studienbericht](Studienbericht.pdf) verwenden dieselbe Beispielwoche wie die [Offline-Simulation](../projekt/Simulation.html). Die Kursunterlagen selbst werden nicht veröffentlicht.

| Woche und PDF-Seiten | Theorie | Umsetzung oder Vergleich | Folien |
|---|---|---|---|
| 3 · 10, 15–20, 30–34 | MDP, Policy und modellfreies Lernen | [Zustand und Übergang](../projekt/inventory.py). Die simulierte Umgebung erzeugt Zustandsfolgen. Die Agenten lernen ohne eigenes Übergangsmodell. | 3–4, A1 |
| 4 · 23–31, 39–46 | Banditen, Exploration und Exploitation | Eine Bestellung beeinflusst spätere Wochen. Das [Training](../projekt/train.py) zieht Aktionen aus der Policy. Der [Test](../projekt/review.py) nimmt ihr Maximum. | 4, 6b, 7 |
| 6 · 18–23, 30–37 | State Value, Action Value, Monte Carlo und TD | Der [Critic](../projekt/lernbeispiel.py) schätzt die künftige Belohnung. Ein TD-Ziel nutzt zusätzlich eine Folgeschätzung, Monte Carlo den ganzen beobachteten Return. | 5, 6, A2 |
| 7 · 26–33, 56–64 | Bellman-Rekursion, dynamische Programmierung und TD | Der [Rechenweg](../projekt/vergleich/lernbeispiel.csv) stellt Belohnung und abgezinsten Folgewert der bisherigen Erwartung gegenüber. Die Übergangsmatrix wird nicht tabelliert. | 6, A2 |
| 9 · 21–29, 32–34 | Funktionsapproximation und Deep Q-Learning | Die 15 teils stetigen Eingaben gehen an neuronale Netze. DQN mit Replay und Zielnetz ist eine mögliche Alternative. Eingesetzt wurden PPO und A2C. | 6, 8, A3 |
| 10 · 41–54 | Gymnasium, Aktionsraum und Wrapper | [Umgebung](../projekt/inventory.py) mit `Box(15)`, `Discrete(7)`, `reset`, `step` und Zeitlimit. [TrainingStream](../projekt/train.py) skaliert die Belohnung nochmals. | 3–5, A1 |
| 11 · 14–24, 31–33 | Exploration und Modellfehler | Entropiegewicht 0.005. Der [Stresstest](../projekt/review.py) verändert die Prognosen bei unveränderten Bedarfen. | 7, 10 |
| 12 · 10–17, 27–41 | Actor-Critic, Advantage, mehrstufige TD-Ziele, Clipping | [A2C](../projekt/actor_critic.py) aktualisiert synchron nach je 260 Übergängen. [PPO](../projekt/train.py) verwendet je Rollout fünf Epochen. | 6, 6b, 11–13b, A2–A4 |

## Drei Fragen nach dem Training

1. **Wie lernt der Agent aus späteren Folgen?** In der ersten Messwoche sind die Kosten der zwei Bestellungen identisch. In Woche fünf liegen 20’000 Schachteln mehr im zweiten Lager. Die Folien 5 und 6 und die Rechnung in A2 zeigen, warum der Critic den nächsten Zustand einbezieht.
2. **Was beweist das Training?** Im [Beispiel auf Folie 8](../projekt/fortsetzung/nachweis.txt) lassen sich die Gewichte reproduzieren. Erst der Test gegen eine Prognoseregel auf Folie 9 prüft den wirtschaftlichen Nutzen. A8 zeigt die Unsicherheit der Kostendifferenz.
3. **Was belohnen wir?** Im [Weitertraining](Weitertraining.md) ändert sich die Strafe für Ausschuss. Im Test rechnen alle mit gleichen Preisen. Der Zielkonflikt zwischen Material und Lieferfähigkeit führt zum nächsten Versuch.

## Serviceziel auf Folie 13b

Die [Gymnasium-Umgebung](../projekt/hybrid95.py) aus dem 95-%-Test erweitert den Zustand um drei abgeleitete Merkmale. Sie verwendet sieben diskrete Aktionen zur Anpassung der Reserve (Woche 3 und 10). Die Belohnung berücksichtigt Kosten, Ausschuss und eine im Training veränderliche Strafe für verfehlte Bedarfswochen. PPO passt mit Actor und Critic die Policy und die Wertschätzung an (Woche 6, 7 und 12). Der Agent verbessert keine Prognosen.

Die [Evaluation](Serviceziel.md) trennt Training, Auswahl und Test. Die Servicevorgabe ist eine projektspezifische Erweiterung. Der Studienbericht zeigt den ersten Servicetest auf Seite 14 und die Kontrolle auf Seite 15. Das [Beispiel in der Disposition](../projekt/Bestellvorschlag.html) stellt zwei Entscheidungen im selben Zustand gegenüber.

### Was der Vergleich auf Folie 13b lehrt

Der [Kontrolltest](Kontrolltest.md) trennt zwei Fragen. Beim Vergleich derselben Formel mit und ohne PPO ändert sich nur der Eingriff des Agenten. Er kostet CHF 335 pro Jahr und senkt die Lieferfähigkeit um 0.28 Prozentpunkte. Wer stattdessen die separat optimierte Regel 95 als Referenz nimmt, sieht einen Servicegewinn von 0.19 Prozentpunkten für CHF 440. Das zeigt, weshalb eine gute Vergleichsstrategie zur Evaluation gehört. A10 trennt die ersten Nachtests von der Kontrolle.

Der Preisregler bewertet die gespeicherten Entscheidungen des ersten Servicetests bei veränderten Preisen. Für die Suche nach einer neuen Policy müsste man die Belohnung im Training ändern und die Auswahl wiederholen.

## Anwendung in der Fortsetzung

Auf Folie 12 wird sichtbar, wie frühere Aktionen den Lagerbestand beim Druckwechsel bestimmen. Das ist der Bezug zur zeitlichen Folge von Entscheidungen aus Woche 3 und 4. Folie 13 zeigt, wie sich die gewählte Belohnung auswirkt. Der [Actor und der Critic](../projekt/weiterlernen.py) werden mit PPO weitertrainiert. Verglichen wird anschliessend zu einheitlichen Preisen. So bleiben verändertes Lernziel und wirtschaftliche Bewertung getrennt. Für Folie 13 vergleiche ich beide Agenten nach genau 624’000 Schritten. Damit kann längeres Training allein den gemessenen Unterschied nicht erklären. Die Kontrolle verwendet einen gemeinsamen Trainingsstart. Andere Starts können anders ausfallen.

Die [Prüfanleitung](Weitertraining.md) zeigt die Schritte aus Woche 10 und 12 an einem echten Trainingslauf. Je 20 Gymnasium-Umgebungen liefern 104 Übergänge. Fünf Epochen mit fünf Teilmengen ergeben 25 Aktualisierungen mit Adam.

## Ein Schritt mit echten Modellausgaben aus synthetischen Daten

Im Szenario 6’000’000, Messwoche 1, liegen 56’712 Stück netto vor. Weitere 60’000 Stück sind offen. Der PPO-Actor des Modellstarts 742 gibt der Aktion 60’000 Stück 98.42 % Wahrscheinlichkeit. Die Lieferung kommt erst vier Wochen später. Nach 28’079 Stück Bedarf bleiben 28’633 Stück übrig. Wochenkosten von CHF 1’229.49 ergeben einen Gymnasium-Reward von −1.22949 und einen skalierten Trainingswert von −0.12295.

Die [ersten 52 Wochen](../projekt/vergleich/lernbeispiel.csv) enthalten je sieben Aktionswahrscheinlichkeiten, beide Wertschätzungen und den einzelnen TD-Fehler. Die Beispiele verwenden die Trainingsskala des Critics. Die Testauswertung aktualisiert keine Gewichte.

```text
δ = r + γ V(s′) − V(s)
  ≈ −0.12295 + 0.99 × (−12.65062) − (−12.71699)
  ≈ +0.06992
```

Das Vorzeichen zeigt, dass der Schritt besser ausfiel als erwartet. Es beweist keine optimale Entscheidung. Generalized Advantage Estimation kombiniert im Training mehrere TD-Fehler mit den Gewichten 1, γλ, (γλ)² und so weiter. Dabei gelten γ = 0.99 und λ = 0.95. Die vollständige Rechnung steht im Bericht auf Seite 5.

## Vom Training zur Entscheidung auf Folie 6b

In der [Klickpräsentation](../vortrag/README.md) öffnet **T** die PPO-Demo. Während des Trainings zieht das Verfahren Aktionen aus der Policy und sammelt dadurch unterschiedliche Erfahrungen. In der Wiedergabe wird die wahrscheinlichste Menge gewählt. Vor dem Training hat 40’000 Stück mit 14.38 % einen knappen Vorsprung. Nach 52’000 und 468’000 Schritten liegt 60’000 vorn. Die Kurve zeigt nur die Wahrscheinlichkeit für 60’000 Stück in der vorgegebenen Lagersituation. Sie misst weder Forecastgüte noch Lieferfähigkeit.

Die Bestellung löst einmalig CHF 800 aus, unabhängig von der positiven Menge. Der Bestand bis zur Lieferung ist in diesem Beispiel gleich. Daher ist auch der skalierte Reward der ersten Woche identisch. Erst vier Wochen später trifft die abweichende Bestellung ein. Diese Verzögerung erklärt, warum der Agent künftige Kosten berücksichtigen muss. [Rechenweg und Modellstände](../projekt/README.md#trainingsdemo-auf-folie-6b)

## Übertragung der A2C-Übung

Das Unterrichtsbeispiel `vector_a2c.py` von Till Zemann erklärt den gemeinsamen Verarbeitungsschritt mehrerer Umgebungen. Hier führt Stable-Baselines3 die Lernschritte aus. `DummyVecEnv` verwaltet zwanzig Umgebungen synchron im selben Prozess. Bei A2C ergeben sich pro Aktualisierung 20 × 13 Übergänge. Das asynchrone A3C aus Mnih et al. (2016) dient als Literaturvergleich.

## Grenzen der Abbildung

- Die 15 Beobachtungen nähern einen Markov-Zustand an. Eine kostenpflichtige Verschiebung ist im ersten Zulauf nicht gesondert sichtbar. Auch reale Qualitätssperren fehlen.
- Die Episode endet nach 52 Trainingswochen mit einem Zeitlimit. Stable-Baselines3 berücksichtigt den geschätzten Folgewert. Die Auswertung summiert die ungewichteten Kosten von 52 Messwochen nach zwölf Vorlaufwochen.
- Die [Prognosefehler](../projekt/vergleich/prognose.csv) messen die Güte synthetischer Eingaben. OMP liefert im geschilderten Ist-Prozess einen Plan. Der Lernalgorithmus entscheidet über Mengen und erzeugt keine neue Prognose.

## Reproduktion

Die Befehle laufen nach der [Installation](../README.md) im Ordner `projekt`.

```bash
python lernbeispiel.py
python -m unittest -v test_lernbeispiel
python kontrolltest.py
python dashboard.py
```

Die Berechnung testet alle 5’200 sichtbaren Wochen des PPO-Referenzmodells gegen die gespeicherten Entscheidungen. In der Simulation unter «Abgabe · PPO und A2C» öffnet «Beispiel aus dem Vortrag» die erste Messwoche. Die Auswahl einer anderen Woche aktualisiert Aktionswahrscheinlichkeiten und Wertschätzungen gemeinsam.
