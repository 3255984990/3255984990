"""Build the final Chinese result report (DOCX) for the MIT-BIH QRS assignment."""
import os
import pandas as pd
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, 'results')
REP = os.path.join(ROOT, 'report')
os.makedirs(REP, exist_ok=True)
OUT = os.path.join(REP, 'MITBIH_QRS检测_结果报告.docx')

test = pd.read_csv(os.path.join(RES, 'test_metrics.csv'))
dev = pd.read_csv(os.path.join(RES, 'dev_metrics.csv'))

def agg(df):
    tp, fp, fn, nref = df.TP.sum(), df.FP.sum(), df.FN.sum(), df.Nref.sum()
    return dict(Nref=int(nref), TP=int(tp), FP=int(fp), FN=int(fn),
                Se=100 * tp / (tp + fn), PPV=100 * tp / (tp + fp),
                DER=100 * (fp + fn) / nref)

ta, da = agg(test), agg(dev)

# ---------------------------------------------------------------------------
# low-level helpers
# ---------------------------------------------------------------------------
def set_run_font(run, size=11, bold=False, italic=False, east='宋体',
                 ascii_font='Times New Roman', color=None):
    run.font.name = ascii_font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color is not None:
        run.font.color.rgb = RGBColor(*color)
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn('w:eastAsia'), east)
    rFonts.set(qn('w:ascii'), ascii_font)
    rFonts.set(qn('w:hAnsi'), ascii_font)


def style_font(style, size=11, bold=False, east='宋体',
               ascii_font='Times New Roman', color=None):
    style.font.name = ascii_font
    style.font.size = Pt(size)
    style.font.bold = bold
    if color is not None:
        style.font.color.rgb = RGBColor(*color)
    rPr = style.element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn('w:eastAsia'), east)
    rFonts.set(qn('w:ascii'), ascii_font)
    rFonts.set(qn('w:hAnsi'), ascii_font)


def add_para(text='', first_indent=True, size=11, bold=False, align=None,
             space_after=4, line=1.3, east='宋体', ascii_font='Times New Roman'):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line
    if first_indent:
        p.paragraph_format.first_line_indent = Cm(0.74)
    if text:
        run = p.add_run(text)
        set_run_font(run, size=size, bold=bold, east=east, ascii_font=ascii_font)
    return p


def add_rich(parts, first_indent=True, align=None, space_after=4, line=1.3):
    """parts: list of (text, bold, italic) or plain strings."""
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line
    if first_indent:
        p.paragraph_format.first_line_indent = Cm(0.74)
    for part in parts:
        if isinstance(part, str):
            txt, bold, italic = part, False, False
        else:
            txt, bold, italic = part
        run = p.add_run(txt)
        set_run_font(run, size=11, bold=bold, italic=italic)
    return p


def add_heading(text, level=1):
    p = doc.add_paragraph(style=f'Heading {level}')
    run = p.add_run(text)
    if level == 1:
        set_run_font(run, size=15, bold=True, east='黑体', color=(0x1F, 0x3B, 0x63))
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(8)
    else:
        set_run_font(run, size=12.5, bold=True, east='黑体', color=(0x1F, 0x3B, 0x63))
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
    return p


def shade_cell(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill)
    tcPr.insert_element_before(shd, 'w:noWrap', 'w:tcMar', 'w:textDirection',
                               'w:tcFitText', 'w:vAlign', 'w:hideMark')


def set_cell_text(cell, text, bold=False, color=None, size=9.5, align=WD_ALIGN_PARAGRAPH.CENTER):
    cell.text = ''
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    run = p.add_run(str(text))
    set_run_font(run, size=size, bold=bold, color=color)


