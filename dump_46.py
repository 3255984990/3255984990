# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Desktop/开题报告.docx")
paras = [p.text for p in d.paragraphs]
out = []
for i in range(77, 125):
    t = paras[i].strip()
    if t:
        out.append(str(i) + " | " + t)
open("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/sec_4_6.txt","w",encoding="utf-8").write("\n".join(out))
print("written", len(out))
