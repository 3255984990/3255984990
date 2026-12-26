# -*- coding: utf-8 -*-
"""Shared styling helpers for the molybdenum homework compilation."""

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ---------------------------------------------------------------- palette
NAVY = RGBColor(0x1F, 0x3A, 0x59)
TEAL = RGBColor(0x2B, 0x6F, 0x7E)
BODY = RGBColor(0x1A, 0x1A, 0x1A)
GRAY = RGBColor(0x55, 0x5F, 0x68)
MUTED = RGBColor(0x7A, 0x86, 0x90)

SONG = "宋体"
HEI = "黑体"
KAI = "楷体"

BODY_PT = 12          # 小四
TABLE_PT = 10.5       # 五号
TEXT_WIDTH_CM = 15.4


# ---------------------------------------------------------------- fonts
def set_run_font(run, ascii_name=SONG, ea_name=SONG, size=BODY_PT,
                 bold=False, color=BODY, italic=False):
    run.font.name = ascii_name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = color
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), ascii_name)
    rFonts.set(qn("w:hAnsi"), ascii_name)
    rFonts.set(qn("w:eastAsia"), ea_name)
    rFonts.set(qn("w:cs"), ascii_name)


def set_style_font(style, ascii_name=SONG, ea_name=SONG, size=BODY_PT,
                   bold=False, color=BODY):
    style.font.name = ascii_name
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = color
    rPr = style.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), ascii_name)
    rFonts.set(qn("w:hAnsi"), ascii_name)
    rFonts.set(qn("w:eastAsia"), ea_name)
    rFonts.set(qn("w:cs"), ascii_name)


# ---------------------------------------------------------------- runs
def add_rich_text(paragraph, text, size=BODY_PT, color=BODY,
                  ascii_name=SONG, ea_name=SONG):
    """Supports **bold** inline markers."""
    parts = text.split("**")
    for idx, part in enumerate(parts):
        if not part:
            continue
        run = paragraph.add_run(part)
        set_run_font(run, ascii_name, ea_name, size,
                     bold=(idx % 2 == 1), color=color)


# ---------------------------------------------------------------- borders
def _p_border(paragraph, edge="bottom", sz=8, color="2B6F7E", space=4):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = pPr.find(qn("w:pBdr"))
    if pBdr is None:
        pBdr = OxmlElement("w:pBdr")
        pPr.append(pBdr)
    el = OxmlElement("w:" + edge)
    el.set(qn("w:val"), "single")
    el.set(qn("w:sz"), str(sz))
    el.set(qn("w:space"), str(space))
    el.set(qn("w:color"), color)
    pBdr.append(el)


def _cell_shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def _table_borders(table, color="C3CFDB", sz=6, inside=True):
    tblPr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    edges = ["top", "left", "bottom", "right"]
    if inside:
        edges += ["insideH", "insideV"]
    for edge in edges:
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        borders.append(el)
    tblPr.append(borders)


def _cell_margins(table, top=60, bottom=60, left=100, right=100):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for side, w in (("top", top), ("left", left),
                    ("bottom", bottom), ("right", right)):
        e = OxmlElement("w:" + side)
        e.set(qn("w:w"), str(w))
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    tblPr.append(mar)


def _repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def _cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:cantSplit")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def _fixed_layout(table):
    tblPr = table._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)


def set_table_widths(table, widths_cm):
    """Set the tblGrid columns and total table width (twips)."""
    total = sum(widths_cm)
    tblPr = table._tbl.tblPr
    for el in tblPr.findall(qn("w:tblW")):
        tblPr.remove(el)
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(int(total * 567)))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)
    for i, w in enumerate(widths_cm):
        table.columns[i].width = Cm(w)


# ---------------------------------------------------------------- schema order
_ORDERS = {
    "pPr": ["pStyle", "keepNext", "keepLines", "pageBreakBefore", "framePr",
            "widowControl", "numPr", "suppressLineNumbers", "pBdr", "shd",
            "tabs", "suppressAutoHyphens", "kinsoku", "wordWrap",
            "overflowPunct", "topLinePunct", "autoSpaceDE", "autoSpaceDN",
            "bidi", "adjustRightInd", "snapToGrid", "spacing", "ind",
            "contextualSpacing", "mirrorIndents", "suppressOverlap", "jc",
            "textDirection", "textAlignment", "textboxTightWrap",
            "outlineLvl", "divId", "cnfStyle", "rPr", "sectPr", "pPrChange"],
    "rPr": ["rStyle", "rFonts", "b", "bCs", "i", "iCs", "caps", "smallCaps",
            "strike", "dstrike", "outline", "shadow", "emboss", "imprint",
            "noProof", "snapToGrid", "vanish", "webHidden", "color",
            "spacing", "w", "kern", "position", "sz", "szCs", "highlight",
            "u", "effect", "bdr", "shd", "fitText", "vertAlign", "rtl", "cs",
            "em", "lang", "eastAsianLayout", "specVanish", "oMath"],
    "tcPr": ["cnfStyle", "tcW", "gridSpan", "hMerge", "vMerge", "tcBorders",
             "shd", "noWrap", "tcMar", "textDirection", "tcFitText", "vAlign",
             "hideMark", "headers", "cellIns", "cellDel", "cellMerge",
             "tcPrChange"],
    "trPr": ["cnfStyle", "divId", "gridBefore", "gridAfter", "wBefore",
             "wAfter", "cantSplit", "trHeight", "tblHeader", "tblCellSpacing",
             "jc", "hidden", "ins", "del", "trPrChange"],
    "tblPr": ["tblStyle", "tblpPr", "tblOverlap", "bidiVisual",
              "tblStyleRowBandSize", "tblStyleColBandSize", "tblW", "jc",
              "tblCellSpacing", "tblInd", "tblBorders", "shd", "tblLayout",
              "tblCellMar", "tblLook", "tblCaption", "tblDescription",
              "tblPrChange"],
}


