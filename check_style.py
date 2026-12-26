# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)
txt = "\n".join(x.text for x in d.paragraphs)
pats = ["不是", "而是", "一方面", "另一方面", "此外", "同时", "并且", "而且", "赋能", "助力", "深度融合", "一体化", "显著", "值得一提的是", "众所周知", "总的来说", "综上所述"]
for pat in pats:
    n = txt.count(pat)
    if n > 0:
        # print first occurrence context
        i = txt.find(pat)
        print(pat, ":", n, "次 |", txt[max(0,i-12):i+16].replace("\n"," "))
print("--- 连续排比检查（其一是/其一/其二） ---")
for pat in ["其一", "其二", "其三", "其四", "其五", "其六"]:
    print(pat, txt.count(pat))
