# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Desktop/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx")
lines = [x.text for x in d.paragraphs]
txt = "\n".join(lines)
open("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/desk_dump.txt","w",encoding="utf-8").write(txt)
# 统计
sup = 0
for para in d.paragraphs:
    for r in para.runs:
        if r.font.superscript:
            sup += 1
print("段落数:", len(lines), "总字符:", len(txt), "上标run数:", sup)
print("含'（文献':", txt.count("（文献"), "含'et al'正文:", txt.count("et al"), "含'[1]':", txt.count("[1]"))
