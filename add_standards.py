# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph

p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)

def cn_font(run, name_cn="宋体", size=12, bold=False):
    run.font.name = "Times New Roman"
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn("w:eastAsia"), name_cn)
    run.font.size = Pt(size)
    run.font.bold = bold

def insert_after(anchor_para, text, size=12, bold=False, font="宋体", indent=True, before=0, after=0):
    new_el = OxmlElement("w:p")
    anchor_para._element.addnext(new_el)
    pp = Paragraph(new_el, anchor_para._parent)
    pp.paragraph_format.line_spacing = 1.5
    pp.paragraph_format.space_before = Pt(before)
    pp.paragraph_format.space_after = Pt(after)
    if indent:
        pp.paragraph_format.first_line_indent = Pt(size * 2)
    r = pp.add_run(text)
    cn_font(r, font, size, bold)
    return pp

def find_para(substr):
    for para in d.paragraphs:
        if substr in para.text:
            return para
    return None

# ---- 1) 拟解决的关键问题（研究内容末尾，四 之前）----
a1 = find_para("前期的重点是先把采集到重构的链路跑通")
if a1 is not None:
    h = insert_after(a1, "（八）拟解决的关键问题", size=12, bold=True, font="黑体", indent=False, before=8, after=4)
    insert_after(h, "围绕上述研究内容，需要解决的关键问题有三处。第一处是遮挡和多径条件下的结构恢复，对应成像环节，需要在缺少直视回波时借助多次反射路径补全几何。第二处是点云密度与虚假点之间的平衡，对应增强环节，提高密度的同时容易引入虚假点，精度和完整性在这里互相冲突。第三处是重构精度与实时性的取舍，对应系统环节，算法复杂度需要和平台算力匹配。这三处贯穿采集、成像、重构和验证的全过程，也是衡量课题完成度的主要标准。")
    print("关键问题 inserted")
else:
    print("ERROR: anchor1 not found")

# ---- 2) 本课题的工作特色（预期成果之后，参考文献之前）----
a2 = find_para("保证成果可复现、可核查")
if a2 is not None:
    h2 = insert_after(a2, "（三）本课题的工作特色", size=12, bold=True, font="黑体", indent=False, before=8, after=4)
    insert_after(h2, "与已有工作相比，本课题把遮挡、多径和非视距这些通常被避开的情形作为研究重点，研究场景聚焦复杂环境。方法上把信号处理和深度学习结合起来，先用物理模型保证可解释性，再用网络处理稀疏点云的补全，兼顾两者长处。验证上建立从仿真到实测的完整链路，评价指标和真值口径在前期统一，结果可复现、可比较。")
    print("工作特色 inserted")
else:
    print("ERROR: anchor2 not found")

# ---- 3) 页脚页码 ----
sec = d.sections[0]
footer = sec.footer
footer.is_linked_to_previous = False
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = fp.add_run()
f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = "PAGE"
f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
run._r.append(f1); run._r.append(it); run._r.append(f2)
cn_font(run, "宋体", 9)
print("页码 added")

d.save(p)
print("SAVED")

# 验证
d2 = Document(p)
txt = "\n".join(x.text for x in d2.paragraphs)
print("含 关键问题:", "拟解决的关键问题" in txt)
print("含 工作特色:", "本课题的工作特色" in txt)
print("含 而是:", "而是" in txt, "| 不是:", "不是" in txt)
