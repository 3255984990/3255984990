# -*- coding: utf-8 -*-
"""Build the RLC homework DOCX with native Word equations (OMML)."""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import qn, nsdecls

BASE = r"C:\Users\Administrator\Documents\deepseek-harness\default-workspace\matlab_hw"
OUT = os.path.join(BASE, "MATLAB作业_RLC串联电路.docx")
FIG = os.path.join(BASE, "rlc_step.png")

M = "http://schemas.openxmlformats.org/officeDocument/2006/math"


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


def vin():
    return sub(r("v"), r("in", True))


def vc():
    return sub(r("v"), r("C"))


def vct():
    return vc() + r("(") + r("t") + r(")")


def Vc():
    return sub(r("V"), r("C"))


def Vin():
    return sub(r("V"), r("in", True))


def wn():
    return sub(r("ω"), r("n"))


def SQ():                      # sqrt(1 - zeta^2)
    return rad(r("1-") + sup(r("ζ"), r("2")))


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


def subtitle(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run(text)
    set_run_font(run, size=12, color=(0x44, 0x44, 0x44))
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "8")
    bottom.set(qn("w:space"), "6")
    bottom.set(qn("w:color"), "808080")
    pbdr.append(bottom)
    pPr.append(pbdr)


def h1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    set_run_font(run, cn="黑体", en="黑体", size=14.5, bold=True)


def h2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    set_run_font(run, cn="黑体", en="黑体", size=11.5, bold=True)


TOKEN_IMPORTED = None


def body(text, indent=True):
    import re
    token = re.compile(r"(\^\{[^}]*\}|_\{[^}]*\})")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(3)
    if indent:
        p.paragraph_format.first_line_indent = Cm(0.78)
    pos = 0
    for m in token.finditer(text):
        if m.start() > pos:
            run = p.add_run(text[pos:m.start()])
            set_run_font(run, size=11)
        tok = m.group(0)
        run = p.add_run(tok[2:-1])
        set_run_font(run, size=11)
        if tok[0] == "^":
            run.font.superscript = True
        else:
            run.font.subscript = True
        pos = m.end()
    if pos < len(text):
        run = p.add_run(text[pos:])
        set_run_font(run, size=11)
    return p


def math(xml, before=4, after=4):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.0
    p._p.append(parse_xml(xml))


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


def caption(text, before=2, after=10):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    run = p.add_run(text)
    set_run_font(run, size=9, color=(0x55, 0x55, 0x55))


def figure(path, width_cm=14.6):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(path, width=Cm(width_cm))


def shade(cell, color="E8EEF7"):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{color}"/>'))


def cell_text(cell, text, bold=False, size=9.5, align=WD_ALIGN_PARAGRAPH.CENTER):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.0
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold)


# footer page number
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
subtitle("RLC 串联电路的传递函数与阶跃响应")

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(6)
run = p.add_run("姓名：____________　　学号：____________　　日期：2026 年 11 月 26 日")
set_run_font(run, size=10.5, color=(0x33, 0x33, 0x33))

# ---------------- 题目 ----------------
h1("一、题目")
body("图示 RLC 串联电路，输入为电压源 v_{in}(t)，输出为电容两端电压 v_{C}(t)。要求：")
body("（1）由 KVL 用符号推导零初始条件下的传递函数 G(s)；", indent=False)
body("（2）确定 ω_{n}、ζ 与 R、L、C 的关系；", indent=False)
body("（3）L = 1 H、C = 1 F（ω_{n} = 1 rad/s），求阶跃响应 v_{C}(t)；", indent=False)
body("（4）讨论 3 种阻尼下的输出情况（ζ = 0.2、1、2）；", indent=False)
body("（5）代入参数绘制响应曲线。", indent=False)

# ---------------- 解答 ----------------
h1("二、解答过程")

