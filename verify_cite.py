# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx")
txt = "\n".join(x.text for x in d.paragraphs)
import re
# 检查是否还有 编号式引用
left = re.findall(r"[（(]文献\s*\d+", txt)
print("残留'（文献N':", len(left), left[:10])
# 打印含作者年份引用的段落
for para in d.paragraphs:
    if any(k in para.text for k in ["2026）","2025)","2024)","2019)","et al","等 20","等（"]):
        print("•", para.text[:110])
