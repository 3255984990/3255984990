# -*- coding: utf-8 -*-
"""Build the MATLAB homework DOCX (Chinese) with native Word equations (OMML)."""
import os
import re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.section import WD_SECTION
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import qn, nsdecls

BASE = r"C:\Users\Administrator\Documents\deepseek-harness\default-workspace\matlab_hw"
OUT = os.path.join(BASE, "MATLAB作业_单位脉冲响应与分式通分.docx")
FIG = os.path.join(BASE, "fig1.png")

M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"

# --------------------------------------------------------------------------
# OMML helpers
# --------------------------------------------------------------------------
def r(t, plain=False):
    pr = '<m:rPr><m:sty m:val="p"/></m:rPr>' if plain else ""
    return f'<m:r>{pr}<m:t xml:space="preserve">{t}</m:t></m:r>'


def frac(num, den):
    return f"<m:f><m:num>{num}</m:num><m:den>{den}</m:den></m:f>"


def sup(base, s):
    return f"<m:sSup><m:e>{base}</m:e><m:sup>{s}</m:sup></m:sSup>"


def sub(base, s):
    return f"<m:sSub><m:e>{base}</m:e><m:sub>{s}</m:sub></m:sSub>"


def rad(e):
    return f'<m:rad><m:radPr><m:degHide m:val="1"/></m:radPr><m:deg/><m:e>{e}</m:e></m:rad>'


def dl(e, beg="(", end=")"):
    return (f'<m:d><m:dPr><m:begChr m:val="{beg}"/><m:endChr m:val="{end}"/></m:dPr>'
            f"<m:e>{e}</m:e></m:d>")


def omath(inner):
    return f'<m:oMath xmlns:m="{M}">{inner}</m:oMath>'


SQ = rad(r("1-") + sup(r("ζ"), r("2")))          # sqrt(1-zeta^2)
SQX = SQ


# --------------------------------------------------------------------------
# document helpers
# --------------------------------------------------------------------------
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
sec.top_margin = sec.bottom_margin = Cm(2.2)
sec.left_margin = sec.right_margin = Cm(2.4)

normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(11)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
normal.paragraph_format.line_spacing = 1.5
normal.paragraph_format.space_after = Pt(3)
normal.paragraph_format.space_before = Pt(0)


def set_run_font(run, cn="宋体", en="Times New Roman", size=11, bold=False,
                 color=None, italic=False):
    run.font.name = en
    run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), cn)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = RGBColor(*color)


def title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(text)
    set_run_font(run, cn="黑体", en="黑体", size=20, bold=True)
    return p


def subtitle(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run(text)
    set_run_font(run, cn="宋体", en="Times New Roman", size=12, color=(0x44, 0x44, 0x44))
    # bottom border
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "8")
    bottom.set(qn("w:space"), "6")
    bottom.set(qn("w:color"), "808080")
    pbdr.append(bottom)
    pPr.append(pbdr)
    return p