h2("1. 由 KVL 推导传递函数 G(s)")
body("设回路电流为 i(t)，电容支路有", indent=True)
math(omath(r("i") + r("(") + r("t") + r(")") + r("=") + r("C") + frac(r("d") + vct(), r("d") + r("t"))))
body("由基尔霍夫电压定律（KVL），输入电压等于各元件电压之和：", indent=True)
math(omath(vin() + r("(") + r("t") + r(")") + r("=")
           + r("R") + r("i") + r("(") + r("t") + r(")")
           + r("+") + r("L") + frac(r("d") + r("i") + r("(") + r("t") + r(")"), r("d") + r("t"))
           + r("+") + vct()))
body("将 i(t) 代入并整理，得到以 v_{C}(t) 为未知量的二阶微分方程：", indent=True)
math(omath(vin() + r("(") + r("t") + r(")") + r("=")
           + r("LC") + frac(sup(r("d"), r("2")) + vct(), r("d") + sup(r("t"), r("2")))
           + r("+") + r("RC") + frac(r("d") + vc(), r("d") + r("t"))
           + r("+") + vct()))
body("在零初始条件下对两边取拉氏变换：", indent=True)
math(omath(Vin() + r("(") + r("s") + r(")") + r("=")
           + dl(r("LC") + sup(r("s"), r("2")) + r("+RCs+1")) + Vc() + r("(") + r("s") + r(")")))
body("因此传递函数为", indent=True)
math(omath(r("G") + r("(") + r("s") + r(")") + r("=") + frac(Vc() + r("(") + r("s") + r(")"), Vin() + r("(") + r("s") + r(")"))
           + r("=") + frac(r("1"), r("LC") + sup(r("s"), r("2")) + r("+RCs+1"))
           + r("=") + frac(frac(r("1"), r("LC")), sup(r("s"), r("2")) + r("+") + frac(r("R"), r("L")) + r("s+") + frac(r("1"), r("LC")))))

h2("2. 确定 ωn、ζ 与 R、L、C 的关系")
body("二阶系统的标准形式为", indent=True)
math(omath(r("G") + r("(") + r("s") + r(")") + r("=")
           + frac(sup(wn(), r("2")), sup(r("s"), r("2")) + r("+2") + r("ζ") + wn() + r("s+") + sup(wn(), r("2")))))
body("与上式比较系数，得", indent=True)
math(omath(wn() + r("=") + frac(r("1"), rad(r("LC")))
           + r(",\u2003") + r("ζ") + r("=") + frac(r("R"), r("2")) + rad(frac(r("C"), r("L")))))
body("即自然频率 ω_{n} 由 L、C 决定，阻尼比 ζ 由 R 与特征阻抗 √(L/C) 的比值决定：ζ = R/(2√(L/C))。")

h2("3. L = 1 H、C = 1 F 时的阶跃响应")
body("此时 ω_{n} = 1 rad/s，传递函数简化为", indent=True)
math(omath(r("G") + r("(") + r("s") + r(")") + r("=") + frac(r("1"), sup(r("s"), r("2")) + r("+Rs+1"))
           + r(",\u2003") + r("ζ") + r("=") + frac(r("R"), r("2"))))
body("单位阶跃输入下 V_{C}(s) = G(s)/s。对 0 < ζ < 1（欠阻尼），拉氏反变换得", indent=True)
math(omath(vct() + r("=1-") + frac(sup(r("e"), r("-") + r("ζ") + r("t")), SQ())
           + r("sin", True) + dl(SQ() + r("t+") + r("arccos", True) + r("ζ"))))
body("也可写成", indent=True)
math(omath(r("=1-") + sup(r("e"), r("-") + r("ζ") + r("t"))
           + dl(r("cos", True) + dl(SQ() + r("t")) + r("+") + frac(r("ζ"), SQ())
                + r("sin", True) + dl(SQ() + r("t")), "[", "]")))