def add_table(headers, rows, widths, caption=None, aggregate_row=False, size=9.5):
    if caption:
        cp = doc.add_paragraph()
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.paragraph_format.space_before = Pt(6)
        cp.paragraph_format.space_after = Pt(3)
        cp.paragraph_format.keep_with_next = True
        r = cp.add_run(caption)
        set_run_font(r, size=10, bold=True, east='宋体')
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        set_cell_text(hdr[i], h, bold=True, color=(0xFF, 0xFF, 0xFF), size=size)
        shade_cell(hdr[i], '1F4E79')
        hdr[i].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    # repeat the header row if the table spans pages, and prevent a single
    # row from being split across pages
    headerTrPr = table.rows[0]._tr.get_or_add_trPr()
    tblHeader = OxmlElement('w:tblHeader')
    tblHeader.set(qn('w:val'), 'true')
    headerTrPr.append(tblHeader)
    for row_obj in table.rows:
        trPr = row_obj._tr.get_or_add_trPr()
        cantSplit = OxmlElement('w:cantSplit')
        trPr.insert(0, cantSplit)
    for ridx, row in enumerate(rows):
        cells = table.add_row().cells
        trPr = table.rows[-1]._tr.get_or_add_trPr()
        cantSplit = OxmlElement('w:cantSplit')
        trPr.insert(0, cantSplit)
        is_agg = aggregate_row and ridx == len(rows) - 1
        for i, val in enumerate(row):
            set_cell_text(cells[i], val, bold=is_agg, size=size)
            cells[i].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if is_agg:
                shade_cell(cells[i], 'E7EEF7')
    for i, w in enumerate(widths):
        for row in table.rows:
            row.cells[i].width = Cm(w)
        table.columns[i].width = Cm(w)
    # small gap after table
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(2)
    return table


def add_figure(path, caption, width_cm=15.2):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    run = p.add_run()
    run.add_picture(path, width=Cm(width_cm))
    cp = doc.add_paragraph()
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp.paragraph_format.space_before = Pt(0)
    cp.paragraph_format.space_after = Pt(8)
    r = cp.add_run(caption)
    set_run_font(r, size=9.5, east='宋体', color=(0x59, 0x59, 0x59))
    return p


def add_bottom_border(paragraph, color='1F4E79', size='8'):
    pPr = paragraph._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), size)
    bottom.set(qn('w:space'), '4')
    bottom.set(qn('w:color'), color)
    pbdr.append(bottom)
    pPr.append(pbdr)


def add_field(paragraph, field, size=9):
    run = paragraph.add_run()
    fldChar1 = OxmlElement('w:fldChar')
    fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = field
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'separate')
    t = OxmlElement('w:t')
    t.text = '1'
    fldChar3 = OxmlElement('w:fldChar')
    fldChar3.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(t)
    run._r.append(fldChar3)
    set_run_font(run, size=size, color=(0x66, 0x66, 0x66))


def fmt(x):
    return f'{x:.2f}'

# ---------------------------------------------------------------------------
# document setup
# ---------------------------------------------------------------------------
doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
sec.top_margin = Cm(2.3)
sec.bottom_margin = Cm(2.2)
sec.left_margin = Cm(2.4)
sec.right_margin = Cm(2.4)
sec.different_first_page_header_footer = True

normal = doc.styles['Normal']
style_font(normal, size=11, east='宋体', ascii_font='Times New Roman')
normal.paragraph_format.line_spacing = 1.3
normal.paragraph_format.space_after = Pt(4)

for hname, hsize in [('Heading 1', 15), ('Heading 2', 12.5)]:
    st = doc.styles[hname]
    style_font(st, size=hsize, bold=True, east='黑体', ascii_font='Times New Roman',
               color=(0x1F, 0x3B, 0x63))
    st.paragraph_format.keep_with_next = True

# header (not on cover)
header = sec.header
hp = header.paragraphs[0]
hp.text = ''
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
hr = hp.add_run('MIT-BIH 连续 ECG 的 QRS/R 峰检测 · MATLAB 实现')
set_run_font(hr, size=8.5, east='宋体', color=(0x7F, 0x7F, 0x7F))

# footer with page numbers
footer = sec.footer
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r1 = fp.add_run('第 ')
set_run_font(r1, size=9, color=(0x66, 0x66, 0x66))
add_field(fp, 'PAGE')
r2 = fp.add_run(' 页')
set_run_font(r2, size=9, color=(0x66, 0x66, 0x66))

# ---------------------------------------------------------------------------
# cover
# ---------------------------------------------------------------------------
for _ in range(2):
    doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('华中农业大学')
set_run_font(r, size=18, bold=True, east='黑体', color=(0x1F, 0x3B, 0x63))

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(10)
r = p.add_run('MATLAB 综合大作业 · 任务 A')
set_run_font(r, size=13, east='宋体', color=(0x80, 0x80, 0x80))

for _ in range(3):
    doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('连续 ECG 的 QRS/R 峰检测')
