
import sys
from docx import Document
from docx.document import Document as _Doc
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph

path = r"C:\Users\Administrator\Desktop\2027届学士学位论文工作手册.docx"
doc = Document(path)

def iter_block_items(parent):
    from docx.oxml.table import CT_Tbl
    from docx.oxml.text.paragraph import CT_P
    parent_elm = parent.element.body
    for child in parent_elm.iterchildren():
        if isinstance(child, CT_P):
            yield Paragraph(child, parent)
        elif isinstance(child, CT_Tbl):
            yield Table(child, parent)

out = []
for block in iter_block_items(doc):
    if isinstance(block, Paragraph):
        t = block.text.strip()
        if t:
            style = block.style.name if block.style else ''
            out.append(f"[P:{style}] {t}")
    elif isinstance(block, Table):
        out.append("[TABLE]")
        for row in block.rows:
            cells = []
            for c in row.cells:
                cells.append(c.text.strip().replace("\n", " / "))
            out.append(" | ".join(cells))
        out.append("[/TABLE]")

text = "\n".join(out)
with open(r"C:\Users\Administrator\Documents\deepseek-harness\default-workspace\shouce_dump.txt", "w", encoding="utf-8") as f:
    f.write(text)
print("total chars:", len(text))
print("total lines:", len(out))
