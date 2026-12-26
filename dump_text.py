# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)
lines = []
for para in d.paragraphs:
    t = para.text.strip()
    if t:
        lines.append(t)
out = "\n".join(lines)
open("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/final_text.txt", "w", encoding="utf-8").write(out)
print("total lines:", len(lines), "chars:", len(out))