set_run_font(r, size=30, bold=True, east='黑体', color=(0x12, 0x35, 0x5B))

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('—— 基于 MATLAB 与 MIT-BIH Raw')
set_run_font(r, size=15, east='宋体', color=(0x40, 0x40, 0x40))

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(12)
p.paragraph_format.space_after = Pt(12)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('设计不依赖固定采样率、可自适应阈值、可用专家标注定量评价的 QRS 检测算法')
set_run_font(r, size=12, east='宋体', color=(0x59, 0x59, 0x59))

for _ in range(7):
    doc.add_paragraph()

for line in ['姓  名：________________', '学  号：________________', '提交内容：MATLAB 源代码 + 结果报告']:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(line)
    set_run_font(r, size=13, east='宋体')

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(18)
r = p.add_run('2026 年 12 月')
set_run_font(r, size=13, east='宋体')

doc.add_page_break()

# ---------------------------------------------------------------------------
# 1 task and data
# ---------------------------------------------------------------------------
add_heading('一、任务与数据', 1)
add_para('本作业要求设计一套不依赖固定采样率、带自适应阈值、并能用专家标注定量评价的 QRS/R 峰检测算法。输入为连续单通道 ECG、采样率 Fs 与算法参数，输出为按时间升序排列的 R 峰样本位置。算法不得直接调用现成 QRS 检测器；所有时间参数均以秒为单位。')
add_para('数据来自 MIT-BIH Arrhythmia Database（MIT-BIH Raw），采样率 360 Hz，每条记录通常包含两个 ECG 通道。按题目指定的划分：开发集为 101、106、108、109、112、114、115、116（共 8 条），测试集为 100、103、105、111、113、117（共 6 条）。这 14 条记录均含 MLII 导联，因此本文统一优先采用 MLII 通道作为单通道输入。')
add_para('参考心拍取自 .atr 专家标注中 WFDB 定义为 QRS 的全部心拍类型（如 N、L、R、V、A、F、J 等），排除节律、噪声和注释等非心拍标注。评价采用题目规定的一对一匹配：容差 ±0.15 s，一个检测点只能匹配一个参考点，并在所有容差内候选配对中优先选择时间误差最小者。核心指标为')
for f in ['Se = TP / (TP + FN) × 100%',
          'PPV = TP / (TP + FP) × 100%',
          'DER = (FP + FN) / Nref × 100%']:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(f)
    set_run_font(r, size=10.5, east='宋体', ascii_font='Cambria Math')
doc.add_paragraph()

# data split table
add_table(['用途', '记录号', '条数'],
          [['开发集', '101, 106, 108, 109, 112, 114, 115, 116', '8'],
           ['测试集', '100, 103, 105, 111, 113, 117', '6']],
          [3.0, 10.8, 2.0], caption='表 1  数据集划分')
add_para('本文的指标均在上述“样本级”TP/FP/FN 计数上计算，并对多条记录采用微平均（先累加 TP/FP/FN，再计算 Se、PPV、DER）。')

# ---------------------------------------------------------------------------
# 2 algorithm
# ---------------------------------------------------------------------------
add_heading('二、算法设计', 1)
add_para('qrsDetect 采用 Pan-Tompkins 类结构，但滤波、峰值搜索、自适应阈值、不应期、T 波抑制、搜索回退和 R 峰定位均为自行实现。其流程如下：')
steps = [
    ('带通滤波：', '5–15 Hz 二阶 Butterworth 带通滤波器，使用 filtfilt 作零相位滤波，抑制基线漂移和高频噪声。'),
    ('差分与平方：', '五点为差分 [1, 2, 0, −2, −1]/8，突出 QRS 的陡峭斜率；随后逐点平方，使极性无关并增强大斜率成分。'),
    ('积分：', '对平方信号做 150 ms 滑动平均，得到 QRS 能量包络。'),
    ('候选峰：', '在积分信号上搜索局部极大值；为避免同一 QRS 的细碎抖动，候选峰之间保持至少 80 ms 间隔。'),
    ('自适应双阈值：', '以最初 2 s 内的候选峰估计信号水平 SPKI 与噪声水平 NPKI，随后逐拍更新，阈值 THR1 = NPKI + α1(SPKI − NPKI)；搜索回退时使用 THR2 = α2·THR1。'),
    ('不应期与 T 波抑制：', '接受新心拍后 0.21 s 内不再接受新的独立心拍；若候选峰在 0.36 s 内且其斜率小于前一拍斜率的 0.60 倍，则判为 T 波；若不应期内出现更强峰（≥0.80 倍前峰），则用更强峰替换此前弱峰；若弱峰后 0.25 s 内出现更强的峰（≥1.20 倍），则抑制弱峰。'),
    ('搜索回退：', '若相邻已接受心拍的 RR 间期超过 1.66 倍中位 RR 间期，且间隙不超过 3.5 s，则在间隙内用 THR2 重新搜索，插入可能是漏检的 QRS。'),
    ('R 峰定位：', '在带通信号上，于积分峰前 0.12 s、后 0.08 s 内搜索绝对值最大点，作为 R 峰样本位置；将 0.10 s 内重复定位合并。'),
]
for i, (lead, body) in enumerate(steps, 1):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.left_indent = Cm(0.5)
    p.paragraph_format.line_spacing = 1.25
    r = p.add_run(f'（{i}）')
    set_run_font(r, size=11)
    r = p.add_run(lead)
    set_run_font(r, size=11, bold=True)
    r = p.add_run(body)
    set_run_font(r, size=11)

