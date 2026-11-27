"""Split the compiled handbook into one PDF per chapter, using the PDF bookmarks.

Usage (from the repo root):  python scripts/split_chapters.py
Reads pdf/SSL-Handbook.pdf and writes pdf/chapters/NN-name.pdf.
Bookmarks at depth 0 are parts, depth 1 are chapters (appendices included).
"""
import re
from pathlib import Path

from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "pdf" / "SSL-Handbook.pdf"
OUT = ROOT / "pdf" / "chapters"

reader = PdfReader(SRC)
marks = []


def walk(outline, depth):
    for item in outline:
        if isinstance(item, list):
            walk(item, depth + 1)
        else:
            marks.append((depth, item.title, reader.get_destination_page_number(item)))


walk(reader.outline, 0)
boundaries = sorted({p for d, _, p in marks if d <= 1} | {len(reader.pages)})
chapters = [(t, p) for d, t, p in marks if d == 1]

OUT.mkdir(parents=True, exist_ok=True)
for f in OUT.glob("*.pdf"):
    f.unlink()
appendix = iter("ABCDEFG")
for n, (title, start) in enumerate(chapters, 1):
    end = min(b for b in boundaries if b > start)
    label = f"{n:02d}" if n <= 14 else next(appendix)
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    w = PdfWriter()
    for i in range(start, end):
        w.add_page(reader.pages[i])
    w.add_metadata({"/Title": f"SSL Handbook: {title}", "/Author": "Sanidhya Saraf"})
    with open(OUT / f"{label}-{slug}.pdf", "wb") as fh:
        w.write(fh)
    print(f"{label}-{slug}.pdf".ljust(58), f"pages {start + 1}-{end}")
