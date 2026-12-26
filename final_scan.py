# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx")
txt = "\n".join(x.text for x in d.paragraphs)
for w in ["不是","而是","一方面","另一方面","赋能","助力","深度融合","显著","综上所述","众所周知","一是","二是","三是","四是","五是","六是"]:
    n = txt.count(w)
    if n: print(w, ":", n)
