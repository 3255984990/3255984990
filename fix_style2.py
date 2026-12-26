# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)

new_p25 = "本课题围绕复杂场景下毫米波雷达的精准成像和三维重构展开，研究数据采集、成像、点云增强和三维重建这几个关键环节。把这个链条做通，能为低成本、全天候的三维感知提供一条可落地的技术路径，作为相机和激光雷达之外的补充；它依赖的信号处理与深度学习相结合的思路，对近场成像、非视距成像这些毫米波雷达长期没有解决好的问题也有参考价值。"

fixed = 0
for para in d.paragraphs:
    if para.text.startswith("本课题围绕复杂场景下毫米波雷达的精准成像"):
        for r in para.runs:
            r.text = ""
        para.runs[0].text = new_p25
        fixed += 1
    for r in para.runs:
        if "作者同时发布了 RadarEyes 数据集" in r.text:
            r.text = r.text.replace("作者同时发布了 RadarEyes 数据集", "作者还发布了 RadarEyes 数据集")
            fixed += 1

d.save(p)
print("fixed paragraphs/runs:", fixed)

d2 = Document(p)
txt = "\n".join(x.text for x in d2.paragraphs)
print("一方面:", txt.count("一方面"), "另一方面:", txt.count("另一方面"), "同时:", txt.count("同时"))
