# -*- coding: utf-8 -*-
"""Assemble the molybdenum homework compilation DOCX."""

from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.table import WD_ROW_HEIGHT_RULE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

import docx_helpers as H
from docx_helpers import (setup_document, setup_header_footer, h1, h2, h3,
                          body, bullet, question_box, table_block, page_break,
                          set_run_font, NAVY, TEAL, GRAY, MUTED, BODY,
                          SONG, HEI, KAI, _p_border, _cell_shade,
                          _table_borders, _cell_margins, _fixed_layout)
import content_a
import content_b

CN = "一二三四五六七八"
PAGES = [3, 7, 11, 15, 19, 23, 27, 33]
TITLES = [
    "钼的战略金属属性与资源安全利用",
    "钼的植物生理功能及其农业价值",
    "钼对藻类生长的影响及其生态调控",
    "新西兰牧场的钼需求、动物健康与诊断",
    "油菜冻后缺素诊断与应急解决方案",
    "抗逆功能性肥料的研发思路与技术方案",
    "高钼耕地的人体健康风险评估与监管应对",
    "富钼功能性农产品的开发流程与品牌策略",
]


def split_sections(blocks):
    out, cur = [], []
    for blk in blocks:
        if blk[0] == "sec":
            out.append(cur)
            cur = []
        else:
            cur.append(blk)
    out.append(cur)
    return out


def centered(doc, text, size, color, bold=False, space_before=0,
             space_after=0, font=HEI, spacing=None, line=1.0):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = line
    pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, font, font, size, bold=bold, color=color)
    if spacing:
        rPr = r._element.get_or_add_rPr()
        sp = OxmlElement("w:spacing")
        sp.set(qn("w:val"), str(spacing))
        rPr.append(sp)
    return p


def short_rule(doc, width_cm, color="2B6F7E", sz=8, space_before=10, space_after=10):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = 1.0
    pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    el = OxmlElement("w:bottom")
    el.set(qn("w:val"), "single")
    el.set(qn("w:sz"), str(sz))
    el.set(qn("w:space"), "1")
    el.set(qn("w:color"), color)
    pBdr.append(el)
    pPr.append(pBdr)
    ind = OxmlElement("w:ind")
    ind.set(qn("w:left"), str(int((21.0 - 5.6 - width_cm) / 2 * 567)))
    ind.set(qn("w:right"), str(int((21.0 - 5.6 - width_cm) / 2 * 567)))
    pPr.append(ind)
    r = p.add_run(" ")
    set_run_font(r, SONG, SONG, 1, color=NAVY)
    return p


def molybdenum_tile(doc, side_cm=3.0):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _fixed_layout(table)
    row = table.rows[0]
    row.height = Cm(side_cm)
    row.height_rule = WD_ROW_HEIGHT_RULE.EXACTLY
    table.columns[0].width = Cm(side_cm)
    cell = row.cells[0]
    cell.width = Cm(side_cm)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    _cell_shade(cell, "FAFCFD")
    tblPr = table._tbl.tblPr
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(int(side_cm * 567)))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "12")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "2B6F7E")
        borders.append(el)
    tblPr.append(borders)
    _cell_margins(table, top=60, bottom=60, left=60, right=60)

    p0 = cell.paragraphs[0]
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(0)
    p0.paragraph_format.line_spacing = 1.0
    p0.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r0 = p0.add_run("42")
    set_run_font(r0, "Times New Roman", SONG, 9, color=TEAL)

    p1 = cell.add_paragraph()
    p1.paragraph_format.space_before = Pt(0)
    p1.paragraph_format.space_after = Pt(0)
    p1.paragraph_format.line_spacing = 1.0
    p1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p1.add_run("Mo")
    set_run_font(r1, "Times New Roman", SONG, 26, bold=True, color=NAVY)

    p2 = cell.add_paragraph()
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(0)
    p2.paragraph_format.line_spacing = 1.0
    p2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = p2.add_run("钼　95.95")
    set_run_font(r2, HEI, HEI, 8, color=GRAY)