add_para('阈值更新采用与 Pan-Tompkins 相同的指数平滑形式：')
for f in ['SPKI ← (1 − β)·SPKI + β·peak，   NPKI ← (1 − β)·NPKI + β·peak，   β = 0.125']:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(f)
    set_run_font(r, size=10.5, east='宋体', ascii_font='Cambria Math')

add_para('所有时间窗、阈值语义都以秒表述，并在代码中用 Fs 转为采样点数，未写死 360 Hz；滤波、微分等运算均在采样域完成。因此，同一组参数可直接用于不同采样率，满足“不依赖固定采样率”的要求。')
add_para('算法函数接口为：', first_indent=True)
p = doc.add_paragraph()
p.paragraph_format.left_indent = Cm(0.8)
p.paragraph_format.space_before = Pt(2)
p.paragraph_format.space_after = Pt(4)
p.paragraph_format.line_spacing = 1.0
r = p.add_run('function [rLocs, debug] = qrsDetect(ecg, Fs, params)')
set_run_font(r, size=9.5, east='宋体', ascii_font='Consolas', color=(0x1F, 0x3B, 0x63))
add_para('其中 rLocs 为 R 峰样本位置（1-based）。debug 返回滤波后的信号 filtered、积分信号 integrated、候选峰 candidateLocs / candidateTimesSec / candidateValues、阈值 threshold1 / threshold2、判定码 decision 等中间量，可直接用于图 1 的展示和复核。qrsDetect 仅调用 butter / filtfilt 做通用滤波，未调用 wfdb/gqrs、findpeaks 或任何现成 QRS 检测器。')

add_table(['参数', '取值', '说明'],
          [['带通滤波器', '5–15 Hz，2 阶', 'butter + filtfilt，零相位'],
           ['积分窗', '0.15 s', '平方后滑动平均'],
           ['候选最小间隔', '0.08 s', '局部极大值聚类'],
           ['初始学习窗', '2.0 s', '估计 SPKI/NPKI'],
           ['α1 / α2', '0.20 / 0.40', 'THR1、THR2 系数'],
           ['SPKI/NPKI 更新权重 β', '0.125', '指数平滑'],
           ['不应期', '0.21 s', '不重复检测同一 QRS'],
           ['T 波窗 / 斜率比', '0.36 s / 0.60', 'T 波抑制'],
           ['弱峰替换比', '0.80', '不应期内更强峰替换弱峰'],
           ['优势窗 / 优势比', '0.25 s / 1.20', '抑制紧邻强峰的弱峰'],
           ['搜索回退 RR 因子 / 最大间隙', '1.66 / 3.5 s', 'THR2 搜索漏检'],
           ['R 峰搜索窗', '−0.12 s / +0.08 s', '带通信号上取最大绝对值']],
          [4.3, 3.3, 8.4], caption='表 2  检测与评价的主要参数', size=9.0)

# ---------------------------------------------------------------------------
# 3 results
# ---------------------------------------------------------------------------
add_heading('三、结果', 1)
add_para('将固定参数直接用于测试集 6 条记录，逐记录结果见表 3。表中 TP、FP、FN 为样本级计数，Se、PPV、DER 为百分数；最后一行是 6 条记录合计后的微平均。')

rows = []
for _, r in test.iterrows():
    rows.append([str(int(r.Record)), str(int(r.Nref)), str(int(r.TP)), str(int(r.FP)),
                 str(int(r.FN)), fmt(r.Se_percent), fmt(r.PPV_percent), fmt(r.DER_percent)])
