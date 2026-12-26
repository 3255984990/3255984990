# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Desktop/开题报告.docx")
paras = [p.text for p in d.paragraphs]
# 找边界
start = end = None
for i,t in enumerate(paras):
    if t.strip().startswith("二、立项依据"):
        start = i
    if start is not None and t.strip().startswith("三、研究内容"):
        end = i
        break
print("start", start, "end", end)
for i in range(start, end):
    t = paras[i]
    print(repr(t))
