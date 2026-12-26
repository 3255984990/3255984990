# -*- coding: utf-8 -*-
import re
from docx import Document
d = Document("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx")
out = []
txt = "\n".join(x.text for x in d.paragraphs)
left = re.findall(r"[（(]文献\s*\d+", txt)
out.append("残留编号式引用: " + str(len(left)) + " " + str(left))
out.append("")
out.append("=== 正文中的作者-年份引用所在段落 ===")
for para in d.paragraphs:
    if re.search(r"(20(19|24|25|26)\)|et al|等（", para.text):
        out.append("- " + para.text[:100])
out.append("")
out.append("=== 参考文献列表 ===")
for para in d.paragraphs:
    t = para.text.strip()
    if re.match(r"^\[\d+\]", t):
        out.append(t)
open("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/cite_check.txt","w",encoding="utf-8").write("\n".join(out))
print("written")
