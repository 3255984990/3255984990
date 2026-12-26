# -*- coding: utf-8 -*-
from docx import Document
from docx.oxml.ns import qn
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)

def is_heading(para):
    for r in para.runs:
        rPr = r._element.rPr
        if rPr is not None and rPr.rFonts is not None:
            if rPr.rFonts.get(qn('w:eastAsia')) == '黑体':
                return True
    return False

print("=== 所有标题 ===")
for i, para in enumerate(d.paragraphs):
    if is_heading(para) and para.text.strip():
        print(i, "|", para.text)

# 删掉立项依据标题后的括号解释
done = False
for para in d.paragraphs:
    if para.text.strip().startswith("二、立项依据") and "（" in para.text:
        for r in para.runs:
            if "（课题的科学意义；国内外研究概况、水平和发展趋势；应用前景）" in r.text:
                r.text = r.text.replace("（课题的科学意义；国内外研究概况、水平和发展趋势；应用前景）", "")
                done = True
        break
d.save(p)
print("\n改了吗:", done)

d2 = Document(p)
for para in d2.paragraphs:
    if para.text.strip().startswith("二、立项依据"):
        print("现在:", para.text)
