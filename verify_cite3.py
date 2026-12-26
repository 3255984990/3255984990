# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx")
out = []
txt = "\n".join(x.text for x in d.paragraphs)
out.append("残留 编号式引用（文献N）: " + str(txt.count("（文献")) + " 处  |  '文献 ' 出现: " + str(txt.count("文献 ")))
out.append("")
out.append("=== 含 et al / 等（年份）的正文片段 ===")
for para in d.paragraphs:
    t = para.text
    if ("et al" in t) or ("等（" in t) or ("等 20" in t):
        out.append("- " + t[:90])
out.append("")
out.append("=== 参考文献列表 ===")
for para in d.paragraphs:
    t = para.text.strip()
    if t.startswith("[") and len(t) > 3 and t[1].isdigit():
        out.append(t)
open("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/cite_check.txt","w",encoding="utf-8").write("\n".join(out))
print("ok")
