# -*- coding: utf-8 -*-
from docx import Document
p = r"C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
old = "横向与前向定位误差分别约为 4.65 cm、5.63 cm 和 5.98 cm，峰值背景比超过 13 dB（文献 8）。"
new = "在受控、办公室/书房与走廊三种环境下，横向—前向定位误差分别为 4.65 cm、5.63 cm 和 5.98 cm，峰值背景比均超过 13 dB（文献 8）。"
d = Document(p)
hit = False
for para in d.paragraphs:
    if old in para.text:
        hit = True
        for r in para.runs:
            if old in r.text:
                r.text = r.text.replace(old, new)
d.save(p)
print("fixed:", hit)
d2 = Document(p)
t = "\n".join(x.text for x in d2.paragraphs)
print("contains new:", new in t)
print("contains old:", old in t)
