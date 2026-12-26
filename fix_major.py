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
    pp = cell.paragraphs[0]
    pp.alignment = align
    pp.paragraph_format.line_spacing = 1.15
    pp.paragraph_format.space_before = Pt(2)
    pp.paragraph_format.space_after = Pt(2)
    r = pp.add_run(text)
    cn_font(r, "宋体", size, bold)

def borders(table):
    tblPr = table._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top","left","bottom","right","insideH","insideV"):
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "4"); el.set(qn("w:space"), "0"); el.set(qn("w:color"), "000000")
        b.append(el)
    tblPr.append(b)

# ---- 1) 封面：专业改为机器人工程，并在其后插入"班级"行 ----
for para in d.paragraphs:
    if para.text.strip().startswith("专    业"):
        for r in para.runs:
            if "机器人工程2302" in r.text:
                r.text = r.text.replace("机器人工程2302", "机器人工程")
        # 在该段后面插入"班级"行
        newp = OxmlElement("w:p")
        para._element.addnext(newp)
        from docx.text.paragraph import Paragraph
        np = Paragraph(newp, para._parent)
        np.alignment = WD_ALIGN_PARAGRAPH.CENTER
        np.paragraph_format.space_after = Pt(6)
        rr = np.add_run("班    级：  机器人2302")
        cn_font(rr, "宋体", 14)
        break

# ---- 2) 重建基本信息表 ----
old = d.tables[0]
new = d.add_table(rows=4, cols=4)
new.alignment = WD_TABLE_ALIGNMENT.CENTER
borders(new)
w = [Cm(2.6), Cm(5.0), Cm(3.2), Cm(4.7)]
for row in new.rows:
    for i, c in enumerate(row.cells):
        c.width = w[i]

set_cell(new.cell(0,0), "题    目", bold=True)
set_cell(new.cell(0,1), "基于毫米波雷达精准成像的复杂场景三维重构技术开发")
new.cell(0,1).merge(new.cell(0,3))

set_cell(new.cell(1,0), "姓    名", bold=True); set_cell(new.cell(1,1), "林  志")
set_cell(new.cell(1,2), "学    号", bold=True); set_cell(new.cell(1,3), "2023307220813")

set_cell(new.cell(2,0), "专    业", bold=True); set_cell(new.cell(2,1), "机器人工程")
set_cell(new.cell(2,2), "班    级", bold=True); set_cell(new.cell(2,3), "机器人2302")

set_cell(new.cell(3,0), "课题来源", bold=True); set_cell(new.cell(3,1), "教师科研项目（以系统填报为准）")
set_cell(new.cell(3,2), "依托项目名称", bold=True); set_cell(new.cell(3,3), "____________")

old._element.addprevious(new._element)
old._element.getparent().remove(old._element)

d.save(p)
print("done")

# 验证
d2 = Document(p)
t0 = d2.tables[0]
txt = "\n".join(c.text for row in t0.rows for c in row.cells)
print("表格含 机器人工程:", "机器人工程" in txt, "| 机器人2302:", "机器人2302" in txt)
print("表格含 学号:", "2023307220813" in txt)
cov = "\n".join(x.text for x in d2.paragraphs[:15])
print("封面含 专业-机器人工程:", "专    业：  机器人工程" in cov.replace(" ",""))
print("封面含 班级:", "班    级" in cov)
print("封面残留 机器人工程2302(连写):", "机器人工程2302" in cov)
