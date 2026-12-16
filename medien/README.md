# Fiktives Packmittellager

## Animierter Lagervergleich 4.6

Die manuelle Animation nutzt Canvas und die [Resultate von 974 Druckwechseln](../projekt/fortsetzung/wechsel.csv). Der [Quellcode](../projekt/lager/) zeichnet beide Lager aus den gleichen Perspektiven. [Beispielauswahl und Messmethode](../dokumentation/Weitertraining.md). Die folgenden Filmsequenzen gehören zu den früheren Visualisierungen.

Der [Prozessfilm](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/vortrag/Bestellprozess.mp4) zeigt den Weg vom Plan bis zur Bestellentscheidung. Die beiden 3D-Szenen im [Vortrag](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/vortrag/Vortrag.html) zeigen einen autonomen Transporter und eine Rollenbahn mit zwei Druckversionen. Die Lagergasse, die Fahrzeuge und die Kennzeichnungen sind illustrativ. Die Besteller und die weiteren fotorealistischen Illustrationen entstanden mit KI. Sie zeigen fiktive Szenen. Weder die Personen noch die Räume oder Bildschirme dokumentieren einen realen Standort oder eine OMP-Oberfläche.

Die Lageraufnahmen verwenden eigens definierte dreidimensionale Geometrie, eine bewegliche Kamera, materialspezifische Schattierung und Tiefenschärfe. Die Animation rendert 24 eigenständige Bilder pro Sekunde. Das quadratische Ausgangsmaterial wird für die rechte Hälfte des 16:9-Vortrags zugeschnitten. Das animierte HTML enthält die beiden Dateien bereits.

## Einzeldateien

[Lagerfahrt · 13 Sekunden](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/medien/Lagerfahrt.mp4) · [Druckwechsel · 11 Sekunden](https://github.com/SimonBAI25/Reinforcement-Learning---Roche-Use-Case/raw/refs/heads/main/medien/Druckwechsel.mp4) · [Besteller · PNG](Besteller.png) · [Alle Downloads](../DOWNLOADS.md)

Beide MP4-Dateien zeigen den vollständigen quadratischen Bildausschnitt mit 1’080 × 1’080 Pixeln und 24 Bildern pro Sekunde.

## Lagersequenzen erneut rendern

Für die Simulation werden die folgenden Zusatzprogramme nicht benötigt. Die Videoerzeugung wurde mit Python 3.12, Linux und EGL/Mesa getestet. FFmpeg mit libx264 und die Schriftfamilie DejaVu Sans müssen installiert sein. Der Renderer liest die Schriften unter `/usr/share/fonts/truetype/dejavu/`.

```bash
python -m pip install moderngl==5.13.0 glcontext==3.2.0 numpy Pillow
bash medien/render.sh
```

Die beiden Dateien `Lager1.mp4` und `Lager2.mp4` entstehen in diesem Ordner. Mit `python medien/lager.py 1 --probe` entstehen stattdessen drei Einzelbilder. Die Befehle erzeugen die Rohszenen, die fertigen Vortragsdateien bleiben unverändert.
