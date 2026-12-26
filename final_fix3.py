# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)
reps = [
    ("实测前需要先把真值系统和雷达进行标定", "实测前需要先对真值系统和雷达进行标定"),
    ("直接影响后面评价指标的可信度", "直接影响后续评价指标的可信度"),
]
for old, new in reps:
    for para in d.paragraphs:
        for r in para.runs:
            if old in r.text:
                r.text = r.text.replace(old, new)
d.save(p)
d2 = Document(p)
txt = "\n".join(x.text for x in d2.paragraphs)
print("先把:", txt.count("先把"), "| 后面:", txt.count("后面"), "| 口语残留(看重/弄清/考虑用/缺的正):", txt.count("看重")+txt.count("弄清")+txt.count("考虑用")+txt.count("缺的正"))
