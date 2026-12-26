# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)
for i, para in enumerate(d.paragraphs):
    t = para.text
    if "一方面" in t or "另一方面" in t:
        print("P"+str(i)+":", t)
        print("--- runs ---")
        for j,r in enumerate(para.runs):
            print("  run", j, repr(r.text[:60]))
