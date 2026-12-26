# -*- coding: utf-8 -*-
import sys, docx
from docx.table import Table
from docx.text.paragraph import Paragraph
from docx.oxml.ns import qn

def iter_block_items(parent):
    from docx.document import Document as _Doc
    if isinstance(parent, _Doc):
        parent_elm = parent.element.body
    else:
        parent_elm = parent._tc
    for child in parent_elm.iterchildren():
        if child.tag == qn('w:p'):
            yield Paragraph(child, parent)
        elif child.tag == qn('w:tbl'):
            yield Table(child, parent)

p = sys.argv[1]
d = docx.Document(p)
i = 0
for blk in iter_block_items(d):
    if isinstance(blk, Paragraph):
        t = blk.text
        print(f"[P{i}][{blk.style.name}] {t}")
    else:
        print(f"[T{i}] table rows={len(blk.rows)} cols={len(blk.columns)}")
        for ri, row in enumerate(blk.rows):
            cells = []
            for c in row.cells:
                cells.append(c.text.replace('\n', '\\n'))
            print("   | " + " || ".join(cells))
    i += 1
print("--- inline shapes:", len(d.inline_shapes))
s = d.sections[0]
print("page", s.page_width, s.page_height, s.left_margin, s.right_margin)
