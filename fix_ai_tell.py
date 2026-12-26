# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)

print("===== context check =====")
for para in d.paragraphs:
    t = para.text
    if any(w in t for w in ["最后", "同时", "从而", "而且"]):
        print("-", t[:120])
        print()

def rep(old, new):
    for para in d.paragraphs:
        for r in para.runs:
            if old in r.text:
                r.text = r.text.replace(old, new)
                return True
    return False

r1 = rep("依次推进，形成闭环，见图 4", "依次推进，见图 4")
r2a = rep("梳理时特别关注两点。一是", "梳理时有两处需要特别留意。一处是")
r2b = rep("。二是各方法对数据和算力的要求", "。另一处是各方法对数据和算力的要求")
r3 = rep("数据与评价层面也在逐步规范化", "数据与评价的做法也在逐步完善")

d.save(p)
print("===== results =====")
print("闭环:", r1, "| 一是:", r2a, "| 二是:", r2b, "| 规范化:", r3)

d2 = Document(p)
txt = "\n".join(x.text for x in d2.paragraphs)
for w in ["闭环","规范化","一是","二是","三是","四是","五是","六是"]:
    print("  remain", w, ":", txt.count(w))
