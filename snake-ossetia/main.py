import runpy
from pathlib import Path

LATEST = Path(__file__).resolve().parent / "steps" / "design.py"
runpy.run_path(str(LATEST), run_name="__main__")
