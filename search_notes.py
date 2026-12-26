# -*- coding: utf-8 -*-
from docx import Document
import re
files = [
    "C:/Users/Administrator/Desktop/开题报告_顺序编码版.docx",
    "C:/Users/Administrator/Desktop/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx",
]
for f in files:
    try:
        d = Document(f)
    except Exception as e:
        print("无法读取", f, e)
        continue
    print("==== ", f.split("/")[-1], " ====")
    for i, para in enumerate(d.paragraphs):
        t = para.text
        if any(k in t for k in ["引自","原始文献","数据来源","来源","合成","示意","占位"]):
            print(i, "|", t[:120])
    print()
