# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)

reps = [
    ("只有 12 个虚拟通道", "仅有 12 个虚拟通道"),
    ("后面的对比才有意义", "后续的对比才有意义"),
]
for old, new in reps:
    for para in d.paragraphs:
        for r in para.runs:
            if old in r.text:
                r.text = r.text.replace(old, new)
d.save(p)

# 重新扫描，结果写到 UTF-8 文件
d2 = Document(p)
txt = "\n".join(x.text for x in d2.paragraphs)
words = ["拿到","用得","跑通","吃透","搬到","变成","两条腿","兜底","绕开","跟进","取法","串起来","也能用","嵌进","只有","做文章","搞定","眼下","这个","这套","那边","换个","好几个","挺","其实","来说","而且","此外","方面","进行","开展"]
lines = []
for w in words:
    n = txt.count(w)
    if n:
        lines.append(w + " : " + str(n))
open("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/scan_result.txt","w",encoding="utf-8").write("\n".join(lines))
print("scan done, found", len(lines), "words")
