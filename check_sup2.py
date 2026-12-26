# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/tmp_sup2.docx")
out = []
for para in d.paragraphs:
    seg = ""
    has = False
    for r in para.runs:
        if r.font.superscript:
            seg += "【" + r.text + "】"
            has = True
        else:
            seg += r.text
    if has:
        out.append(seg)
open("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/sup_check2.txt","w",encoding="utf-8").write("\n\n".join(out))
print("ok")
