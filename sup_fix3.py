# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn

src = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
dst = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/tmp_sup2.docx"
d = Document(src)

def cn_font(run, name_cn="宋体", size=12, bold=False):
    run.font.name = "Times New Roman"
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn("w:eastAsia"), name_cn)
    run.font.size = Pt(size)
    run.font.bold = bold

conversions = [
    ("(Texas Instruments 2019)", "[9]", ""),
    ("(Zhang et al 2025, Peng et al 2025)", "[7,12]", ""),
    ("Wang 等（2026）", "[10]", "Wang 等"),
    ("(Wang et al 2026)", "[10]", ""),
    ("(Geng et al 2024)", "[5]", ""),
    ("(Hussein et al 2025)", "[6]", ""),
    ("(Dodds et al 2025)", "[4]", ""),
    ("（陈锟等 2026）", "[1]", ""),
    ("（余亚男等 2024）", "[2]", ""),
    ("（张远等 2026）", "[3]", ""),
    ("(Zeng et al 2024)", "[11]", ""),
    ("(Shi et al 2025)", "[8]", ""),
]

def add_normal(para, text):
    r = para.add_run(text)
    cn_font(r, "宋体", 12)

def add_sup(para, text):
    r = para.add_run(text)
    cn_font(r, "宋体", 10.5)
    r.font.superscript = True

def process_para(para):
    full = "".join(r.text for r in para.runs)
    hits = []
    for old, sup, prefix in conversions:
        start = 0
        while True:
            i = full.find(old, start)
            if i == -1:
                break
            hits.append((i, i + len(old), sup, prefix))
            start = i + 1
    if not hits:
        return False
    hits.sort(key=lambda x: x[0])
    for r in list(para.runs):
        r._element.getparent().remove(r._element)
    pos = 0
    for (s, e, sup, prefix) in hits:
        if pos < s:
            add_normal(para, full[pos:s])
        if prefix:
            add_normal(para, prefix)
        add_sup(para, sup)
        pos = e
    if pos < len(full):
        add_normal(para, full[pos:])
    return True

count = 0
for para in d.paragraphs:
    if process_para(para):
        count += 1

d.save(dst)
print("处理段落数:", count)

# 验证
d2 = Document(dst)
sup_n = 0
for para in d2.paragraphs:
    for r in para.runs:
        if r.font.superscript:
            sup_n += 1
txt = "\n".join(x.text for x in d2.paragraphs)
print("上标 run 数:", sup_n)
print("残留 et al(正文):", txt.count("et al"))
print("残留 (Texas:", txt.count("(Texas"))
print("残留 （陈锟等 20:", txt.count("（陈锟等 20"))
