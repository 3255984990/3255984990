# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
FIG = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/figs"

def cn_font(run, name_cn="宋体", size=12, bold=False):
    run.font.name = "Times New Roman"
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn("w:eastAsia"), name_cn)
    run.font.size = Pt(size)
    run.font.bold = bold

def para(doc, text="", size=12, bold=False, align=None, indent=True, line=1.5, before=0, after=0, font="宋体"):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing = line
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if indent:
        pf.first_line_indent = Pt(size * 2)
    if align is not None:
        p.alignment = align
    if text:
        r = p.add_run(text)
        cn_font(r, font, size, bold)
    return p

def h1(doc, text):
    return para(doc, text, size=15, bold=False, indent=False, before=14, after=6, font="黑体")

def h2(doc, text):
    return para(doc, text, size=12, bold=True, indent=False, before=8, after=4, font="黑体")

def set_cell(cell, text, size=10.5, bold=False, font="宋体", align=WD_ALIGN_PARAGRAPH.LEFT, line=1.15):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.line_spacing = line
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(text)
    cn_font(r, font, size, bold)

def borders(table):
    tblPr = table._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "000000")
        b.append(el)
    tblPr.append(b)

def add_figure(doc, path, caption, width_cm=15.2):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.add_run().add_picture(path, width=Cm(width_cm))
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(2)
    cap.paragraph_format.space_after = Pt(10)
    r = cap.add_run(caption)
    cn_font(r, "宋体", 9, bold=False)

doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21); sec.page_height = Cm(29.7)
sec.top_margin = Cm(2.5); sec.bottom_margin = Cm(2.5)
sec.left_margin = Cm(3.0); sec.right_margin = Cm(2.5)

normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(12)
normal.element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "宋体")

# ============ 封面 ============
para(doc, "", indent=False); para(doc, "", indent=False)
para(doc, "华中农业大学", size=22, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, font="黑体")
para(doc, "学士学位论文开题报告书", size=26, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, before=6, after=24, font="黑体")
para(doc, "题目：基于毫米波雷达精准成像的复杂场景三维重构技术开发", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, before=12, after=12)
para(doc, "", indent=False); para(doc, "", indent=False)
para(doc, "姓    名：  林  志", size=14, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=6)
para(doc, "专    业：  机械工程（机械 2308）", size=14, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=6)
para(doc, "指导教师：  ______________", size=14, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=6)
para(doc, "学    院：  工学院", size=14, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=6)
para(doc, "日    期：  2026 年 11 月", size=14, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=6)
doc.add_page_break()

# ============ 一、基本信息 ============
h1(doc, "一、基本信息")
t = doc.add_table(rows=5, cols=4)
t.alignment = WD_TABLE_ALIGNMENT.CENTER
borders(t)
widths = [Cm(2.8), Cm(5.0), Cm(2.8), Cm(4.9)]
for row in t.rows:
    for i, c in enumerate(row.cells):
        c.width = widths[i]
set_cell(t.cell(0,0), "题    目", bold=True)
set_cell(t.cell(0,1), "基于毫米波雷达精准成像的复杂场景三维重构技术开发")
t.cell(0,1).merge(t.cell(0,3))
set_cell(t.cell(1,0), "姓    名", bold=True); set_cell(t.cell(1,1), "林  志")
set_cell(t.cell(1,2), "学    号", bold=True); set_cell(t.cell(1,3), "____________")
set_cell(t.cell(2,0), "专    业", bold=True); set_cell(t.cell(2,1), "机械工程（机械 2308）")
set_cell(t.cell(2,2), "指导教师", bold=True); set_cell(t.cell(2,3), "____________")
set_cell(t.cell(3,0), "工    号", bold=True); set_cell(t.cell(3,1), "____________")
set_cell(t.cell(3,2), "职    称", bold=True); set_cell(t.cell(3,3), "____________")
set_cell(t.cell(4,0), "课题来源", bold=True); set_cell(t.cell(4,1), "教师科研项目（以系统填报为准）")
set_cell(t.cell(4,2), "依托或参加教师科研项目名称", bold=True); set_cell(t.cell(4,3), "____________")

