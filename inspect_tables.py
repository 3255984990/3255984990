# -*- coding: utf-8 -*-
from docx import Document
from docx.oxml.ns import qn
d = Document("C:/Users/Administrator/Desktop/开题报告.docx")
print("tables:", len(d.tables))
for ti, t in enumerate(d.tables):
    print("=== table", ti, "rows", len(t.rows), "cols", len(t.columns), "===")
    for row in t.rows:
        print(" | ".join(c.text.strip() for c in row.cells))
# 找 table 前一段
body = d.element.body
for child in body.iterchildren():
    if child.tag == qn("w:tbl"):
        prev = child.getprevious()
        if prev is not None:
            print("table 前一段:", "".join(prev.itertext())[:50])
