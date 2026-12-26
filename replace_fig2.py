# -*- coding: utf-8 -*-
from docx import Document
path = "C:/Users/Administrator/Desktop/开题报告.docx"
new_bytes = open("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/figs/fig2_clean.png","rb").read()
d = Document(path)
target = None
for rel in d.part.rels.values():
    if rel.reltype.endswith("/image") and "image2.png" in str(rel.target_part.partname):
        target = rel.target_part
        break
print("target part:", target.partname if target else None)
if target is not None:
    target._blob = new_bytes
    try:
        d.save(path)
        print("saved in-place OK")
    except Exception as e:
        print("in-place save failed:", e)
        d.save("C:/Users/Administrator/Desktop/开题报告_图2修正.docx")
        print("saved as 开题报告_图2修正.docx")