# ============ 二、立项依据 ============
h1(doc, "二、立项依据（课题的科学意义；国内外研究概况、水平和发展趋势；应用前景）")

h2(doc, "（一）课题的科学意义")
para(doc, "毫米波雷达工作在 30～300 GHz 频段，波长介于 1～10 mm 之间，车载和机器人平台常用的是 60 GHz、77 GHz 与 79 GHz。它通过发射并接收电磁波来测距、测角和测速，工作时不依赖可见光，烟尘、雨雾和大雾对它的影响远小于相机和激光雷达，因此一直作为自动驾驶、移动机器人和室内安防中重要的冗余感知手段。")
para(doc, "毫米波雷达的直接输出是点云，而且点云往往比较稀疏。以常用的级联方案为例，TI 的单芯片 AWR2243 只有 12 个虚拟通道，方位角分辨率约 15°、俯仰约 30°；四芯片级联的 TIDEP-01012 参考设计能把方位角分辨率提高到 1.4° 左右，视场 ±70°，最远探测距离超过 350 m（文献 10）。即便如此，与激光雷达每帧数万乃至数十万点的输出相比，毫米波点云的密度仍然有限。更关键的是，毫米波遇到金属、玻璃这类光滑表面会发生镜面反射，能量被反射到别的方向，雷达收不到回波；在走廊、房间、停车场这类封闭或半封闭空间里，信号会经地面和墙壁多次反射，产生位置偏移的虚假目标；当目标被障碍物挡住时，雷达只能靠间接反射路径去观测，也就是非视距成像。图 1 把这四类问题画了出来。")
add_figure(doc, FIG + "/fig1_problems.png", "图 1  复杂场景下毫米波雷达三维感知面临的主要问题")
para(doc, "这四类问题叠加在一起，直接对毫米波点云做三维重建，得到的模型往往残缺、错位且带噪声。如何从这样一份稀疏、含噪、带干扰的数据里恢复出完整的三维结构，正是本课题要解决的问题。把这个问题做扎实，一方面能提高低成本雷达在恶劣天气和遮挡场景下的感知能力，为相机和激光雷达之外补上一条全天候感知通道；另一方面，它所依赖的信号处理与深度学习相结合的思路，对近场成像、非视距成像这些毫米波雷达长期没有解决好的问题也有参考价值。")