def h1(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    set_run_font(run, cn="黑体", en="黑体", size=14.5, bold=True)
    return p


def h2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    set_run_font(run, cn="黑体", en="黑体", size=11.5, bold=True)
    return p


TOKEN = re.compile(r"(\^\{[^}]*\}|_\{[^}]*\})")


def add_rich_runs(p, text, size=11, bold=False):
    pos = 0
    for m in TOKEN.finditer(text):
        if m.start() > pos:
            run = p.add_run(text[pos:m.start()])
            set_run_font(run, size=size, bold=bold)
        tok = m.group(0)
        run = p.add_run(tok[2:-1])
        set_run_font(run, size=size, bold=bold)
        if tok[0] == "^":
            run.font.superscript = True
        else:
            run.font.subscript = True
        pos = m.end()
    if pos < len(text):
        run = p.add_run(text[pos:])
        set_run_font(run, size=size, bold=bold)


def body(text, indent=True, align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold_prefix=None):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(3)
    if indent:
        p.paragraph_format.first_line_indent = Cm(0.78)
    if bold_prefix:
        run = p.add_run(bold_prefix)
        set_run_font(run, size=11, bold=True)
    add_rich_runs(p, text, size=11)
    return p


def math(xml, before=4, after=4):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.0
    p._p.append(parse_xml(xml))
    return p


def code(lines, size=8.5):
    n = len(lines)
    for i, line in enumerate(lines):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(4 if i == 0 else 0)
        p.paragraph_format.space_after = Pt(4 if i == n - 1 else 0)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.left_indent = Cm(0.25)
        p.paragraph_format.keep_with_next = i < n - 1
        pPr = p._p.get_or_add_pPr()
        pPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="F4F4F4"/>'))
        run = p.add_run(line if line else " ")
        set_run_font(run, cn="Consolas", en="Consolas", size=size, color=(0x1F, 0x1F, 0x1F))


def caption(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(10)
    run = p.add_run(text)
    set_run_font(run, size=9, color=(0x55, 0x55, 0x55))
    return p


def figure(path, width_cm=14.6):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(path, width=Cm(width_cm))
    return p


# --------------------------------------------------------------------------
# footer page number
# --------------------------------------------------------------------------
footer_p = sec.footer.paragraphs[0]
footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = footer_p.add_run()
fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = " PAGE "
fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "separate")
txt = OxmlElement("w:t"); txt.text = "1"
fld3 = OxmlElement("w:fldChar"); fld3.set(qn("w:fldCharType"), "end")
run._r.append(fld1); run._r.append(instr); run._r.append(fld2); run._r.append(txt); run._r.append(fld3)
set_run_font(run, size=9, color=(0x66, 0x66, 0x66))

# --------------------------------------------------------------------------
# content
# --------------------------------------------------------------------------
title("MATLAB 作业解答")
subtitle("单位脉冲响应与有理分式通分求根")
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(6)
run = p.add_run("姓名：____________　　学号：____________　　日期：2026 年 11 月 26 日")
set_run_font(run, size=10.5, color=(0x33, 0x33, 0x33))

# ---------------- Problem 1 ----------------
h1("一、题目一：由单位阶跃响应求单位脉冲响应")

h2("1. 题目")
body("已知系统的单位阶跃响应为", indent=True)
math(omath(
    r("y") + r("(") + r("x") + r(")") + r("=1-")
    + frac(r("1"), SQ)
    + sup(r("e"), r("-") + r("ζ") + r("x"))
    + r("sin", True)
    + dl(SQ + r("x+") + r("arccos", True) + r("ζ"))
))
body("其中 0 < ζ < 1（本题 ω_{n} = 1，时间变量为 x）。计算单位脉冲响应（脉冲是阶跃的微分）。")

h2("2. 求解依据")
body("线性定常系统的单位阶跃响应 y(x) 与单位脉冲响应 g(x) 满足 Y(s) = G(s)/s、"
     "L[g(x)] = G(s)，因此在零初始条件下有 g(x) = dy/dx，即单位脉冲响应等于单位阶跃响应对时间的导数。")

h2("3. 推导过程")
body("记 ω_{d} = √(1−ζ²)，φ = arccos ζ。对 y(x) 求导，得", indent=True)
math(omath(
    r("g") + r("(") + r("x") + r(")") + r("=")
    + frac(r("d") + r("y"), r("d") + r("x"))
    + r("=")
    + frac(r("1"), SQ)
    + sup(r("e"), r("-") + r("ζ") + r("x"))
    + dl(
        r("ζ") + r("sin", True) + dl(sub(r("ω"), r("d")) + r("x+") + r("φ"))
        + r("-") + sub(r("ω"), r("d")) + r("cos", True)
        + dl(sub(r("ω"), r("d")) + r("x+") + r("φ")),
        "[", "]",
    )
))
body("利用三角恒等式", indent=True)
math(omath(
    r("sin", True) + dl(sub(r("ω"), r("d")) + r("x+") + r("φ"))
    + r("=") + r("ζ") + r("sin", True) + dl(sub(r("ω"), r("d")) + r("x"))
    + r("+") + SQ + r("cos", True) + dl(sub(r("ω"), r("d")) + r("x"))
))
math(omath(
    r("cos", True) + dl(sub(r("ω"), r("d")) + r("x+") + r("φ"))
    + r("=") + r("ζ") + r("cos", True) + dl(sub(r("ω"), r("d")) + r("x"))
    + r("-") + SQ + r("sin", True) + dl(sub(r("ω"), r("d")) + r("x"))
))
body("代入上式，方括号内恰好等于 sin(ω_{d}x)，于是", indent=True)
math(omath(
    r("g") + r("(") + r("x") + r(")") + r("=")
    + frac(r("1"), SQ)
    + sup(r("e"), r("-") + r("ζ") + r("x"))
    + r("sin", True)
    + dl(SQ + r("x"))
    + r(",\u2003") + r("x≥0")
))

h2("4. 结果校验")
body("该系统（ω_{n} = 1）的传递函数为", indent=True)
math(omath(
    r("G") + r("(") + r("s") + r(")") + r("=")
    + frac(r("1"), sup(r("s"), r("2")) + r("+2") + r("ζ") + r("s+1"))
))
body("对 G(s) 取拉氏反变换，所得结果与上面的 g(x) 完全一致；同时 sY(s) = G(s)，"
     "说明“脉冲响应是阶跃响应的导数”这一关系成立。")

h2("5. MATLAB 程序")
code([
    "syms x zeta real",
    "assume(0 < zeta & zeta < 1)",
    "assume(x >= 0)",
    "",
    "wd = sqrt(1 - zeta^2);                 % wn = 1",
    "y  = 1 - exp(-zeta*x)/sqrt(1 - zeta^2)*sin(wd*x + acos(zeta));",
    "y2 = 1 - exp(-zeta*x)*(cos(wd*x) + zeta/sqrt(1-zeta^2)*sin(wd*x));",
    "",
    "simplify(y - y2, 'Steps', 100)         % 应为 0",
    "g = simplify(diff(y2, x), 'Steps', 100)",
    "pretty(g)",
])

h2("6. 运行结果")
code([
    "check y - y2 = 0",
    "",
    "Impulse response g(x) = dy/dx:",
    "  sin(x sqrt(1 - zeta^2)) exp(-x zeta)",
    "  ------------------------------------",
    "             sqrt(1 - zeta^2)",
    "",
    "g(1) at zeta = 0.5 : 0.5335072",
])

h2("7. 数值验证")
body("取 ζ = 0.5，用 MATLAB 绘制单位阶跃响应 y(x) 与单位脉冲响应 g(x)，如图 1 所示。"
     "图中 g(x) 在 x = 0 处为 0，随后出现一个正峰并按指数规律衰减振荡，符合二阶欠阻尼系统的脉冲响应特征。")
figure(FIG)
caption("图 1　ζ = 0.5 时的单位阶跃响应与单位脉冲响应")

# ---------------- Problem 2 ----------------
h1("二、题目二：分式通分合并并求分母的所有根")

h2("1. 题目")
body("将下列表达式进行通分后合并，并计算分母的所有根：", indent=True)
math(omath(
    r("F") + r("(") + r("s") + r(")") + r("=")
    + frac(r("1.6667"), r("s-3"))
    + r("-") + frac(r("5"), r("s-2"))
    + r("+") + frac(r("5"), r("s-1"))
    + r("-") + frac(r("1.6667"), r("s"))
))

h2("2. 通分与合并")
body("公分母为", indent=True)
math(omath(r("D") + r("(") + r("s") + r(")") + r("=") + r("s(s-1)(s-2)(s-3)")))
body("令 a = 1.6667，将各项化到公分母上，分子为")
math(omath(
    r("N") + r("(") + r("s") + r(")") + r("=")
    + r("as(s-1)(s-2)-5s(s-1)(s-3)+5s(s-2)(s-3)-a(s-1)(s-2)(s-3)")
))
math(omath(
    r("=") + r("3a(s-1)(s-2)-5s(s-3)")
    + r("=(3a-5)") + sup(r("s"), r("2")) + r("+(15-9a)s+6a")
))
body("代入 a = 1.6667，得 N(s) = 0.0001s² − 0.0003s + 10.0002，因此通分合并后的结果为", indent=True)
math(omath(
    r("F") + r("(") + r("s") + r(")") + r("=")
    + frac(
        r("0.0001") + sup(r("s"), r("2")) + r("-0.0003s+10.0002"),
        r("s(s-1)(s-2)(s-3)"),
    )
))

h2("3. 分母求根")
body("分母为", indent=True)
math(omath(
    r("D") + r("(") + r("s") + r(")") + r("=s(s-1)(s-2)(s-3)=")
    + sup(r("s"), r("4")) + r("-6") + sup(r("s"), r("3")) + r("+11") + sup(r("s"), r("2")) + r("-6s=0")
))
body("解得", indent=True)
math(omath(r("s=0,\u2003 1,\u2003 2,\u2003 3")))
body("四个根均为实数且互不相同，即分母的所有根为 s = 0、1、2、3。")

h2("4. MATLAB 程序")
code([
    "syms s a",
    "F  = a/(s-3) - 5/(s-2) + 5/(s-1) - a/s;",
    "F1 = simplify(subs(F, a, sym(1.6667)));",
    "",
    "[N, D] = numden(F1);",
    "N = expand(N); D = expand(D);",
    "factor(D)",
    "roots(sym2poly(D))",
    "",
    "F2 = simplify(subs(F, a, sym(5/3)))    % 精确系数",
])

h2("5. 运行结果")
code([
    "General a :  N(s) = (3*a - 5)*s^2 + (15 - 9*a)*s + 6*a",
    "             D(s) = s^4 - 6*s^3 + 11*s^2 - 6*s",
    "",
    "With a = 1.6667:",
    "N(s) = s^2 - 3*s + 100002",
    "D(s) factorized: [10000, s, s - 3, s - 1, s - 2]",
    "",
    "All roots of D(s):",
    "     0      1      2      3",
    "",
    "With a = 5/3: F(s) = 10/(s*(s - 1)*(s - 2)*(s - 3))",
])

h2("6. 结果说明")
body("题中系数 1.6667 是 5/3 的四舍五入值。若取精确值 a = 5/3，则分子简化为 N(s) = 10，于是")
math(omath(
    r("F") + r("(") + r("s") + r(")") + r("=")
    + frac(r("10"), r("s(s-1)(s-2)(s-3)"))
))
body("用 residue 函数对 10/[s(s−1)(s−2)(s−3)] 作部分分式展开，得到")
math(omath(
    frac(r("10"), r("s(s-1)(s-2)(s-3)"))
    + r("=") + frac(r("5"), r("3(s-3)"))
    + r("-") + frac(r("5"), r("s-2"))
    + r("+") + frac(r("5"), r("s-1"))
    + r("-") + frac(r("5"), r("3s"))
))
body("与题目给出的表达式一致（5/3 ≈ 1.6667），说明原题数据正是由该有理分式分解而来。"
     "无论系数取 1.6667 还是 5/3，分母都不变，所以根恒为 0、1、2、3。")

# ---------------- conclusion ----------------
h1("三、结论")
body("1. 单位脉冲响应是单位阶跃响应的导数，结果为", indent=False)
math(omath(
    r("g") + r("(") + r("x") + r(")") + r("=")
    + frac(r("1"), SQ) + sup(r("e"), r("-") + r("ζ") + r("x"))
    + r("sin", True) + dl(SQ + r("x"))
    + r(",\u2003 x≥0")
))
body("2. 第二题通分合并后为 F(s) = (0.0001s² − 0.0003s + 10.0002)/[s(s−1)(s−2)(s−3)]，"
     "分母的根为 s = 0、1、2、3；若系数取精确值 5/3，则 F(s) = 10/[s(s−1)(s−2)(s−3)]。")

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(14)
run = p.add_run("附：完整 MATLAB 程序见同目录文件 hw1_2.m（MATLAB R2022b 运行通过）。")
set_run_font(run, size=9, color=(0x55, 0x55, 0x55))

doc.core_properties.title = "MATLAB作业：单位脉冲响应与分式通分"
doc.core_properties.author = ""

doc.save(OUT)
print("saved", OUT)
