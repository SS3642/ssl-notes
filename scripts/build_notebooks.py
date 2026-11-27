"""Build and execute every companion notebook.

Usage (from the repo root):  python scripts/build_notebooks.py [python|numpy|matplotlib|pandas ...]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nbtools import build  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
NB = ROOT / "notebooks"
TARGETS = {
    "python": ("nb_python", "01_python_essentials.ipynb"),
    "numpy": ("nb_numpy", "02_numpy.ipynb"),
    "matplotlib": ("nb_matplotlib", "03_matplotlib.ipynb"),
    "pandas": ("nb_pandas", "04_pandas.ipynb"),
}

wanted = sys.argv[1:] or list(TARGETS)
for key in wanted:
    module, fname = TARGETS[key]
    cells = __import__(module).CELLS
    build(cells, NB / fname, execute=True, cwd=NB)
