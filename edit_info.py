# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)

def cn_font(run, name_cn="宋体", size=12, bold=False):
    run.font.name = "Times New Roman"
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn("w:eastAsia"), name_cn)
    run.font.size = Pt(size)
    run.font.bold = bold

def set_cell(cell, text, size=10.5, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT):
    cell.text = ""
    p2 = cell.paragraphs[0]
    p2.alignment = align
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_before = Pt(2)
    p2.paragraph_format.space_after = Pt(2)
    r = p2.add_run(text)
    cn_font(r, "宋体", size, bold)

def borders(table):
    tblPr = table._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top","left","bottom","right","insideH","insideV"):
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "4"); el.set(qn("w:space"), "0"); el.set(qn("w:color"), "000000")
        b.append(el)
    tblPr.append(b)

# 1) 封面专业改
for para in d.paragraphs:
    if "机械工程（机械 2308）" in para.text:
        for r in para.runs:
            if "机械工程（机械 2308）" in r.text:
                r.text = r.text.replace("机械工程（机械 2308）", "机器人工程2302")
        break

# 2) 重建基本信息表（去掉 指导教师/工号/职称）
old = d.tables[0]
new = d.add_table(rows=4, cols=4)
new.alignment = WD_TABLE_ALIGNMENT.CENTER
borders(new)
w = [Cm(2.8), Cm(5.0), Cm(2.8), Cm(4.9)]
for row in new.rows:
    for i, c in enumerate(row.cells):
        c.width = w[i]

set_cell(new.cell(0,0), "题    目", bold=True)
set_cell(new.cell(0,1), "基于毫米波雷达精准成像的复杂场景三维重构技术开发")
new.cell(0,1).merge(new.cell(0,3))

set_cell(new.cell(1,0), "姓    名", bold=True); set_cell(new.cell(1,1), "林  志")
set_cell(new.cell(1,2), "学    号", bold=True); set_cell(new.cell(1,3), "____________")

set_cell(new.cell(2,0), "专    业", bold=True); set_cell(new.cell(2,1), "机器人工程2302")
set_cell(new.cell(2,2), "课题来源", bold=True); set_cell(new.cell(2,3), "教师科研项目（以系统填报为准）")

set_cell(new.cell(3,0), "依托或参加教师科研项目名称", bold=True)
set_cell(new.cell(3,1), "____________")
new.cell(3,1).merge(new.cell(3,3))

# 移动新表到旧表位置，再删旧表
old._element.addprevious(new._element)
old._element.getparent().remove(old._element)

d.save(p)
print("done")

# 验证
d2 = Document(p)
t0 = d2.tables[0]
txt = "\n".join(c.text for row in t0.rows for c in row.cells)
print("table含 指导教师:", "指导教师" in txt, "| 工号:", "工号" in txt, "| 职称:", "职称" in txt)
print("table含 机器人工程2302:", "机器人工程2302" in txt)
cov = "\n".join(x.text for x in d2.paragraphs[:20])
print("封面专业已改:", "机器人工程2302" in cov, "| 残留机械2308:", "机械 2308" in cov)
print("tables:", len(d2.tables), "images:", len(d2.inline_shapes))