rows.append(['测试集合计', str(ta['Nref']), str(ta['TP']), str(ta['FP']), str(ta['FN']),
             fmt(ta['Se']), fmt(ta['PPV']), fmt(ta['DER'])])
add_table(['记录', 'Nref', 'TP', 'FP', 'FN', 'Se (%)', 'PPV (%)', 'DER (%)'],
          rows, [2.1, 1.7, 1.7, 1.5, 1.5, 2.3, 2.3, 2.4],
          caption='表 3  测试集逐记录检测结果', aggregate_row=True)

add_para(f"测试集整体 Se = {ta['Se']:.2f}%、PPV = {ta['PPV']:.2f}%、DER = {ta['DER']:.2f}%，达到题目性能参考中的“优秀”档（Se/PPV 约 99% 且 DER ≤ 1%）。6 条测试记录中，100、113、117 三项指标均接近或达到 100%；103 和 111 各仅 1 个漏检，Se 仍为 99.95%；105 因信号本身存在高等级噪声和大量伪迹，DER 为 1.52%，是测试集的主要误差来源。")
add_para(f"开发集上，固定同一组参数得到微平均 Se = {da['Se']:.2f}%、PPV = {da['PPV']:.2f}%、DER = {da['DER']:.2f}%（逐记录见附录 A）。开发集和测试集的整体指标均表明该自适应算法具有较好的泛化能力；测试集结果没有针对单条记录做专门调参。")

add_figure(os.path.join(RES, 'fig_pipeline.png'),
           '图 1  Record 100 的检测中间量（2–7 s）：带通滤波、积分、候选峰、THR1/THR2 阈值与接受候选。', width_cm=14.6)
add_figure(os.path.join(RES, 'fig_record100.png'),
           '图 2  Record 100 的检测结果（2–10 s）：绿色虚线为专家心拍，红色圆点为正确检测（TP）。', width_cm=15.4)
add_figure(os.path.join(RES, 'fig_record105.png'),
           '图 3  Record 105 高噪声片段（1028.4–1031.4 s）：橙色三角为被误检为 QRS 的 T 波/伪迹（FP）。', width_cm=15.4)
add_figure(os.path.join(RES, 'fig_test_metrics.png'),
           '图 4  测试集逐记录 Se、PPV 与 DER；虚线为测试集微平均值。', width_cm=15.4)

add_para('从图 1 可以观察到，QRS 能量在积分信号上形成明显的主峰，噪声峰被 THR1 有效压制；搜索回退使用的 THR2 低于 THR1，可在漏检时提供更低的接受门槛。图 2 显示在较干净的 Record 100 上，算法与专家标注逐拍一致。图 3 展示了 Record 105 中 T 波幅值接近 QRS、且 5–15 Hz 带通后仍保留较强斜率，因而被误接受为额外心拍的典型失败模式。图 4 用柱状图汇总了测试集各条记录的指标差异。')

# ---------------------------------------------------------------------------
# 4 discussion
# ---------------------------------------------------------------------------
add_heading('四、讨论与结论', 1)
add_para('本文实现了一种从零编写的自适应 QRS 检测器：先通过零相位 5–15 Hz 带通、五点差分、平方和 150 ms 积分构造 QRS 能量，再用信号/噪声双水平阈值、不应期、T 波抑制和长 RR 间隙搜索回退逐拍判定，最后在带通信号上精确定位 R 峰。与直接调用现成检测器相比，本文代码全部处理逻辑自洽，并且所有时间窗都以秒定义、由 Fs 换算，具备采样率无关性。')
add_para('在 MIT-BIH 测试集上，算法取得 99.90% 的 Se、99.77% 的 PPV 和 0.33% 的 DER；开发集上分别为 99.81%、99.91% 和 0.28%。这说明对于正常节律、常见室性早搏和部分噪声，方法已经非常可靠。测试集的误差主要集中在 Record 105：该记录在数据说明中即被标注为“高等级噪声和伪迹”，其 T 波/伪迹在积分域中会形成与 QRS 幅度相近的峰，导致 29 个 FP；同时有少量低幅心拍漏检，形成 10 个 FN。开发集 Record 116 的 26 个漏检则主要来自快速、低幅或形态变异的心拍，提示仅依赖斜率和幅度的 T 波判别仍有改进空间。')
add_para('可能的改进方向包括：引入基于模板形态或小波多尺度特征的 QRS 置信度；结合 RR 间期的节律约束进行更稳健的漏检/误检纠正；在允许的条件下融合双通道信息；以及使用标注数据训练轻量分类器对候选峰作二次判别。不过，这些都会增加算法复杂度和依赖，本文选择保持自适应阈值结构简洁，并保留可供复核的 debug 中间量。')
add_para('结论：所设计的 MATLAB 自适应 QRS 检测器满足接口、时间单位、禁止调用现成 QRS 检测器及逐记录定量评价等全部要求，测试集整体指标达到“优秀”参考档，源代码、数据、结果表和图示均可通过同一脚本完整复现。')

