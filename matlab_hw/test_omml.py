import sys
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml

M = "http://schemas.openxmlformats.org/officeDocument/2006/math"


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


def omath(inner):
    return f'<m:oMath xmlns:m="{M}">{inner}</m:oMath>'


doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
sec.top_margin = sec.bottom_margin = Cm(2.2)
sec.left_margin = sec.right_margin = Cm(2.4)

style = doc.styles["Normal"]
style.font.name = "Times New Roman"
style.font.size = Pt(11)
style.element.rPr.rFonts.set(
    "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia", "宋体"
)

doc.add_paragraph("测试：单位阶跃响应")

# y(t) = 1 - e^{-zeta wn t}/sqrt(1-zeta^2) sin(wn sqrt(1-zeta^2) t + arccos zeta)
num = sup(r("e"), r("-") + sub(r("ζω"), r("n")) + r("t"))
den = rad(r("1-") + sup(r("ζ"), r("2")))
inner = (
    r("y(t)=1-")
    + frac(num, den)
    + r("sin", plain=True)
    + r("(")
    + sub(r("ω"), r("n"))
    + rad(r("1-") + sup(r("ζ"), r("2")))
    + r("t+")
    + r("arccos", plain=True)
    + r("ζ)")
)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p._p.append(parse_xml(omath(inner)))

doc.save(r"C:\Users\Administrator\Documents\deepseek-harness\default-workspace\matlab_hw\test_omml.docx")
print("saved")