def _sort_children(el, order):
    children = list(el)
    def key(child):
        tag = child.tag.split("}")[-1]
        return order.index(tag) if tag in order else len(order)
    ordered = sorted(children, key=key)
    if ordered == children:
        return
    for child in children:
        el.remove(child)
    for child in ordered:
        el.append(child)


def normalize_schema_order(doc):
    """Reorder property children to the OOXML schema sequence (Word is strict)."""
    from docx.oxml.ns import qn as _qn

    def sweep(root):
        for name, order in _ORDERS.items():
            for el in root.iter(_qn("w:" + name)):
                _sort_children(el, order)

    sweep(doc.element.body)
    for section in doc.sections:
        for part in (section.header, section.footer):
            try:
                if not part.is_linked_to_previous:
                    sweep(part._element)
            except Exception:
                pass


# ---------------------------------------------------------------- blocks
def page_break(doc):
    """Start the next paragraph on a new page without inserting a blank line."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.page_break_before = True
    set_run_font(p.add_run(""), SONG, SONG, 1)


def kicker(doc, text, size=10.5, color=TEAL, space_before=0, space_after=2):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = 1.0
    run = p.add_run(text)
    set_run_font(run, HEI, HEI, size, bold=True, color=color)
    rPr = run._element.get_or_add_rPr()
    sp = OxmlElement("w:spacing")
    sp.set(qn("w:val"), "60")
    rPr.append(sp)
    return p


def h1(doc, number_label, title, new_page=True):
    kp = kicker(doc, number_label, size=11, space_before=6, space_after=6)
    if new_page:
        kp.paragraph_format.page_break_before = True
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(10)
    pf.line_spacing = 1.25
    pf.keep_with_next = True
    run = p.add_run(title)
    set_run_font(run, HEI, HEI, 19, bold=True, color=NAVY)

    rule = doc.add_paragraph()
    rule.paragraph_format.space_before = Pt(0)
    rule.paragraph_format.space_after = Pt(14)
    rule.paragraph_format.line_spacing = 1.0
    r = rule.add_run(" ")
    set_run_font(r, SONG, SONG, 1, color=NAVY)
    _p_border(rule, "bottom", sz=12, color="2B6F7E", space=1)


def h2(doc, text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(14)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.3
    pf.keep_with_next = True
    pf.left_indent = Pt(9)
    run = p.add_run(text)
    set_run_font(run, HEI, HEI, 13.5, bold=True, color=NAVY)
    _p_border(p, "left", sz=18, color="2B6F7E", space=7)


def h3(doc, text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(9)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.4
    pf.keep_with_next = True
    run = p.add_run(text)
    set_run_font(run, HEI, HEI, 12, bold=True, color=TEAL)


def body(doc, text, indent=True, space_after=3, align="justify"):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(space_after)
    pf.line_spacing = 1.5
    if indent:
        pf.first_line_indent = Pt(BODY_PT * 2)
    pf.alignment = (WD_ALIGN_PARAGRAPH.JUSTIFY if align == "justify"
                    else WD_ALIGN_PARAGRAPH.LEFT)
    add_rich_text(p, text)
    return p


def bullet(doc, text, level=0):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(2)
    pf.line_spacing = 1.5
    pf.left_indent = Pt(18 + 18 * level)
    pf.first_line_indent = Pt(-9)
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = p.add_run("· ")
    set_run_font(run, SONG, SONG, BODY_PT, color=TEAL)
    add_rich_text(p, text)
    return p


def question_box(doc, text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _fixed_layout(table)
    cell = table.cell(0, 0)
    cell.width = Cm(TEXT_WIDTH_CM)
    _cell_shade(cell, "F3F6F8")
    _cell_margins(table, top=120, bottom=120, left=200, right=180)
    tblPr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge, sz, col in (("top", 4, "D8E0E6"), ("bottom", 4, "D8E0E6"),
                          ("right", 4, "D8E0E6"), ("left", 24, "2B6F7E")):
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), col)
        borders.append(el)
    tblPr.append(borders)

    p0 = cell.paragraphs[0]
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(3)
    p0.paragraph_format.line_spacing = 1.0
    r0 = p0.add_run("题　目")
    set_run_font(r0, HEI, HEI, 10, bold=True, color=TEAL)
    rPr = r0._element.get_or_add_rPr()
    sp = OxmlElement("w:spacing")
    sp.set(qn("w:val"), "40")
    rPr.append(sp)

    p1 = cell.add_paragraph()
    p1.paragraph_format.space_before = Pt(0)
    p1.paragraph_format.space_after = Pt(0)
    p1.paragraph_format.line_spacing = 1.4
    p1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_rich_text(p1, text, size=11, color=RGBColor(0x22, 0x2A, 0x30),
                  ascii_name="Times New Roman", ea_name=KAI)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(0)
    spacer.paragraph_format.line_spacing = 1.0
    set_run_font(spacer.add_run(""), SONG, SONG, 6)


def table_block(doc, caption, header, rows, widths, font_pt=TABLE_PT):
    if caption:
        cap = doc.add_paragraph()
        cap.paragraph_format.space_before = Pt(10)
        cap.paragraph_format.space_after = Pt(3)
        cap.paragraph_format.line_spacing = 1.0
        cap.paragraph_format.keep_with_next = True
        r = cap.add_run(caption)
        set_run_font(r, HEI, HEI, 10, bold=True, color=GRAY)

    table = doc.add_table(rows=len(rows) + 1, cols=len(header))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _fixed_layout(table)
    set_table_widths(table, widths)
    _table_borders(table, color="C9D5DF", sz=6)
    _cell_margins(table, top=70, bottom=70, left=110, right=110)

    # header
    hdr = table.rows[0]
    _repeat_header(hdr)
    _cant_split(hdr)
    for i, text in enumerate(header):
        cell = hdr.cells[i]
        cell.width = Cm(widths[i])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        _cell_shade(cell, "E4EDF3")
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(text)
        set_run_font(r, HEI, HEI, font_pt, bold=True, color=NAVY)

    # body
    for ridx, row in enumerate(rows):
        tr = table.rows[ridx + 1]
        _cant_split(tr)
        for cidx, text in enumerate(row):
            cell = tr.cells[cidx]
            cell.width = Cm(widths[cidx])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if ridx % 2 == 1:
                _cell_shade(cell, "F8FAFC")
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.alignment = (WD_ALIGN_PARAGRAPH.CENTER
                                            if cidx == 0 and len(text) <= 8
                                            else WD_ALIGN_PARAGRAPH.LEFT)
            add_rich_text(p, text, size=font_pt, color=BODY,
                          ascii_name="Times New Roman", ea_name=SONG)

    tail = doc.add_paragraph()
    tail.paragraph_format.space_before = Pt(0)
    tail.paragraph_format.space_after = Pt(0)
    tail.paragraph_format.line_spacing = 1.0
    set_run_font(tail.add_run(""), SONG, SONG, 6)


# ---------------------------------------------------------------- header / footer
def add_field(paragraph, instr, size=9, color=MUTED, bold=False):
    run = paragraph.add_run()
    set_run_font(run, "Times New Roman", SONG, size, bold=bold, color=color)
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr_el = OxmlElement("w:instrText")
    instr_el.set(qn("xml:space"), "preserve")
    instr_el.text = instr
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    txt = OxmlElement("w:t")
    txt.text = "1"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr_el)
    run._r.append(fld_sep)
    run._r.append(txt)
    run._r.append(fld_end)


def setup_header_footer(section, header_text):
    section.different_first_page_header_footer = True

    hp = section.header.paragraphs[0]
    hp.paragraph_format.space_after = Pt(2)
    hp.paragraph_format.line_spacing = 1.0
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hr = hp.add_run(header_text)
    set_run_font(hr, HEI, HEI, 8.5, color=MUTED)
    _p_border(hp, "bottom", sz=4, color="C9D5DF", space=2)

    fp = section.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp.paragraph_format.space_before = Pt(2)
    fp.paragraph_format.line_spacing = 1.0
    r1 = fp.add_run("— ")
    set_run_font(r1, "Times New Roman", SONG, 9, color=MUTED)
    add_field(fp, " PAGE ")
    r2 = fp.add_run(" —")
    set_run_font(r2, "Times New Roman", SONG, 9, color=MUTED)


def setup_document():
    doc = Document()
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.4)
    section.left_margin = Cm(2.8)
    section.right_margin = Cm(2.8)
    section.header_distance = Cm(1.3)
    section.footer_distance = Cm(1.2)

    normal = doc.styles["Normal"]
    set_style_font(normal, "Times New Roman", SONG, BODY_PT, color=BODY)
    pf = normal.paragraph_format
    pf.line_spacing = 1.5
    pf.space_after = Pt(3)
    pf.space_before = Pt(0)

    for name, size, color in (("Heading 1", 19, NAVY),
                              ("Heading 2", 13.5, NAVY),
                              ("Heading 3", 12, TEAL)):
        try:
            st = doc.styles[name]
            set_style_font(st, HEI, HEI, size, bold=True, color=color)
        except KeyError:
            pass

    props = doc.core_properties
    props.title = "《钼——微量元素中闪耀的明星》课堂作业"
    props.subject = "第1—8题 参考答案"
    props.author = ""
    props.keywords = "钼; 微量元素; 战略金属; 植物营养; 土壤污染; 功能农业"
    return doc
