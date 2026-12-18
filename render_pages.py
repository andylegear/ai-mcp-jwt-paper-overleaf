"""Render paper pages to PNG for visual checks: python render_pages.py [pdf] [outdir]"""
import sys
from pathlib import Path

import fitz  # PyMuPDF

pdf = Path(sys.argv[1] if len(sys.argv) > 1 else "main.pdf")
out = Path(sys.argv[2] if len(sys.argv) > 2 else "page_png")
out.mkdir(exist_ok=True)
doc = fitz.open(pdf)
for i, page in enumerate(doc):
    page.get_pixmap(dpi=110).save(out / f"p{i + 1:02d}.png")
print(f"{len(doc)} pages -> {out}")
