# -*- coding: utf-8 -*-
from docx import Document
from docx.oxml.ns import qn
d = Document("C:/Users/Administrator/Desktop/开题报告.docx")
print("=== 图题 ===")
for i,p in enumerate(d.paragraphs):
    t = p.text.strip()
    if t.startswith("图"):
        print(i, "|", t)
print("=== 图片 ===")
for rel in d.part.rels.values():
    if rel.reltype.endswith("/image"):
        print(rel.target_part.partname, len(rel.target_part.blob), "B")
# 找图4前面的图片段落 rId
for i,p in enumerate(d.paragraphs):
    if p.text.strip().startswith("图 4"):
        prev = d.paragraphs[i-1]
        blip = prev._element.findall(".//" + qn("a:blip"))
        print("图4 前一段含 blip:", len(blip))
        for b in blip:
            print("  rId:", b.get(qn("r:embed")))
        break
