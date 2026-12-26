# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)
t = d.tables[0]
# 学号在 第2行第4列（0-based: row1 col3）
t.cell(1,3).text = ""
r = t.cell(1,3).paragraphs[0].add_run("2023307220813")
r.font.name = "Times New Roman"
r.font.size = __import__('docx.shared', fromlist=['Pt']).Pt(10.5)
d.save(p)
print("set xuehao")

d2 = Document(p)
txt = "\n".join(c.text for row in d2.tables[0].rows for c in row.cells)
print("contains 2023307220813:", "2023307220813" in txt)
