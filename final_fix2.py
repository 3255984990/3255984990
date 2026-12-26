# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)
reps = [
    ("能把稀疏点云变成可用三维结构的方法", "能将稀疏点云转化为可用三维结构的方法"),
    ("形状重建把离散点变成连续的表面或网格", "形状重建将离散点转化为连续的表面或网格"),
    ("这也是本课题要补上的一环", "这也是本课题需要补全的环节"),
]
for old, new in reps:
    for para in d.paragraphs:
        for r in para.runs:
            if old in r.text:
                r.text = r.text.replace(old, new)
d.save(p)

d2 = Document(p)
txt = "\n".join(x.text for x in d2.paragraphs)
print("变成:", txt.count("变成"))
# 最终 AI 痕迹扫描
for w in ["不是","而是","一方面","另一方面","赋能","助力","深度融合","显著","综上所述","众所周知","一是","二是","三是","四是","五是","六是"]:
    n = txt.count(w)
    if n: print("AI痕迹", w, ":", n)
print("clean check done")
