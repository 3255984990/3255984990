# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/tmp_sup.docx")
out = []
# 打印含上标的段落，用【上标:xx】标记
for para in d.paragraphs:
    seg = ""
    has_sup = False
    for r in para.runs:
        if r.font.superscript:
            seg += "【" + r.text + "】"
            has_sup = True
        else:
            seg += r.text
    if has_sup:
        out.append(seg)
open("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/sup_check.txt","w",encoding="utf-8").write("\n\n".join(out))
print("written", len(out))
