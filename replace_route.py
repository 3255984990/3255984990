# -*- coding: utf-8 -*-
from docx import Document
path = "C:/Users/Administrator/Desktop/开题报告.docx"
new_bytes = open("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/figs/route_pro.png","rb").read()
d = Document(path)
target = None
for rel in d.part.rels.values():
    if rel.reltype.endswith("/image") and "image4.png" in str(rel.target_part.partname):
        target = rel.target_part
        break
print("target:", target.partname if target else None)
if target is not None:
    target._blob = new_bytes
    try:
        d.save(path)
        print("saved in-place OK")
    except Exception as e:
        print("in-place failed:", e)
        d.save("C:/Users/Administrator/Desktop/开题报告_技术路线修订.docx")
        print("saved as 开题报告_技术路线修订.docx")
