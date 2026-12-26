# -*- coding: utf-8 -*-
import re
from docx import Document
d = Document("C:/Users/Administrator/Desktop/开题报告_顺序编码版.docx")
out = []
out.append("=== 正文上标（按出现顺序）===")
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
        out.append(seg[:110])
out.append("")
out.append("=== 参考文献 ===")
for para in d.paragraphs:
    t = para.text.strip()
    if re.match(r"^\[\d+\]", t):
        out.append(t)
open("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/renum_check.txt","w",encoding="utf-8").write("\n".join(out))
print("ok")
