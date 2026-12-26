# -*- coding: utf-8 -*-
import os
from docx import Document
from PIL import Image

path = "C:/Users/Administrator/Desktop/开题报告.docx"
d = Document(path)
# 1) 图2 当前字节大小
for rel in d.part.rels.values():
    if rel.reltype.endswith("/image"):
        name = str(rel.target_part.partname)
        blob = rel.target_part.blob
        if "image2.png" in name:
            print("图2 当前 image2.png 大小:", len(blob), "B")
# 2) 文本里是否还有来源标注
txt = "\n".join(p.text for p in d.paragraphs)
print("文本含 '引自':", txt.count("引自"))
print("文本含 '原始文献':", txt.count("原始文献"))
print("文本含 '来源：':", txt.count("来源："))
print("文本含 '来源:'：", txt.count("来源:"))
# 3) 图题
for p in d.paragraphs:
    t = p.text.strip()
    if t.startswith("图 2"):
        print("图2 图题:", t)
