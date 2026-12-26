# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)
txt = "\n".join(x.text for x in d.paragraphs)
print("合成数据:", txt.count("合成数据"))
print("合成孔径:", txt.count("合成孔径"))
print("示意:", txt.count("示意"), "| 占位:", txt.count("占位"), "| 预期:", txt.count("预期"))
