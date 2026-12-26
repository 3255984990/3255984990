# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx")
lines = [x.text.strip() for x in d.paragraphs if x.text.strip()]
open("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/cur.txt","w",encoding="utf-8").write("\n".join(lines))
print("lines:", len(lines))
