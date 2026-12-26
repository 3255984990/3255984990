# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx")
lines = [x.text.strip() for x in d.paragraphs if x.text.strip()]
open("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/final_text.txt","w",encoding="utf-8").write("\n".join(lines))
txt = "\n".join(lines)
print("lines:", len(lines), "chars:", len(txt))
# 残留口语化词扫描
for w in ["拿到","用得","跑通","吃透","搬到","变成","两条腿","兜底","绕开","跟进","取法","串起来","也能用","嵌进","只有","做文章","搞定","眼下","这个","这套","那边","几个环节","换个","好多","挺","其实","来说"]:
    n = txt.count(w)
    if n: print("  残留", w, ":", n)
