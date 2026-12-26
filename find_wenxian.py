# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx")
for i, para in enumerate(d.paragraphs):
    t = para.text
    if "文献" in t:
        # 打印含"文献"的片段
        print("P"+str(i)+":", t)
        print()
