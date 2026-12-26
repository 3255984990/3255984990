# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)
body = "\n".join(x.text for x in d.paragraphs)
tbl = "\n".join(c.text for t in d.tables for row in t.rows for c in row.cells)
total = body + tbl
cn = sum(1 for ch in total if '\u4e00' <= ch <= '\u9fff')
en = sum(1 for ch in total if ch.isascii() and ch.isalnum())
print("总字符(含标点空格):", len(total))
print("中文字符数:", cn)
print("英文字母数字:", en)
print("段落数:", len(d.paragraphs), "表格数:", len(d.tables), "图片数:", len(d.inline_shapes))
