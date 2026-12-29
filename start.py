"""Cross-platform launcher for MedPulse local edition."""
from pathlib import Path
import runpy
runpy.run_path(str(Path(__file__).resolve().parent/'local'/'server.py'),run_name='__main__')
