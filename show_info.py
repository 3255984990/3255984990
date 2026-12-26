# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)
print("=== 封面 ===")
for para in d.paragraphs[:12]:
    if para.text.strip():
        print(repr(para.text))
print("=== 基本信息表 ===")
t = d.tables[0]
for row in t.rows:
    print(" | ".join(c.text for c in row.cells))
