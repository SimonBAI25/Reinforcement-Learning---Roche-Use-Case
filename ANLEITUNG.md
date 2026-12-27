# Technische Prüfung vor einer Änderung

## Kontrolltest und Abgabepakete

Nach der Installation startet `python pruefen.py` im Stammverzeichnis alle 46 Unit-Tests und die Rechenprüfungen. `python projekt/kontrolltest.py` berechnet allein die 2’000 Kontrolljahre einschliesslich der Intervalle neu. `python projekt/abgabecheck.py` gleicht die Inhalte der beiden aktuellen ZIP-Pakete, die Folien 13 und 13b und die eingebetteten Ansichten mit den Quelldateien ab.

In Bestellvorschlag.html «2’000 Kontrolljahre» öffnen. Die Grundformel ohne PPO ergibt als Referenz CHF 335 Mehrkosten für PPO. Bei Regel 95 sind es CHF 440. [Versuchsplan und Interpretation](dokumentation/Kontrolltest.md)

## Ersten Servicetest im Browser prüfen

In Bestellvorschlag.html «Bestellkosten prüfen» wählen. Der Standardwert CHF 800 ergibt CHF 709 Mehrkosten pro Jahr für PPO gegenüber Regel 95. Zwischen CHF 1’029 und CHF 1’030 kippt der Vergleich dieser beiden Varianten. Die Mengen bleiben unverändert. Der ausführliche [Rechenweg](dokumentation/Serviceziel.md) erläutert die Grenzen der Aussage.

## Hybridmodell und 95-%-Test

[Verfahren und Auswertung](dokumentation/Serviceziel.md) · [Protokoll](projekt/ziel95/pruefung.txt)

`python projekt/testlauf95.py --kurz` trainiert 52’000 Schritte erneut. `python projekt/testlauf95.py` wiederholt den ersten Servicetest mit 364’000 Messwochen.

## Neues Training belegen

[Anleitung und Vergleich](dokumentation/Weitertraining.md) · [Prüfprotokoll](projekt/fortsetzung/nachweis.txt)

Nach der Installation aus dem Projektstamm `python projekt/trainingsnachweis.py --kurz` aufrufen. Der Kurztest trainiert den ersten Rollout neu. `python pruefen.py` prüft zusätzlich zu den bisherigen Tests die Modellstände, die Belohnungen und alle sechs Verfahren des Nachtests. Der vollständige Trainingslauf wird über `python projekt/trainingsnachweis.py --neu projekt/lokal/wiederholung` gestartet.

[Alle Dokumente und Downloads](DOWNLOADS.md)

Die Referenzwerte stehen unter `projekt/vergleich`. Für Änderungen einen eigenen Branch verwenden. Die Tests laufen mit `python pruefen.py` im Stammverzeichnis. Der Befehl trainiert kein neues Modell.

Die Einzelprüfung für die manuelle Präsentation startet mit `python projekt/trainingsdemo.py --pruefen` im Stammverzeichnis. Sie vergleicht die gespeicherten PPO-Stände mit Folie 6b. [Reproduktion](projekt/README.md#trainingsdemo-auf-folie-6b)

Bei geänderter Simulationslogik sind die betroffenen Versuche mit den dokumentierten Seeds neu zu berechnen. Parameter ausschliesslich anhand der Validierung festlegen. Für neue Fragestellungen weitere Testjahre reservieren und die frühere Stichprobe als explorativ kennzeichnen. Modellstart und Szenario-Seed sind verschiedene Grössen.

Das Skript `projekt/dashboard.py` setzt vorliegende Ergebnisse aller neun Szenarien voraus. Es prüft die Bestellmengen und Wochenkosten der sichtbaren PPO-Entscheidungen beim Aufbau. Der Bericht und die Präsentation sind datierte Auswertungen. Sie ändern sich beim Ausführen der Skripte nicht automatisch.

Die Programme verwenden lokale Dateien. Trainingsnetze in ZIP-Dateien können ausführbare serialisierte Python-Objekte enthalten. Nur Modelle aus vertrauenswürdiger Quelle laden. Für reale Daten niemals die mit Git verfolgten leeren Vorlagen überschreiben.
