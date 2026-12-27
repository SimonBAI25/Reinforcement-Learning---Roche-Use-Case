"""Alle Tests und Rechenprüfungen lokal ausführen, ohne Modelle neu zu trainieren."""
import os
import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Bitte ohne -O starten, damit alle Prüfungen aktiv sind.")
    wd = Path(__file__).resolve().parent / "projekt"
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    for task in [["-m", "unittest", "-v"], ["audit.py"], ["audit_review.py"],
                 ["audit_service.py"], ["audit_final.py"], ["trainingsnachweis.py"], ["materialtest.py"], ["testlauf95.py"],
                 ["trainingsdemo.py", "--pruefen"], ["kontrolltest.py"], ["abgabecheck.py"]]:
        print("Prüfe", *task, flush=True)
        subprocess.run([sys.executable,*task],cwd=wd,check=True,env=env)
