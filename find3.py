# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx")
for para in d.paragraphs:
    t = para.text
    if any(w in t for w in ["这个","只有","来说"]):
        print("-", t[:150])
        print()