def build_cover(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(36)
    p.paragraph_format.space_after = Pt(0)

    centered(doc, "《钼——微量元素中闪耀的明星》", 12, TEAL, bold=True,
             space_before=0, space_after=2, font=HEI, spacing=40)

    tile_spacer = doc.add_paragraph()
    tile_spacer.paragraph_format.space_before = Pt(0)
    tile_spacer.paragraph_format.space_after = Pt(0)
    tile_spacer.paragraph_format.line_spacing = 1.0
    set_run_font(tile_spacer.add_run(""), SONG, SONG, 8)

    molybdenum_tile(doc, 3.0)

    centered(doc, "课　堂　作　业　集", 32, NAVY, bold=True,
             space_before=22, space_after=18, spacing=100, line=1.1)

    short_rule(doc, 7.0, color="2B6F7E", sz=8, space_before=22, space_after=26)

    centered(doc, "钼：从战略金属到功能农业", 11.5, MUTED, bold=False,
             space_before=0, space_after=28, font=KAI)

    # fill-in information block
    info = [("姓　　名", "林志"), ("学　　号", "2023307220813"),
            ("学　　院", "工学院"), ("专　　业", "机器人工程"),
            ("班　　级", "机器人2302"), ("日　　期", "2026 年 11 月")]
    table = doc.add_table(rows=len(info), cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _fixed_layout(table)
    widths = [3.0, 6.2]
    H.set_table_widths(table, widths)
    for i, (label, value) in enumerate(info):
        row = table.rows[i]
        row.height = Cm(0.92)
        row.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
        c0, c1 = row.cells
        c0.width = Cm(widths[0])
        c1.width = Cm(widths[1])
        c0.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
        c1.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM

        pa = c0.paragraphs[0]
        pa.paragraph_format.space_before = Pt(0)
        pa.paragraph_format.space_after = Pt(2)
        pa.paragraph_format.line_spacing = 1.0
        pa.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        ra = pa.add_run(label + "：")
        set_run_font(ra, HEI, HEI, 11, color=GRAY)

        pb = c1.paragraphs[0]
        pb.paragraph_format.space_before = Pt(0)
        pb.paragraph_format.space_after = Pt(2)
        pb.paragraph_format.line_spacing = 1.0
        pb.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        rb = pb.add_run(value)
        set_run_font(rb, SONG, SONG, 11, color=GRAY)
        _p_border(pb, "bottom", sz=6, color="9FB0BE", space=1)

    centered(doc, "二〇二六年十一月", 10.5, MUTED, space_before=26,
             space_after=0, font=KAI, spacing=40)


def build_outline(doc):
    title = centered(doc, "目　　录", 22, NAVY, bold=True, space_before=18,
                     space_after=4, spacing=140)
    title.paragraph_format.page_break_before = True
    short_rule(doc, 5.0, color="2B6F7E", sz=6, space_before=6, space_after=18)

    rows = [("作业" + CN[i], TITLES[i], str(PAGES[i])) for i in range(8)]
    rows.append(("附　录", "主要参考文献", "38"))

    table = doc.add_table(rows=len(rows), cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _fixed_layout(table)
    H.set_table_widths(table, [2.9, 10.6, 1.6])
    for i, (label, title_text, page) in enumerate(rows):
        row = table.rows[i]
        row.height = Cm(1.05)
        row.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
        c0, c1, c2 = row.cells
        c0.width = Cm(2.9)
        c1.width = Cm(10.6)
        c2.width = Cm(1.6)
        c0.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        c1.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        c2.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

        pa = c0.paragraphs[0]
        pa.paragraph_format.space_before = Pt(0)
        pa.paragraph_format.space_after = Pt(0)
        pa.paragraph_format.line_spacing = 1.0
        ra = pa.add_run(label)
        set_run_font(ra, HEI, HEI, 11, bold=True, color=TEAL)

        pb = c1.paragraphs[0]
        pb.paragraph_format.space_before = Pt(0)
        pb.paragraph_format.space_after = Pt(0)
        pb.paragraph_format.line_spacing = 1.2
        rb = pb.add_run(title_text)
        set_run_font(rb, SONG, SONG, 11.5, color=BODY)

        pc = c2.paragraphs[0]
        pc.paragraph_format.space_before = Pt(0)
        pc.paragraph_format.space_after = Pt(0)
        pc.paragraph_format.line_spacing = 1.0
        pc.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        rc = pc.add_run(page)
        set_run_font(rc, "Times New Roman", SONG, 10.5, color=MUTED)

    short_rule(doc, 4.0, color="C9D5DF", sz=4, space_before=22, space_after=12)

    note = body(doc, "说明：本作业集按课程布置的八份课堂作业顺序编排，每题先列原题，后附参考答案；"
                     "文中引用的标准、数据与文献截至 2026 年 11 月，"
                     "具体生产应用时请结合当地土壤、气候与品种条件调整。", indent=False)
    note.paragraph_format.space_before = Pt(0)
    note.paragraph_format.line_spacing = 1.4
    for run in note.runs:
        set_run_font(run, SONG, SONG, 9.5, color=MUTED)


def render_blocks(doc, blocks):
    for blk in blocks:
        kind = blk[0]
        if kind == "h2":
            h2(doc, blk[1])
        elif kind == "h3":
            h3(doc, blk[1])
        elif kind == "p":
            body(doc, blk[1])
        elif kind == "b":
            bullet(doc, blk[1])
        elif kind == "t":
            table_block(doc, blk[1], blk[2], blk[3], blk[4])
        elif kind == "pb":
            page_break(doc)


def main():
    doc = setup_document()
    setup_header_footer(doc.sections[0],
                        "《钼——微量元素中闪耀的明星》课堂作业　｜　第 1—8 题参考答案")
    build_cover(doc)
    build_outline(doc)

    sec_a = split_sections(content_a.BLOCKS)
    sec_b = split_sections(content_b.BLOCKS)
    assert len(sec_a) == 4, len(sec_a)
    assert len(sec_b) == 5, len(sec_b)

    questions = [content_a.Q1, content_a.Q2, content_a.Q3, content_a.Q4,
                 content_b.Q5, content_b.Q6, content_b.Q7, content_b.Q8]

    for i in range(8):
        blocks = sec_a[i] if i < 4 else sec_b[i - 4]
        h1(doc, "作业%s　·　QUESTION %02d" % (CN[i], i + 1), TITLES[i])
        question_box(doc, questions[i])
        render_blocks(doc, blocks)

    # references
    h1(doc, "附　录　·　REFERENCES", "主要参考文献")
    ref_blocks = sec_b[4]
    if ref_blocks and ref_blocks[0][0] == "h2":
        ref_blocks = ref_blocks[1:]
    ref_start = len(doc.paragraphs)
    render_blocks(doc, ref_blocks)
    for p in doc.paragraphs[ref_start:]:
        pf = p.paragraph_format
        pf.left_indent = Pt(24)
        pf.first_line_indent = Pt(-24)
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.space_after = Pt(4)

    out = "钼——微量元素中闪耀的明星_课堂作业（第1-8题）.docx"
    H.normalize_schema_order(doc)
    doc.save(out)
    print("saved:", out)


if __name__ == "__main__":
    main()