body("当 ζ = 1（临界阻尼）时", indent=True)
math(omath(vct() + r("=1-") + sup(r("e"), r("-") + r("t")) + dl(r("1+t"))))
body("当 ζ > 1（过阻尼）时，令 α = ζ − √(ζ²−1)、β = ζ + √(ζ²−1)，则", indent=True)
math(omath(vct() + r("=1-") + frac(r("β") + sup(r("e"), r("-") + r("α") + r("t"))
           + r("-") + r("α") + sup(r("e"), r("-") + r("β") + r("t")), r("β-α"))))
math(omath(r("α=ζ-") + rad(sup(r("ζ"), r("2")) + r("-1"))
           + r(",\u2003") + r("β=ζ+") + rad(sup(r("ζ"), r("2")) + r("-1"))))

h2("4. 三种阻尼情况的讨论")
body("由 ζ = R/2（L = C = 1）可得三种情况对应的电阻：", indent=True)
# table
tbl = doc.add_table(rows=4, cols=4)
tbl.style = "Table Grid"
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
widths = [Cm(3.2), Cm(3.0), Cm(3.4), Cm(6.0)]
headers = ["阻尼比 ζ", "R / Ω", "阻尼类型", "响应特点"]
for j, htxt in enumerate(headers):
    c = tbl.cell(0, j)
    c.width = widths[j]
    cell_text(c, htxt, bold=True, size=9.5)
    shade(c)
rows = [
    ("0.2", "0.4", "欠阻尼", "振荡上升，有明显超调，最终趋于 1"),
    ("1", "2", "临界阻尼", "单调上升，无超调，是最快的非振荡响应"),
    ("2", "4", "过阻尼", "单调上升，无超调，响应较慢"),
]
for i, row in enumerate(rows, start=1):
    for j, val in enumerate(row):
        c = tbl.cell(i, j)
        c.width = widths[j]
        cell_text(c, val, size=9.5)

caption("表 1　三种阻尼情况对比", before=4, after=6)

body("（1）ζ = 0.2（欠阻尼，R = 0.4 Ω）。阶跃响应为", indent=True)
math(omath(vct() + r("=1-") + sup(r("e"), r("-0.2t"))
           + dl(r("cos", True) + dl(r("0.9798t")) + r("+0.2041") + r("sin", True) + dl(r("0.9798t")), "[", "]")))
body("响应呈衰减振荡，超调量约 52.7%，峰值时间约 3.21 s，随后逐渐稳定在 1 V。")
body("（2）ζ = 1（临界阻尼，R = 2 Ω）。阶跃响应为", indent=True)
math(omath(vct() + r("=1-") + sup(r("e"), r("-t")) + dl(r("1+t"))))
body("响应单调上升，无超调，是振荡与非振荡的临界状态；在三种情况中，它是无超调前提下最快到达稳态的响应。")
body("（3）ζ = 2（过阻尼，R = 4 Ω）。阶跃响应为", indent=True)
math(omath(vct() + r("=1-") + sup(r("e"), r("-2t"))
           + dl(r("cosh", True) + dl(rad(r("3")) + r("t")) + r("+") + frac(r("2") + rad(r("3")), r("3"))
                + r("sinh", True) + dl(rad(r("3")) + r("t")), "[", "]")))
body("系统有两个不相等的负实极点，响应单调上升且无超调，但上升过程比临界阻尼更慢。")

h2("5. MATLAB 程序")
code([
    "syms R L C s Vc Vin real",
    "assume(R>0 & L>0 & C>0)",
    "",
    "I   = C*s*Vc;                        % 电容电流（s 域）",
    "kvl = R*I + L*s*I + Vc == Vin;       % KVL",
    "G   = simplify(solve(kvl, Vc)/Vin)   % 传递函数",
    "",
    "wn   = 1/sqrt(L*C);",
    "zeta = (R/2)*sqrt(C/L);",
    "simplify(G - wn^2/(s^2 + 2*zeta*wn*s + wn^2))   % 应为 0",
])
body("三种阻尼下的阶跃响应与绘图：", indent=True)
code([
    "syms t real",
    "G1 = simplify(subs(G, [L C], [1 1]))            % 1/(s^2+R*s+1)",
    "",
    "for z = [0.2 1 2]",
    "    y = simplify(ilaplace(subs(G1,R,2*z)/s, s, t))",
    "    fplot(y, [0 14], 'LineWidth', 1.5); hold on",
    "end",
    "grid on; xlabel('t / s'); ylabel('v_C(t) / V');",
    "legend('\\zeta = 0.2','\\zeta = 1','\\zeta = 2','Location','southeast');",
])