h2(doc, "（二）国内外研究概况、水平和发展趋势")
para(doc, "围绕毫米波雷达三维成像与重构，现有工作大致沿三条路线展开。")
para(doc, "信号处理这条线，主要靠合成孔径和 MIMO 阵列来提高成像能力。后向投影（BP）算法把每一条回波按传播几何投回空间，配合多天线阵列可以形成距离—方位—高度的三维图像。近两年针对移动机器人的工作开始关注单雷达和近场问题。Wang 等人提出运动辅助的双侧近场成像框架，用步进频 MIMO 观测，按收发—散射体的球面传播路径建模，再做双侧发射加权和滑动孔径后向投影；在受控、办公室和走廊三种环境下，横向—前向定位误差分别为 4.65、5.63 和 5.98 cm，峰值背景比均超过 13 dB（文献 8）。这类方法的优点是不需要训练数据，物理过程清楚，短板是对平台运动精度和系统标定比较敏感。")
para(doc, "把信号处理和深度学习拼起来的路线，是针对毫米波点云的三个老问题——镜面信息丢失、角分辨率低、干扰严重——同时做文章。DREAM-PCD 把非相干积累、合成孔径积累和一个多帧去噪网络串在一起，分别对应提高点密度、改善角分辨率、去除干扰，并发布了超过一百万帧的 RadarEyes 室内数据集（文献 4）。RFconstruct 面向自动驾驶，先融合两台正交放置的商用雷达，再用带里程计信息的时域融合把点云变密，最后由一个不需要包围盒先验的编码器—解码器网络直接输出车辆、自行车和行人的三维形状（文献 2）。从这些结果看，把雷达的物理模型嵌进网络，确实能明显改善稀疏点云的重建质量。")
para(doc, "非视距成像这两年推进得比较快。mmNorm 放弃了后向投影，改从毫米波反射里直接估计物体表面的法向场，再通过法向反演等值面并用优化求解精确表面；在 60 多种日常物体、110 多次实测里拿到 96% 的三维 F-score，而最优基线只有 78%（文献 3）。国内方面，陈锟等把 RM 核算子学习和深度展开、稀疏重构结合起来，做非视距毫米波三维成像（文献 6）。此外，余亚男等用时空 Transformer 做毫米波三维人体姿态重构（文献 5），张远等用人体重心位移轨迹编码来重建人—物交互场景（文献 1），Zeng 等面向 MIMO 雷达做稠密三维点云环境建图（文献 7），还有用移动最小二乘增强 4D 毫米波点云来做三维目标检测的工作（文献 9），分别从人体、环境建图和目标检测的角度扩展了毫米波三维感知的边界。")
para(doc, "硬件层面，毫米波雷达正从传统 3D（距离—方位—多普勒）走向 4D（再加俯仰维），级联 MIMO 和超大规模阵列让角分辨率不断提升，一些 12 发 16 收的方案水平角分辨率已经做到约 1°、垂直约 2°（文献 11、12）。传感器的进步反过来对上游的重建算法提出了更高要求，也提供了更丰富的数据。")
add_figure(doc, FIG + "/fig5_metrics.png", "图 2  代表性方法的定量结果（数据引自原始文献）")
para(doc, "表 1 把上述代表性工作的平台、思路和主要指标放在一起，便于横向比较。")
para(doc, "表 1  毫米波雷达成像与三维重构代表性方法对比", size=10.5, bold=True, indent=False, align=WD_ALIGN_PARAGRAPH.CENTER, after=3)
tb = doc.add_table(rows=11, cols=5)
tb.alignment = WD_TABLE_ALIGNMENT.CENTER
borders(tb)
tw = [Cm(3.6), Cm(1.5), Cm(3.4), Cm(4.3), Cm(3.4)]
for row in tb.rows:
    for i, c in enumerate(row.cells):
        c.width = tw[i]
