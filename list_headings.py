# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Desktop/开题报告.docx")
paras = [p.text for p in d.paragraphs]
print("=== 所有 一、二、… 与 （一）（二） 标题 ===")
for i,t in enumerate(paras):
    s = t.strip()
    if not s: continue
    if s[0] in "一二三四五六七八九十" and (len(s)>1 and s[1] in "、"):
        print(i, "|", s)
    elif s.startswith("（") and len(s) < 30:
        print(i, "|", s)
