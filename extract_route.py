# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Desktop/开题报告.docx")
for rel in d.part.rels.values():
    if rel.reltype.endswith("/image") and "image4.png" in str(rel.target_part.partname):
        open("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/current_route.png","wb").write(rel.target_part.blob)
        print("extracted image4.png", len(rel.target_part.blob), "B")
