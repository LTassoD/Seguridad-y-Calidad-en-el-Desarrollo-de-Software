# -*- coding: utf-8 -*-
"""
Auditoría Diferencial (CodigoFuenteA vs CodigoFuenteETA) + Escaneo SAST
Ejecución:
  python auditor_et_diff_sast.py
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"c:\Users\User\Desktop\Duoc\Duoc 6 semestre\Seguridad y calidad en el desarrollo de software")
AUDITOR = ROOT / "Evaluaciones" / "Evaluación Unidad 3" / "auditor_transversal_atlas.py"
NUEVO = ROOT / "Evaluaciones" / "Examen transversal" / "CodigoFuenteETA"

if __name__ == "__main__":
    res = subprocess.run([sys.executable, str(AUDITOR), str(NUEVO)], check=False)
    sys.exit(res.returncode)
