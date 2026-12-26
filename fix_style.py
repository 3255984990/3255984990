# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)
reps = [
    ("把这个链条做通，一方面为", "把这个链条做通，能为"),
    ("；另一方面，它所依赖的", "；它依赖的"),
    ("作者同时发布了 RadarEyes 数据集", "作者还发布了 RadarEyes 数据集"),
]
changed = 0
for para in d.paragraphs:
    for r in para.runs:
        for old, new in reps:
            if old in r.text:
                r.text = r.text.replace(old, new)
                changed += 1
d.save(p)
print("changed:", changed)
# verify
d2 = Document(p)
txt = "\n".join(x.text for x in d2.paragraphs)
print("一方面 remaining:", txt.count("一方面"), "| 另一方面 remaining:", txt.count("另一方面"))
