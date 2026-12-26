# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Desktop/开题报告.docx")
paras = [p.text for p in d.paragraphs]
start = end = None
for i,t in enumerate(paras):
    if t.strip().startswith("三、研究内容"): start = i
    if start is not None and t.strip().startswith("四、拟采取"): end = i; break
print("start", start, "end", end, "count", end-start)
for i in range(start, end):
    t = paras[i].strip()
    if t:
        print(i, "|", t)
