# Lageranimationen

Die beiden Animationen zeigen eine fiktive Lagergasse mit einem fahrerlosen Transportfahrzeug und eine Rollenbahn mit den Druckversionen V1 und V2. Die Geometrie und die Bewegungen sind in `lager.py` definiert. Die Filme illustrieren die Situation. Die im Diagramm der neunten Folie gezeigten Mengen stammen separat aus dem Simulator.

Beide Videos sind in `../vortrag/Vortrag.html` eingebettet. Für die Wiedergabe ist kein Rendering nötig. Zum erneuten Rendern aus dem Stammverzeichnis unter Linux mit Blender 4.3 und FFmpeg inklusive libx264 den Befehl `bash medien/render.sh` ausführen. Der Vorgang erzeugt pro Szene 75 Einzelbilder, interpoliert auf 30 Bilder pro Sekunde und schreibt die beiden zehnsekündigen MP4-Dateien unter `medien/`. Je nach Rechner kann das mehrere Minuten dauern.