thead = ["方法 / 来源", "年份", "传感器与平台", "核心思路", "主要指标与结果"]
for i, htext in enumerate(thead):
    set_cell(tb.cell(0, i), htext, size=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
tdata = [
 ("单芯片毫米波雷达（TI AWR2243）[10]", "—", "单芯片，12 虚拟通道", "传统 MIMO 检测", "方位角分辨率约 15°、俯仰约 30°"),
 ("级联 4D 成像雷达（TI TIDEP-01012）[10]", "—", "4×AWR2243 级联", "级联 MIMO，4D 成像", "方位角分辨率约 1.4°、FoV ±70°、探测 >350 m"),
 ("DREAM-PCD [4]", "2024", "双正交雷达 + LiDAR + 相机", "非相干积累 + 合成孔径 + 多帧去噪", "RadarEyes 100 万＋帧；实时；重建优于现有"),
 ("RFconstruct [2]", "2025", "双正交 COTS 雷达", "时域融合 + 编解码网络", "重建车辆 / 自行车 / 行人形状"),
 ("mmNorm [3]", "2025", "TI IWR1443 + UR5e 机械臂", "表面法向估计 + 等值面反演", "3D F-score 96%（基线 78%）"),
 ("近场双侧成像 [8]", "2026", "步进频 MIMO 单雷达", "近场建模 + 滑动孔径 BP", "定位误差 4.65/5.63/5.98 cm；PBR>13 dB"),
 ("稠密点云环境建图 [7]", "2024", "MIMO 雷达", "点云稠密化建图", "提升环境点云密度"),
 ("MLS-4D 目标检测 [9]", "2025", "4D 雷达", "移动最小二乘点云增强", "提升三维检测性能"),
 ("时空 Transformer 人体姿态 [5]", "2024", "毫米波雷达", "时空 Transformer", "三维人体姿态重构"),
 ("RM 核算子非视距成像 [6]", "2026", "毫米波雷达", "RM 核 + 深度展开 + 稀疏重构", "非视距三维成像"),
]
for ri, rowdata in enumerate(tdata, start=1):
    for ci, val in enumerate(rowdata):
        set_cell(tb.cell(ri, ci), val, size=9, align=WD_ALIGN_PARAGRAPH.CENTER if ci in (0,1) else WD_ALIGN_PARAGRAPH.LEFT)
para(doc, "", indent=False, after=4)
para(doc, "把上述进展放在一起看，仍能归纳出几个没有解决好的问题。其一是精度与完整性难以兼顾：点云增强能提高密度，却容易引入虚假点，精度和完整性常常此消彼长。其二是非视距与多径场景缺少通用的成像模型：现有方法大多针对特定的几何假设设计，换一个场景就需要重新标定或重新训练。其三是实时性与重建质量互相牵制：DREAM-PCD 一类方法能做到实时，但重建粒度较粗；mmNorm 精度高，却依赖机械臂扫描和离线优化。其四是评价标准不统一，各工作所用的指标、真值和场景差别很大，横向比较困难。其五是从算法到嵌入式平台仍有距离，多数方法在 GPU 或高性能工控机上运行，离车载与机器人端的低功耗部署还有明显差距。本课题主要围绕前三个问题展开，尝试在精度、完整性和实时性之间找一个可用的折中。")

h2(doc, "（三）应用前景")
para(doc, "本课题的成果可以落到几类实际场景里。自动驾驶和高级辅助驾驶中，毫米波可以作为相机、激光雷达在雨雾、扬尘、逆光条件下的补充感知通道；移动机器人和无人配送中，可用于室内外建图、避障和导航；智慧养老和安防中，可用于非接触式的人体姿态与行为监测；工业检测和应急救援中，则可以利用毫米波穿透烟雾、粉尘的能力做环境感知和目标定位。随着 4D 成像雷达和低成本单芯片雷达的普及，毫米波三维重构技术在这些场景里落地的前景比较明确。")

# ============ 三、研究内容 ============
h1(doc, "三、研究内容")
para(doc, "围绕复杂场景下毫米波雷达精准成像与三维重构这一总目标，课题按六个部分展开，整体框架见图 3。")
add_figure(doc, FIG + "/fig3_contents.png", "图 3  研究内容总体框架")
h2(doc, "（一）技术现状分析")
para(doc, "系统梳理 SAR、MIMO、近场成像、非视距成像和深度学习重建等方法，重点厘清复杂场景下稀疏点云、多径干扰、遮挡这三类问题的成因，以及现有方法各自的适用范围和代价。这一部分的工作成果是文献综述和一张方法对比表，用来确定本课题的技术切入点，避免在已经成熟的方向上重复劳动。")
h2(doc, "（二）数据采集与预处理系统设计")
para(doc, "先确定雷达的频段、带宽、chirp 配置和天线阵列参数，再设计多视角、多帧的数据采集方案，并研究点云去噪、坐标配准、时域融合和增强的方法。目标是给后面的成像和重构环节提供一份对齐良好、噪声可控的输入数据。平台方面考虑用 TI 毫米波雷达评估板配合转台或移动底盘，真值用激光雷达和深度相机提供。")
h2(doc, "（三）复杂场景成像算法")
para(doc, "研究近场成像、合成孔径处理、非视距成像和点云密度提升方法，重点解决遮挡和多径条件下结构信息的恢复。图 4 给出了从原始稀疏点云到增强点云的预期效果示意，实际处理流程会在这一部分实现并验证。")
add_figure(doc, FIG + "/fig4_densify.png", "图 4  点云增强效果示意（合成数据，用于说明目标效果）")
h2(doc, "（四）三维重构关键技术")
para(doc, "研究点云补全、形状重建、场景语义理解以及深度学习驱动的重构网络，提升稀疏、含噪点云的重构精度和完整性。这一部分会借鉴 DREAM-PCD 的多模块结构和 RFconstruct 的编码器—解码器设计，并针对复杂场景的遮挡与多径问题做相应调整。")
h2(doc, "（五）系统集成与实验验证")
para(doc, "把采集、成像、重构三个模块集成为一个原型系统，在室内外复杂场景里测试，从精度、完整性、实时性和鲁棒性四个维度评估。评价指标包括 Chamfer 距离、F-score、RMSE、点云密度和帧率，并与后向投影、DREAM-PCD、RFconstruct 等代表性方法做对比。")
h2(doc, "（六）应用场景探索与性能优化")
para(doc, "面向自动驾驶、机器人导航、室内感知这几个典型场景做适配，观察方法在不同场景下的表现和局限，据此调整参数和结构，形成一份关于适用范围和优化方向的结论。")
para(doc, "说明：第（三）、（四）部分在仿真或初步实测取得结果后，会补充本课题自己的结果组图，目前先以合成示意和文献数据（图 4、图 2）占位。")

# ============ 四、研究方法与技术路线 ============
h1(doc, "四、拟采取的研究方法、技术路线、实验方案及可行性分析")
h2(doc, "（一）研究方法")
para(doc, "整个工作以文献研究为基础，先吃透毫米波成像、非视距成像、点云补全和三维重建的现有模型与算法，明确哪些环节可以直接沿用、哪些需要改进。在此基础上做理论建模，建立 MIMO 和近场球面波前条件下的雷达回波信号模型，把成像和点云生成过程写成可以计算的数学形式。")
para(doc, "算法层面采取传统信号处理与深度学习相结合的做法：后向投影、合成孔径、非相干积累负责把回波变成点云并提高密度，编码器—解码器、Transformer 和点云网络负责补全和重建。仿真在 MATLAB 和 Python 上完成，先在可控条件下验证每一步的正确性，再把整套流程搬到真实数据上。")
para(doc, "实测验证则自行搭建采集平台，在室内外典型场景采集数据，用激光雷达和深度相机作为真值，定量评价方法性能。这样从文献到建模、再到仿真和实测，每一步都有对应的检验手段。")
h2(doc, "（二）技术路线")
para(doc, "技术路线按数据采集、预处理、成像、点云增强、三维重构、评估优化六个阶段依次推进，形成闭环，见图 5。前一个阶段的输出是后一个阶段的输入，评估阶段的结果再反馈回来调整前端的参数和算法。")
add_figure(doc, FIG + "/fig2_route.png", "图 5  总体技术路线")

# ============ 五、试验方案与可行性分析 ============
h1(doc, "五、试验方案与可行性分析")
h2(doc, "（一）试验方案")
para(doc, "试验分仿真和实测两个层次推进。仿真阶段用 MATLAB 和 Python 搭建雷达回波与点云生成环境，设定不同目标形状、噪声水平和多径条件，先验证成像与重构算法在可控场景下的正确性，再逐步加入遮挡、非视距等复杂因素。实测阶段搭建硬件平台，以 TI 毫米波雷达评估板为核心，配合转台或移动底盘实现多视角采集，激光雷达和深度相机同步记录真值；场景上设置室内（走廊、房间、带遮挡）和室外（道路、停车场、行人车辆）两类，覆盖视距、非视距、多径和遮挡等典型条件。")
para(doc, "评价指标在三个层面分别定义。点云与网格层面采用 Chamfer 距离、F-score 和 RMSE，衡量重建形状与真值的吻合程度；图像层面采用 PSNR 和 SSIM，考察距离—方位—高度图像的还原质量；系统层面统计点云密度、重建完整率和帧率，评估方法在真实平台上的可用性。对比实验选取后向投影、DREAM-PCD、RFconstruct 等代表性方法，在相同数据集上比较，以说明本方法的优势和不足。")
para(doc, "考虑到毫米波点云稀疏、实测数据采集周期较长，试验上先借助开源数据集和仿真结果把算法调通，再迁移到自采数据上做最终验证，这样可以降低进度风险，也能保证在论文阶段有足够的实验结果支撑结论。")
h2(doc, "（二）可行性分析")
para(doc, "从理论上看，毫米波成像、MIMO 阵列和三维重建已经有比较成熟的理论体系，课题所依赖的信号处理和深度学习两条路线都有大量可参考的工作，本课题的参考文献覆盖了成像、增强、非视距重建和场景理解几个方向，研究思路有据可循。从硬件上看，实验室具备毫米波雷达评估板、转台和移动平台，也有激光雷达和深度相机可以提供真值，满足采集和验证的基本需要。从软件上看，MATLAB、Python、PyTorch、ROS2 这一套工具链成熟，mmNorm、DREAM-PCD 等还有开源代码和数据集可以参考，可以明显降低实现成本。")
para(doc, "从时间安排上看，课题按文献调研、平台搭建、成像、重构、验证、论文撰写的顺序分阶段推进，各阶段任务量适中，进度留有缓冲；即便个别环节延误，也可以先用仿真和开源数据推进，不影响整体进度。主要的风险在于毫米波点云稀疏带来的重建困难，以及实测数据的质量和数量不足，对此采取的办法是先仿真、后实测，逐步过渡，同时把评价指标和真值方案在前期就固定下来，避免后期返工。")

# ============ 六、研究计划及预期成果 ============
h1(doc, "六、研究计划及预期成果")
h2(doc, "（一）研究计划")
para(doc, "按任务书要求，研究进度安排如下。")
sched = [
    ("2026.6 — 2026.7", "查阅文献，确定研究方向与技术方案，撰写开题报告", "开题报告通过"),
    ("2026.8 — 2026.9", "深入学习毫米波雷达成像与三维重构理论，完成文献综述", "文献综述初稿"),
    ("2026.10 — 2026.11", "完成数据采集系统设计与实验平台搭建", "方案设计报告、平台搭建完成"),
    ("2026.12 — 2027.1", "点云预处理与成像算法研究与实现", "预处理与成像模块完成"),
    ("2027.2 — 2027.3", "三维重构算法研究、模型训练与优化", "重构算法实现、初步实验结果"),
    ("2027.3 — 2027.4", "复杂场景实验验证、性能评估与系统优化", "实验报告、系统优化完成"),
    ("2027.4 — 2027.5", "撰写毕业论文初稿，修改完善", "论文初稿、中期检查"),
    ("2027.5 — 2027.6", "论文定稿、查重、答辩准备与正式答辩", "毕业论文终稿、顺利答辩"),
]
st = doc.add_table(rows=len(sched)+1, cols=3)
st.alignment = WD_TABLE_ALIGNMENT.CENTER
borders(st)
sw = [Cm(3.4), Cm(8.6), Cm(3.6)]
for row in st.rows:
    for i, c in enumerate(row.cells):
        c.width = sw[i]
for i, htext in enumerate(["时间段", "主要工作内容", "预期成果"]):
    set_cell(st.cell(0, i), htext, size=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
for ri, (a, b, c) in enumerate(sched, start=1):
    set_cell(st.cell(ri, 0), a, size=10.5, align=WD_ALIGN_PARAGRAPH.CENTER)
    set_cell(st.cell(ri, 1), b, size=10.5)
    set_cell(st.cell(ri, 2), c, size=10.5, align=WD_ALIGN_PARAGRAPH.CENTER)

h2(doc, "（二）预期成果")
para(doc, "本课题预期完成以下几项成果：通过开题并完成开题报告书；搭建一套毫米波雷达数据采集与预处理原型系统；实现复杂场景成像与三维重构算法并形成可复现的实验结果；按学校规范撰写本科毕业论文，正文不少于 10000 字，并完成不少于 6000 印刷符号的外文翻译；整理关键图表、点云结果和核心代码说明，准备开题、中期和答辩 PPT。研究进展顺利的话，进一步争取形成学术论文、软件著作权或专利。")

# ============ 七、主要参考文献 ============
h1(doc, "七、主要参考文献")
refs = [
    "[1] 张远，何子恒，吴治．基于重心位移编码的毫米波雷达场景重建方法．清华大学学报（自然科学版），2026，66（9）：1844-1853．",
    "[2] HUSSEIN S, GUAN J, NARASHIMAN S, et al. 3D Object Reconstruction with mmWave Radars. arXiv:2504.12348, 2025.",
    "[3] DODDS L, BOROUSHAKI T, ZHOU K, et al. Non-Line-of-Sight 3D Object Reconstruction via mmWave Surface Normal Estimation. In: Proceedings of the 23rd Annual International Conference on Mobile Systems, Applications and Services (MobiSys 2025), 2025.",
    "[4] GENG R, et al. DREAM-PCD: Deep Reconstruction and Enhancement of mmWave Radar Pointcloud. IEEE Transactions on Image Processing, 2024.",
    "[5] 余亚男，贾勇，杜玲丽，等．基于时空 Transformer 的毫米波雷达三维人体姿态重构．信号处理，2024，40（10）：1910-1920．",
    "[6] 陈锟，韦顺军，蔡响，等．基于 RM 核算子学习驱动的非视距毫米波雷达三维成像方法．雷达学报（中英文），2026，15（1）：42-63．",
    "[7] Dense 3D Point Cloud Environmental Mapping Using Millimeter-Wave Radar. Sensors, 2024, 24(20): 6569.",
    "[8] WANG Y, CHEN T, WANG Z, et al. Single-Radar Bilateral 3D Near-Field Imaging for Mobile Robots. arXiv:2611.11296, 2026.",
    "[9] Moving-Least-Squares-Enhanced 3D Object Detection for 4D Millimeter-Wave Radar. Remote Sensing, 2025, 17(8): 1465.",
    "[10] Texas Instruments. TIDEP-01012: Imaging Radar Using Cascaded mmWave Sensor Reference Design.",
    "[11] ZHANG K, MENG X, WANG Q. A review of recent advancements and applications of 4D millimeter-wave radar in smart highways. Urban Lifeline, 2025, 3.",
    "[12] PENG X, TANG M, SUN H, et al. 4D mmWave Radar for Sensing Enhancement in Adverse Environments: Advances and Challenges. In: 2025 IEEE 28th International Conference on Intelligent Transportation Systems (ITSC), 2025.",
]
for rtext in refs:
    para(doc, rtext, size=10.5, indent=False, line=1.25, after=3)

# ============ 八、指导教师意见 ============
h1(doc, "八、指导教师意见")
para(doc, "", indent=False); para(doc, "", indent=False); para(doc, "", indent=False)
para(doc, "指导教师签名：____________________", size=12, align=WD_ALIGN_PARAGRAPH.RIGHT, indent=False)
para(doc, "年      月      日", size=12, align=WD_ALIGN_PARAGRAPH.RIGHT, indent=False)

doc.save(OUT)
print("SAVED:", OUT)
d2 = Document(OUT)
alltext = "\n".join(p.text for p in d2.paragraphs)
for c in ["基于毫米波雷达精准成像", "科学意义", "研究概况", "应用前景", "研究内容", "技术路线", "试验方案", "可行性分析", "研究计划", "预期成果", "指导教师意见", "表 1", "图 1", "图 2", "图 3", "图 4", "图 5"]:
    print(c, "OK" if c in alltext else "MISSING")
print("paragraphs:", len(d2.paragraphs))
print("tables:", len(d2.tables))
print("inline_shapes:", len(d2.inline_shapes))
