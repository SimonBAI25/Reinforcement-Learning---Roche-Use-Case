# Fiktives Packmittellager

Der [Prozessfilm](../vortrag/Bestellprozess.mp4) zeigt den Weg vom Plan bis zur Bestellentscheidung. Die beiden 3D-Szenen im [Vortrag](../vortrag/Vortrag.html) zeigen einen autonomen Transporter und eine Rollenbahn mit zwei Druckversionen. Die Lagergasse, die Fahrzeuge und die Kennzeichnungen sind illustrativ. Das KI-generierte Bild des Bestellers stellt keine reale Person aus dem Unternehmen dar. Es ist kein Bildschirmfoto von OMP.

Die Lageraufnahmen verwenden eigens definierte dreidimensionale Geometrie, eine bewegliche Kamera, materialspezifische Schattierung und Tiefenschärfe. Die Animation rendert 24 eigenständige Bilder pro Sekunde. Das quadratische Ausgangsmaterial wird für die rechte Hälfte des 16:9-Vortrags zugeschnitten. Das animierte HTML enthält die beiden Dateien bereits.

## Lagersequenzen erneut rendern

Für die Simulation werden die folgenden Zusatzprogramme nicht benötigt. Die Videoerzeugung wurde mit Python 3.12, Linux und EGL/Mesa getestet. FFmpeg mit libx264 und die Schriftfamilie DejaVu Sans müssen installiert sein. Der Renderer liest die Schriften unter `/usr/share/fonts/truetype/dejavu/`.

```bash
python -m pip install moderngl==5.13.0 glcontext==3.2.0 numpy Pillow
bash medien/render.sh
```

Die beiden Dateien `Lager1.mp4` und `Lager2.mp4` entstehen in diesem Ordner. Mit `python medien/lager.py 1 --probe` entstehen stattdessen drei Einzelbilder. Die Befehle erzeugen die Rohszenen, die fertigen Vortragsdateien bleiben unverändert.
