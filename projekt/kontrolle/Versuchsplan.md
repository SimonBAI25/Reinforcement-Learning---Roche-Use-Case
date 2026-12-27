# Kontrollvergleich mit unveränderten Strategien

Stand vor dem Auswerten der neuen Jahre. Der Vergleich ergänzt die drei Versuche aus Version 4.9. Die Entscheidungen über Modellstände, Vergleichspartner und Kennzahlen werden vorab festgehalten. Aus der neuen Stichprobe wird kein Modell gewählt.

## Zwei Fragen

1. Wie verändert sich der Ausschuss, wenn zwei PPO-Agenten ab Schritt 468’000 gleich lange weiterlernen und nur die Entsorgung im Training unterschiedlich stark zählt? Verglichen werden Schritt 624’000 mit CHF 600 Zusatzstrafe und derselbe Schritt mit CHF 0 Zusatzstrafe je 1’000 Stück. Beide Trainingsläufe gehen vom selben PPO-Stand 742 aus. Massgebend sind die vorliegenden Gewichte aus fortsetzung/gewichte.json. Im Test kostet die Entsorgung für beide CHF 60 je 1’000 Stück.
2. Wie verändert die gelernte Anpassung der Bestellgrenze die Kosten und die Lieferfähigkeit? Verglichen werden das ausgewählte Hybridmodell 2026 bei 416’000 Schritten und dieselbe Formel ohne Anpassung (0.985, 40). Als praktische Alternativen dienen die zuvor ausgewählte Regel 95 (0.985, 30) und die bisherige Reserve (0.99, 40).

## Auswertung

Alle sechs Strategien erhalten dieselben 2’000 neuen Szenarien mit Seeds 11’000’000 bis 11’001’999. Es gilt die Kapazitätsgrenze beim Wareneingang. Auf zwölf Wochen Vorlauf folgen 52 Messwochen je Jahr. Die Reihenfolge der Bestellungen und die Lagerbestände ergeben sich je Strategie aus dem Simulationsverlauf. Die ersten 1’000 Testjahre der beiden Nachtests bleiben getrennt.

Je Strategie berichten wir mittlere Jahreskosten und ihre Bestandteile, Ausschuss in Stück, Lieferfähigkeit als Mittel der jährlichen Anteile vollständig und sofort gedeckter Bedarfswochen, Bestellhäufigkeit und Anzahl Jahre mit mindestens 95 % Lieferfähigkeit. Wir ziehen 10’000 Bootstrap-Stichproben ganzer Jahrespaare mit Zurücklegen, Startwert 51095. Die Perzentile 2.5 und 97.5 bilden die punktweisen Intervalle. Die Vergleiche gelten für die festen Modelle und die synthetische Umgebung. Sie erfassen keine Unsicherheit über alternative Trainingsstarts oder reale Betriebe.
