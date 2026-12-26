# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)

# 删除封面上的"指导教师：______"整行（只匹配带冒号的，避免误删"八、指导教师意见"标题）
deleted = False
for para in list(d.paragraphs):
    if "指导教师：" in para.text:
        para._element.getparent().remove(para._element)
        deleted = True
        break

d.save(p)
print("deleted 指导教师行:", deleted)

# 验证封面当前内容（前 20 段）
d2 = Document(p)
print("=== 封面段落 ===")
for para in d2.paragraphs[:20]:
    if para.text.strip():
        print(" ", para.text)