# ---------------------------------------------------------------------------
# 5 files/reproduce
# ---------------------------------------------------------------------------
add_heading('五、提交文件与复现', 1)
add_para('项目文件夹 MITBIH_QRS 的目录结构如下：')
for line in ['src/                 MATLAB 源代码',
             '  qrsDetect.m          QRS 检测函数（题目指定接口）',
             '  qrsDefaultParams.m   默认参数（所有时间参数单位为秒）',
             '  qrsEvaluate.m        一对一匹配与 Se/PPV/DER 计算',
             '  mitdbReadRecord.m    .hea/.dat（format 212）读取',
             '  mitdbReadAnnotations.m  .atr 专家标注解析',
             '  runQRSAssignment.m   一键运行、统计并生成图表的脚本',
             'data/mitdb/           17 条 MIT-BIH 记录数据（.dat/.hea/.atr）',
             'results/              逐记录 CSV、汇总 MAT 与报告图表',
             'report/              本报告（DOCX/PDF）']:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.6)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.05
    r = p.add_run(line)
    set_run_font(r, size=9.5, east='宋体', ascii_font='Consolas')
add_para('复现方法：在 MATLAB R2022b（需 Signal Processing Toolbox 的 butter/filtfilt）中，将当前工作目录切换到 src，执行 runQRSAssignment。脚本会读取 data/mitdb 中的记录，重新计算全部指标并覆盖 results 下的 CSV/MAT/PNG。若只需单条记录，可调用 [rLocs, debug] = qrsDetect(ecg, Fs, qrsDefaultParams())，再以 qrsEvaluate 与 atr 标注比较。', first_indent=True)

# ---------------------------------------------------------------------------
# appendix A: dev table
# ---------------------------------------------------------------------------
add_heading('附录 A  开发集逐记录结果', 1)
add_para('下表为固定参数在开发集 8 条记录上的结果，供复核与比较。')
rows = []
for _, r in dev.iterrows():
    rows.append([str(int(r.Record)), str(int(r.Nref)), str(int(r.TP)), str(int(r.FP)),
                 str(int(r.FN)), fmt(r.Se_percent), fmt(r.PPV_percent), fmt(r.DER_percent)])
rows.append(['开发集合计', str(da['Nref']), str(da['TP']), str(da['FP']), str(da['FN']),
             fmt(da['Se']), fmt(da['PPV']), fmt(da['DER'])])
add_table(['记录', 'Nref', 'TP', 'FP', 'FN', 'Se (%)', 'PPV (%)', 'DER (%)'],
          rows, [2.1, 1.7, 1.7, 1.5, 1.5, 2.3, 2.3, 2.4],
          caption='表 A1  开发集逐记录检测结果', aggregate_row=True, size=9.0)

# ---------------------------------------------------------------------------
# references
# ---------------------------------------------------------------------------
add_heading('参考文献', 1)
refs = [
    '[1] Pan J, Tompkins W J. A real-time QRS detection algorithm. IEEE Transactions on Biomedical Engineering, 1985, 32(3): 230–236.',
    '[2] Moody G B, Mark R G. The impact of the MIT-BIH Arrhythmia Database. IEEE Engineering in Medicine and Biology Magazine, 2001, 20(3): 45–50.',
    '[3] PhysioNet. MIT-BIH Arrhythmia Database (mitdb) v1.0.0. https://physionet.org/content/mitdb/1.0.0/ (访问日期：2026-12-26).',
    '[4] Moody G, Pollard T, Moody B. WFDB Software Package, version 10.7.0. PhysioNet, 2022. https://physionet.org/content/wfdb/10.7.0/.',
]
for rtext in refs:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.left_indent = Cm(0.0)
    p.paragraph_format.first_line_indent = Cm(0.0)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(rtext)
    set_run_font(r, size=10, east='宋体')

doc.save(OUT)
print('Saved:', OUT)
print('Test aggregate:', ta)
print('Dev aggregate:', da)
