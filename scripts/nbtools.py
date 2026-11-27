"""Tiny helper to write Jupyter notebooks from Python lists of cells, then execute them.

Each notebook source lives in scripts/nb_*.py as a list called CELLS, where every item is
("md", text) or ("code", text). Run `python scripts/build_notebooks.py` from the repo root.
"""
from pathlib import Path
import textwrap

import nbformat
from nbclient import NotebookClient


def build(cells, out_path: Path, execute: bool = True, cwd: Path | None = None) -> None:
    nb = nbformat.v4.new_notebook()
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    nb.metadata["language_info"] = {"name": "python"}
    for kind, src in cells:
        src = textwrap.dedent(src).strip("\n")
        if kind == "md":
            nb.cells.append(nbformat.v4.new_markdown_cell(src))
        else:
            nb.cells.append(nbformat.v4.new_code_cell(src))
    if execute:
        client = NotebookClient(nb, timeout=600, kernel_name="python3",
                                resources={"metadata": {"path": str(cwd or out_path.parent)}})
        client.execute()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(nb, out_path)
    print(f"wrote {out_path} ({len(nb.cells)} cells)")
