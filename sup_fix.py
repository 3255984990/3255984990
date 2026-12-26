# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn

p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)

def cn_font(run, name_cn="宋体", size=12, bold=False):
    run.font.name = "Times New Roman"
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn("w:eastAsia"), name_cn)
    run.font.size = Pt(size)
    run.font.bold = bold

# 作者-年份 -> 上角标编号（对应重排后的参考文献序号）
# (old, sup_text, prefix保留文本, suffix)
conversions = [
    ("（Texas Instruments 2019）", "[9]", "", ""),
    ("(Zhang et al 2025, Peng et al 2025)", "[7,12]", "", ""),
    ("Wang 等（2026）", "[10]", "Wang 等", ""),
    ("(Wang et al 2026)", "[10]", "", ""),
    ("(Geng et al 2024)", "[5]", "", ""),
    ("(Hussein et al 2025)", "[6]", "", ""),
    ("(Dodds et al 2025)", "[4]", "", ""),
    ("（陈锟等 2026）", "[1]", "", ""),
    ("（余亚男等 2024）", "[2]", "", ""),
    ("（张远等 2026）", "[3]", "", ""),
    ("(Zeng et al 2024)", "[11]", "", ""),
    ("(Shi et al 2025)", "[8]", "", ""),
]

count = 0
for old, sup_text, prefix, suffix in conversions:
    for para in d.paragraphs:
        for run in list(para.runs):
            if old in run.text:
                full = run.text
                idx = full.index(old)
                before = full[:idx]
                after = full[idx + len(old):]
                run.text = before + prefix
                # 上标 run
                sup = para.add_run(sup_text)
                cn_font(sup, "宋体", 10.5)
                sup.font.superscript = True
                # 后续 run
                tail = suffix + after
                if tail:
                    af = para.add_run(tail)
                    cn_font(af, "宋体", 12)
                count += 1
                break

d.save(p)
print("上角标替换:", count)
