# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Desktop/开题报告_顺序编码版.docx")
for para in d.paragraphs:
    if "从硬件看" in para.text:
        seg = ""
        for r in para.runs:
            seg += ("【"+r.text+"】") if r.font.superscript else r.text
        print(seg)
        break