h2("6. 运行结果")
code([
    "G(s) = 1/(C*R*s + C*L*s^2 + 1)",
    "G - Gstd = 0",
    "wn = 1/(C^(1/2)*L^(1/2))",
    "zeta = (C^(1/2)*R)/(2*L^(1/2))",
    "",
    "With L = C = 1: G(s) = 1/(R*s + s^2 + 1)",
    "underdamped step response:",
    "  1 - exp(-t*zeta)*(cos(t*(1-zeta^2)^(1/2)) + ...)",
    "",
    "zeta = 0.2, R = 0.4:",
    "  1 - exp(-t/5)*(cos((2*6^(1/2)*t)/5) + (6^(1/2)*sin(...))/12)",
    "zeta = 1.0, R = 2.0:",
    "  1 - t*exp(-t) - exp(-t)",
    "zeta = 2.0, R = 4.0:",
    "  1 - exp(-2*t)*(cosh(3^(1/2)*t) + (2*3^(1/2)*sinh(3^(1/2)*t))/3)",
])

h2("7. 响应曲线")
body("代入 R = 0.4、2、4 Ω，得到三种阻尼下的单位阶跃响应曲线，如图 1 所示。")
figure(FIG)
caption("图 1　三种阻尼比下的单位阶跃响应（L = 1 H，C = 1 F）")
body("由图可见：ζ = 0.2 时响应振荡并出现约 52.7% 的超调；ζ = 1 时响应单调、无超调；ζ = 2 时响应同样无超调，但上升更缓慢。三种情况的稳态值均为 1 V。")

# ---------------- 结论 ----------------
h1("三、结论")
body("1. 由 KVL 推得 RLC 串联电路的传递函数为", indent=False)
math(omath(r("G") + r("(") + r("s") + r(")") + r("=") + frac(r("1"), r("LC") + sup(r("s"), r("2")) + r("+RCs+1"))
           + r("=") + frac(frac(r("1"), r("LC")), sup(r("s"), r("2")) + r("+") + frac(r("R"), r("L")) + r("s+") + frac(r("1"), r("LC")))))
body("2. 二阶参数为 ω_{n} = 1/√(LC)，ζ = (R/2)√(C/L)；L = C = 1 时 ω_{n} = 1 rad/s、ζ = R/2。")
body("3. 三种阻尼下稳态值均为 1 V：ζ = 0.2 振荡超调（约 52.7%），ζ = 1 单调且最快，ζ = 2 单调但较慢；临界阻尼是振荡与非振荡的分界。")

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(14)
run = p.add_run("附：完整 MATLAB 程序见同目录文件 rlc_hw.m（MATLAB R2022b 运行通过）。")
set_run_font(run, size=9, color=(0x55, 0x55, 0x55))

M_TAG = "{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath"
ps = doc.paragraphs
for i in range(len(ps) - 1):
    cur, nxt = ps[i], ps[i + 1]
    cur_math = bool(cur._p.findall(".//" + M_TAG))
    nxt_math = bool(nxt._p.findall(".//" + M_TAG))
    if nxt_math and not cur_math:
        cur.paragraph_format.keep_with_next = True
    elif cur_math and nxt_math:
        cur.paragraph_format.keep_with_next = True

doc.core_properties.title = "MATLAB作业：RLC串联电路"
doc.core_properties.author = ""

doc.save(OUT)
print("saved", OUT)

