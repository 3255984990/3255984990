# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Desktop/开题报告.docx")
for rel in d.part.rels.values():
    if rel.reltype.endswith("/image"):
        print(rel.target_part.partname, len(rel.target_part.blob), "B")
