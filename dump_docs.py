import sys, os
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph

def iter_block_items(parent):
    from docx.oxml.ns import qn
    body = parent.element.body
    for child in body.iterchildren():
        if child.tag == qn('w:p'):
            yield Paragraph(child, parent)
        elif child.tag == qn('w:tbl'):
            yield Table(child, parent)

names = ["001 作业.docx","002 作业.docx","003 作业.docx","004作业.docx","005作业.docx","006作业.docx","007作业.docx","008作业.docx"]
base = r"C:\Users\Administrator\Desktop"
out = []
for n in names:
    p = os.path.join(base, n)
    d = Document(p)
    out.append("="*70)
    out.append("FILE: " + n)
    out.append("="*70)
    for block in iter_block_items(d):
        if isinstance(block, Paragraph):
            t = block.text.strip()
            if t:
                out.append(f"[P:{block.style.name}] {t}")
        else:
            out.append("[TABLE]")
            for row in block.rows:
                cells = []
                seen = set()
                for c in row.cells:
                    if id(c._tc) in seen: continue
                    seen.add(id(c._tc))
                    cells.append(c.text.strip().replace("\n"," / "))
                out.append(" | ".join(cells))
            out.append("[/TABLE]")
    out.append("")
print("\n".join(out))
