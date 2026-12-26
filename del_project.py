# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)
t = d.tables[0]

# 清空"依托项目名称"标签和值，再把"课题来源"的值合并到整行
t.cell(3,2).text = ""
t.cell(3,3).text = ""
t.cell(3,1).merge(t.cell(3,3))

d.save(p)
print("deleted 依托项目名称")

# 验证
d2 = Document(p)
t0 = d2.tables[0]
for row in t0.rows:
    print(" | ".join(c.text for c in row.cells))
