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
para(doc, "毫米波雷达工作在 30～300 GHz 频段，波长在 1～10 mm 之间，车载和机器人平台通常使用 60 GHz、77 GHz 和 79 GHz 三个频段，其中 77 GHz 在车载领域用得最多。雷达通过发射线性调频连续波（FMCW）并接收目标反射信号来工作，一次测量可以同时得到目标的距离、径向速度和方位角，对单个目标的测距精度在厘米量级。这套测量原理决定了它不依赖环境光，也不受被测物体表面纹理和颜色的影响。")
para(doc, "成像几何上，毫米波雷达在水平面通过天线阵列区分方位角，在垂直面通过俯仰天线区分俯仰角，配合距离维就构成距离—方位—高度的三维成像。距离分辨率由发射信号带宽决定，带宽越大、距离分辨能力越强；角分辨率由天线口径和虚拟通道数决定。77 GHz 频段的可用带宽通常在 4 GHz 左右，对应约 4 cm 的距离分辨率，而角分辨率受限于物理尺寸，正是毫米波雷达相对激光雷达的主要短板，也是本课题在算法层面要重点弥补的地方。")
para(doc, "与相机相比，毫米波雷达在夜间、逆光和浓雾下照常工作，但拿不到颜色和纹理信息，角分辨率也远低于相机。与激光雷达相比，毫米波雷达对雨雾和扬尘的耐受性更好，器件成本低得多，输出点云却稀疏得多，而且除了反射强度之外没有更多表观信息。三种传感器各有长短，实际系统中通常互为补充，毫米波雷达承担的是恶劣天气和全天候工况下的兜底感知。")
para(doc, "从硬件看，毫米波雷达的分辨率这几年提升得很快。TI 的单芯片 AWR2243 只有 12 个虚拟通道，方位角分辨率约 15°、俯仰约 30°；四芯片级联的 TIDEP-01012 参考设计把虚拟通道数大幅增加，方位角分辨率提高到 1.4° 左右，视场 ±70°，最远探测距离超过 350 m（文献 10）。一些 12 发 16 收的 4D 成像方案，水平角分辨率已经做到约 1°、垂直约 2°（文献 11、12）。分辨率上来之后，毫米波雷达从单纯的目标检测走向环境感知成为可能，这正是本课题的出发点。")
para(doc, "分辨率提升并没有消除毫米波在复杂场景下的固有困难。金属、玻璃这类光滑表面会发生镜面反射，能量被反射到别的方向，雷达收不到回波；走廊、房间、停车场这类封闭或半封闭空间里，信号会经地面和墙壁多次反射，产生位置偏移的虚假目标；目标被障碍物挡住时，雷达只能靠间接反射路径观测，也就是非视距成像；再加上输出点云本身稀疏，这四类问题叠加起来，让毫米波点云做三维重建时普遍出现残缺、错位和噪声。图 1 把这四类问题画了出来。")
add_figure(doc, FIG + "/fig1_problems.png", "图 1  复杂场景下毫米波雷达三维感知面临的主要问题")
para(doc, "这里所说的复杂场景，具体指的是地下停车场、施工工地、密集的室内家具环境以及车辆行人交错的道路这类场所。它们的共同点是有大量遮挡、光滑表面和封闭结构，信号传播路径远比开阔场景复杂，正好集中暴露毫米波雷达在镜面反射、多径和稀疏点云上的短板。选用这类场景做验证，能更真实地反映方法在实用条件下的表现。")
para(doc, "这些问题直接限制了毫米波雷达的应用深度。当前的毫米波感知大多停留在检测层面，即输出目标的位置和速度，离重建出物体的三维形状和场景结构还有距离。而自动驾驶的路径规划、机器人的抓取与导航、室内的人体行为分析，都希望感知系统能给出几何上可用的三维信息。把毫米波从检测推到三维重构，能明显拓宽它的应用面。")
para(doc, "本课题围绕复杂场景下毫米波雷达的精准成像和三维重构展开，研究数据采集、成像、点云增强和三维重建这几个关键环节。把这个链条做通，一方面为低成本、全天候的三维感知提供一条可落地的技术路径，作为相机和激光雷达之外的补充；另一方面，课题所依赖的信号处理与深度学习相结合的思路，对近场成像、非视距成像这些毫米波雷达长期没有解决好的问题也有参考价值。")

h2(doc, "（二）国内外研究概况、水平和发展趋势")
para(doc, "围绕毫米波雷达三维成像与重构，现有工作大致沿三条路线展开：以合成孔径和 MIMO 阵列为代表的信号处理成像，以网络模块和信号处理结合为代表的点云增强与重建，以及以表面法向估计和深度展开为代表的非视距成像。下面分别说明。")
para(doc, "信号处理路线可以追溯到合成孔径雷达。雷达在运动过程中连续收发，把不同时刻的回波相干叠加，等效于合成出一个更大的孔径，从而把方位向分辨率提高到远高于真实天线孔径的水平。后向投影（BP）是这一类方法里最常用的成像算法，它把每一条回波按收发—散射体的传播几何投回空间对应位置，逐点相干积累形成图像。对 MIMO 阵列，多个发射和接收天线组合出比物理天线数多得多的虚拟通道，配合距离徙动校正，可以得到距离—方位—高度的三维图像。这类方法的好处是物理过程清楚、不需要训练数据，代价是对阵列标定和平台运动误差比较敏感。")
para(doc, "毫米波成像还有近场与远场之分。远场假设波前是平面波，处理简单，但近距离时球面波前弯曲不可忽略，直接套用远场模型会产生距离徙动和散焦。移动机器人和室内场景恰恰以近距离为主，因此本课题的方法需要显式处理近场球面波前，这也是文献 8 把近场建模作为重点的原因。")
para(doc, "近两年针对移动机器人的工作开始把注意力放到单雷达和近场问题上。Wang 等人提出一种运动辅助的双侧近场成像框架，用步进频 MIMO 观测，按发射—散射体—接收的球面传播路径建模，再做双侧发射加权和滑动孔径后向投影，配合 Top-K 功率融合和高度分层提取，在单次前向扫描里重建机器人轨迹两侧的三维散射结构。在受控、办公室和走廊三种环境下，横向—前向定位误差分别为 4.65、5.63 和 5.98 cm，峰值背景比均超过 13 dB（文献 8）。这项工作说明，即使只用一台前向雷达，只要把近场波前和平台运动利用好，也能拿到可用的双侧结构信息。")
para(doc, "信号处理和深度学习结合的路线，针对毫米波点云的三个老问题——镜面信息丢失、角分辨率低、干扰严重——同时下手。DREAM-PCD 把流程拆成三个模块：非相干积累负责提高点云密度，合成孔径积累负责改善角分辨率，一个多帧去噪网络负责抑制干扰，三个模块串起来实现实时三维环境感知。作者同时发布了 RadarEyes 数据集，包含超过一百万帧、由两台正交单芯片雷达加上激光雷达和相机构成的室内数据，是目前该方向规模最大的公开数据集之一（文献 4）。")
para(doc, "RFconstruct 走的是自动驾驶方向。它先把两台正交放置的商用毫米波雷达的数据融合起来，再利用里程计信息做时域融合，把多次观测累积成更密的点云，最后由一个定制的编码器—解码器网络直接输出物体的三维形状。这个网络不需要预先知道目标的包围盒，因此对未知目标也能用。作者在车辆、自行车和行人三类目标上验证了重建效果，并与深度相机加激光雷达提取的真值做了对比（文献 2）。这两项工作共同说明，把雷达物理模型嵌进神经网络，能明显改善稀疏点云的重建质量。")
para(doc, "非视距成像这两年进展较快。mmNorm 放弃了传统的后向投影，改从毫米波反射中直接估计物体表面的法向场，再通过法向反演结构等值面并用优化求解精确表面。作者用 TI IWR1443 雷达配合 UR5e 机械臂搭了原型，在 60 多种日常物体、110 多次实测里拿到 96% 的三维 F-score，而最优基线只有 78%（文献 3）。法向估计这条思路绕开了点云稀疏的问题，从几何上直接恢复表面，给非视距重建提供了一种更稳的范式。")
para(doc, "国内在非视距方向也有跟进。陈锟等把 RM 核算子学习和深度展开、稀疏重构结合起来，做非视距毫米波三维成像，通过把物理成像算子融入网络层来缓解多径散射带来的病态问题（文献 6）。余亚男等用时空 Transformer 做毫米波三维人体姿态重构，同时建模帧内的空间结构和帧间的时间演化（文献 5）。张远等则用人体重心的相对位移轨迹编码来刻画人—物交互的宏观动态，据此重建场景（文献 1）。这几项工作说明，把运动、时序和几何先验引入重构，是提高毫米波三维感知能力的有效手段。")
para(doc, "环境和目标层面的工作也在推进。Zeng 等面向 MIMO 雷达做稠密三维点云环境建图，直接回应了点云稀疏这一建图难题（文献 7）；还有工作用移动最小二乘增强 4D 毫米波雷达点云来提升三维目标检测（文献 9）。硬件上，毫米波雷达正从传统 3D（距离—方位—多普勒）走向 4D（增加俯仰维），级联 MIMO 和超大规模阵列让角分辨率持续提升（文献 11、12），传感器进步反过来对上游重建算法提出更高要求，也提供了更丰富的数据。")
para(doc, "数据与评价层面也在逐步规范化。公开数据集方面，RadarEyes 提供了室内场景下双正交雷达加激光雷达、相机的大规模对齐数据，mmNorm 的实验覆盖了 60 多种日常物体，这些数据为算法复现和对比提供了基础。评价指标方面，点云与网格重建常用 Chamfer 距离和 F-score 度量形状相似度，成像质量常用 PSNR 和 SSIM，系统层面则看帧率与定位误差。不过各工作在这些指标的取法上并不完全一致，这也是后面需要统一的地方。")
add_figure(doc, FIG + "/fig5_metrics.png", "图 2  代表性方法的定量结果（数据引自原始文献）")
para(doc, "三条路线各有侧重，也各有代价。信号处理路线可解释、不需要数据，但依赖精确标定和运动估计；深度学习路线在稀疏点云上效果明显，却需要数据和算力，泛化到新场景仍有不确定性；非视距路线在特定几何假设下精度很高，离通用场景还有距离。把三者结合起来，正是本课题的基本思路。")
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
para(doc, "把上述工作放在一起，仍能归纳出几个没有解决好的问题。其一是精度与完整性难以兼顾，点云增强能提高密度，却容易引入虚假点，精度和完整性常常此消彼长。其二是非视距与多径场景缺少通用的成像模型，现有方法大多针对特定的几何假设设计，换一个场景就需要重新标定或重新训练，泛化能力有限。其三是实时性与重建质量互相牵制，DREAM-PCD 一类方法能做到实时，但重建粒度较粗；mmNorm 精度高，却依赖机械臂扫描和离线优化。其四是评价标准不统一，各工作使用的指标、真值和场景差别很大，横向比较困难，难以判断哪种方法真正占优。其五是从算法到嵌入式平台仍有距离，多数方法运行在 GPU 或高性能工控机上，离车载和机器人端的低功耗部署还有明显差距。其六是数据稀缺，公开的毫米波三维重构数据集不多，RadarEyes 等仍以室内为主，复杂室外遮挡场景的数据更少，制约了数据驱动方法的训练和评估。本课题主要围绕前三个问题展开，尝试在精度、完整性和实时性之间找一个可用的折中。")

h2(doc, "（三）应用前景")
para(doc, "本课题的成果可以落到几类实际场景里。自动驾驶和高级辅助驾驶中，毫米波可以作为相机、激光雷达在雨雾、扬尘、逆光条件下的补充感知通道，参与道路边界、障碍物和可通行区域的三维重建。移动机器人和无人配送中，可用于室内外建图、避障和导航，尤其在仓库、地下车库这些光照条件差、结构又封闭的场所。智慧养老和安防中，可用于非接触式的人体姿态与行为监测，兼顾隐私保护。工业检测和应急救援中，则可以利用毫米波穿透烟雾、粉尘的能力做环境感知和目标定位。")
para(doc, "随着 4D 成像雷达和低成本单芯片雷达的普及，毫米波三维重构技术的落地条件正在成熟。上游的硬件成本在下降、分辨率在提升，下游的自动驾驶和机器人对全天候感知的需求在增加，两者之间缺的正是一套能把稀疏点云变成可用三维结构的方法，这也是本课题要补上的一环。")
para(doc, "就本课题而言，最直接的落脚点是移动机器人和自动驾驶这两个场景，因为它们对毫米波全天候感知的需求最迫切，评价体系也相对成熟。室内感知和工业检测则作为延伸场景，用来检验方法在不同环境下的泛化能力。")
para(doc, "长期来看，毫米波三维重构还有望和摄像头、激光雷达做前融合，把三种传感器的点云和图像统一到一个坐标系里联合重建，这样既能保留视觉的纹理和颜色，又能借助毫米波补足恶劣工况下的几何信息。这一步超出了本课题的范围，但课题成果可以作为其中的毫米波通道直接复用。")

# ============ 三、研究内容 ============
h1(doc, "三、研究内容")
para(doc, "围绕复杂场景下毫米波雷达精准成像与三维重构这一总目标，课题按六个部分展开，整体框架见图 3。")
para(doc, "课题最终要达成的目标有五个：掌握毫米波雷达精准成像与复杂场景三维重构的基本原理和关键技术；设计并实现一套适用于复杂场景的毫米波三维重构方案；提出有效的点云增强与三维重建算法，提升重构的精度、完整性和抗干扰能力；通过仿真和实测验证方法有效性，形成可实用的技术原型；完成符合本科毕业论文规范的完整论文并顺利通过答辩。这五个目标由易到难，前面的目标是后面目标的基础。")
add_figure(doc, FIG + "/fig3_contents.png", "图 3  研究内容总体框架")

h2(doc, "（一）技术现状分析")
para(doc, "这部分先把毫米波雷达三维感知的现有方法系统梳理一遍，覆盖合成孔径、MIMO 阵列、近场成像、非视距成像和深度学习重建几条线，重点弄清复杂场景下稀疏点云、多径干扰、遮挡这三类问题的成因，以及现有方法各自的适用范围和代价。梳理的产物是一份文献综述和一张方法对比表，用来确定本课题的技术切入点。")
para(doc, "梳理时特别关注两点。一是评价指标和真值的口径，不同工作使用的指标差异很大，只有把口径对齐，后面的对比才有意义。二是各方法对数据和算力的要求，这直接决定哪些方法可以移植到本课题的平台上。这两点会直接影响后续环节的技术选型。")

h2(doc, "（二）数据采集与预处理系统设计")
para(doc, "先确定雷达的频段、带宽、chirp 配置和天线阵列参数，再设计多视角、多帧的数据采集方案。频段和带宽决定距离分辨率和探测距离，天线阵列和 MIMO 配置决定角分辨率，这些参数需要在成本、体积和性能之间权衡。采集方案上，考虑用 TI 毫米波雷达评估板配合转台或移动底盘，通过机械旋转或平台运动获得多个视角，弥补单帧角分辨率不足的问题。")
para(doc, "预处理环节研究点云去噪、坐标配准、时域融合和增强的方法，目标是给后面的成像和重构提供一份对齐良好、噪声可控的输入。多视角数据需要先做空间配准，把不同时刻、不同视角的点云统一到同一坐标系；多帧数据需要做时域融合，利用里程计或回环检测把帧间信息累积起来。这一环节的输出质量直接决定了后续成像和重构的上限。")
para(doc, "数据层面还需要确定存储格式和处理链路。原始回波以 ADC 采样的复数形式保存，信息最全但体量大，适合离线成像；点云形式轻量，适合后续的补全和重建。实际流程会先保存原始回波用于成像算法开发，成像后再输出点云供重构环节使用，两者分开存储，避免在数据格式上互相牵制。")

h2(doc, "（三）复杂场景成像算法")
para(doc, "研究近场成像、合成孔径处理、非视距成像和点云密度提升方法，重点解决遮挡和多径条件下结构信息的恢复。近场成像要处理球面波前带来的距离徙动，合成孔径处理要利用平台运动提高方位分辨率，非视距成像则要借助多次反射路径把遮挡区域的结构补出来。")
para(doc, "图 4 给出了从原始稀疏点云到增强点云的预期效果示意。实际实现会从后向投影这一类成熟算法起步，逐步加入非相干积累和合成孔径处理，再针对遮挡和多径做专门的改进，最后在自采数据和开源数据集上验证。")
add_figure(doc, FIG + "/fig4_densify.png", "图 4  点云增强效果示意（合成数据，用于说明目标效果）")

h2(doc, "（四）三维重构关键技术")
para(doc, "研究点云补全、形状重建、场景语义理解以及深度学习驱动的重构网络。点云补全解决稀疏和残缺问题，形状重建把离散点变成连续的表面或网格，语义理解则为场景里的物体赋予类别信息。")
para(doc, "实现上借鉴 DREAM-PCD 的多模块结构和 RFconstruct 的编码器—解码器设计，把非相干积累、合成孔径等信号处理环节作为网络的前置或内部模块，再针对复杂场景的遮挡与多径做调整。训练数据优先用 RadarEyes 等公开数据集，再用自采数据做微调。")
para(doc, "网络结构上，点云补全可以参照基于点集学习的补全网络，形状重建可以尝试隐式神经表示这类能输出连续表面的方法，具体结构在实现时结合公开数据集的复现结果再定。选择的标准是先把结果做出来、可比较，再逐步替换成更适合复杂场景的模块。")

h2(doc, "（五）系统集成与实验验证")
para(doc, "把采集、成像、重构三个模块集成为一个原型系统，在室内外复杂场景里测试，从精度、完整性、实时性和鲁棒性四个维度评估。精度看重建结果与真值的吻合程度，完整性看遮挡区域是否补全，实时性看端到端的处理帧率，鲁棒性看不同光照、天气和场景下的稳定性。")
para(doc, "评价指标采用 Chamfer 距离、F-score、RMSE、点云密度和帧率，并与后向投影、DREAM-PCD、RFconstruct 等代表性方法在相同数据上对比。实验设计上设置室内和室外两组场景，分别覆盖视距、非视距、多径和遮挡条件。")

h2(doc, "（六）应用场景探索与性能优化")
para(doc, "面向自动驾驶、机器人导航、室内感知这几个典型场景做适配，观察方法在不同场景下的表现和局限。自动驾驶场景看重远距离和实时性，机器人导航看重近场完整性和鲁棒性，室内感知看重人体和家具的细节，各自的要求不同。")
para(doc, "根据场景反馈调整参数和结构，形成一份关于适用范围和优化方向的结论。这一部分的工作也能反过来检验前面几个环节的设计是否合理，为论文的结论部分提供材料。")
h2(doc, "（七）各部分之间的相互关系")
para(doc, "六个部分里，技术现状分析确定方向，数据采集与预处理提供输入，成像算法和三维重构是核心，系统集成与验证检验效果，应用场景探索给出适用范围。其中成像和重构是工作量最大、也最出成果的两个环节，其余部分围绕它们展开。前期的重点是先把采集到重构的链路跑通，后期再把精力放到精度和完整性的提升上。")
para(doc, "说明：第（三）、（四）部分在仿真或初步实测取得结果后，会补充本课题自己的结果组图，目前先以合成示意和文献数据（图 4、图 2）占位。")

# ============ 四、研究方法与技术路线 ============
h1(doc, "四、拟采取的研究方法、技术路线、实验方案及可行性分析")
h2(doc, "（一）研究方法")
para(doc, "整个工作以文献研究为基础，先吃透毫米波成像、非视距成像、点云补全和三维重建的现有模型与算法，明确哪些环节可以直接沿用、哪些需要改进。在此基础上做理论建模，建立 MIMO 和近场球面波前条件下的雷达回波信号模型，把成像和点云生成过程写成可以计算的数学形式。")
para(doc, "算法层面采取传统信号处理与深度学习相结合的做法：后向投影、合成孔径、非相干积累负责把回波变成点云并提高密度，编码器—解码器、Transformer 和点云网络负责补全和重建。仿真在 MATLAB 和 Python 上完成，先在可控条件下验证每一步的正确性，再把整套流程搬到真实数据上。")
para(doc, "实测验证则自行搭建采集平台，在室内外典型场景采集数据，用激光雷达和深度相机作为真值，定量评价方法性能。这样从文献到建模、再到仿真和实测，每一步都有对应的检验手段，中间任何一个环节出问题都能定位到具体步骤。")
para(doc, "工具方面，雷达数据采集用 TI 的 mmWave Studio 和评估板配套 SDK，仿真用 MATLAB 和 Python，深度学习用 PyTorch，机器人集成和点云可视化用 ROS2 与 PCL。开源代码方面，mmNorm 和 DREAM-PCD 都公开了实现和部分数据，可以作为起步的参照。")
h2(doc, "（二）技术路线")
para(doc, "技术路线按数据采集、预处理、成像、点云增强、三维重构、评估优化六个阶段依次推进，形成闭环，见图 5。前一个阶段的输出是后一个阶段的输入，评估阶段的结果再反馈回来调整前端的参数和算法。")
para(doc, "六个阶段里，数据采集和预处理解决的是输入质量问题，成像和点云增强解决的是点云密度和精度问题，三维重构解决的是形状完整性问题，评估优化则把前面的结果统一到可比较的指标下。整个流程不需要一次做完，可以先在仿真和公开数据集上跑通，再逐步替换成自采数据。")
add_figure(doc, FIG + "/fig2_route.png", "图 5  总体技术路线")

# ============ 五、试验方案与可行性分析 ============
h1(doc, "五、试验方案与可行性分析")
h2(doc, "（一）试验方案")
para(doc, "试验分仿真和实测两个层次推进。仿真阶段用 MATLAB 和 Python 搭建雷达回波与点云生成环境，设定不同目标形状、噪声水平和多径条件，先验证成像与重构算法在可控场景下的正确性，再逐步加入遮挡、非视距等复杂因素。仿真阶段的价值在于每个环节的输入和中间结果都已知，可以单独检验每一步的误差来源，这是真实数据做不到的。")
para(doc, "实测阶段搭建硬件平台，以 TI 毫米波雷达评估板为核心，配合转台或移动底盘实现多视角采集，激光雷达和深度相机同步记录真值。场景上设置室内和室外两组：室内包括走廊、房间和带遮挡的布局，室外包括道路、停车场和行人车辆。两组场景合起来覆盖视距、非视距、多径和遮挡等典型条件，保证评估结果有代表性。")
para(doc, "实测前需要先把真值系统和雷达做标定，把激光雷达、深度相机和毫米波雷达统一到同一坐标系，这一步的精度直接影响后面评价指标的可信度。采集时固定扫描路线和触发方式，保证不同场景、不同方法之间的数据可比。真值方面，激光雷达提供点云级真值，深度相机提供网格级真值，两者结合可以覆盖点云和形状两套评价口径。")
para(doc, "评价指标在三个层面分别定义。点云与网格层面采用 Chamfer 距离、F-score 和 RMSE，衡量重建形状与真值的吻合程度；图像层面采用 PSNR 和 SSIM，考察距离—方位—高度图像的还原质量；系统层面统计点云密度、重建完整率和帧率，评估方法在真实平台上的可用性。对比实验选取后向投影、DREAM-PCD、RFconstruct 等代表性方法，在相同数据集上比较，以说明本方法的优势和不足。")
para(doc, "除了横向对比，还会做消融实验，逐项验证非相干积累、合成孔径和多帧去噪等模块各自的贡献，弄清每个环节对最终指标的提升幅度。这样既能说明方法有效，也能说明有效的原因，避免把整体提升归因到错误的环节上。")
para(doc, "考虑到毫米波点云稀疏、实测数据采集周期较长，试验上先借助开源数据集和仿真结果把算法调通，再迁移到自采数据上做最终验证。这样既能降低进度风险，也能保证在论文阶段有足够的实验结果支撑结论。评价指标和真值方案在前期就固定下来，避免后期因口径不一致而返工。")
h2(doc, "（二）可行性分析")
para(doc, "从理论上看，毫米波成像、MIMO 阵列和三维重建已经有比较成熟的理论体系，课题所依赖的信号处理和深度学习两条路线都有大量可参考的工作，本课题的参考文献覆盖了成像、增强、非视距重建和场景理解几个方向，研究思路有据可循。从硬件上看，实验室具备毫米波雷达评估板、转台和移动平台，也有激光雷达和深度相机可以提供真值，满足采集和验证的基本需要。")
para(doc, "从软件上看，MATLAB、Python、PyTorch、ROS2 这一套工具链成熟，mmNorm、DREAM-PCD 等还有开源代码和数据集可以参考，可以明显降低实现成本。数据方面，RadarEyes 等公开数据集可以直接用于算法调试，自采数据用于最终验证，两条腿走路能减少对单一数据来源的依赖。")
para(doc, "从前期基础看，本课题所需的雷达原理、信号处理、机器学习和机器人系统等课程内容在培养方案里都有覆盖，团队具备机器人平台和毫米波雷达的开发经验，导师方向与课题直接相关，可以提供设备和指导上的支撑。这些条件保证了课题在人员、设备和指导上都有保障。")
para(doc, "为了降低不确定性，课题在设计上预留了备选方案：如果级联雷达的实测数据达不到预期，就先用单芯片雷达加机械扫描的方式采集，牺牲一些实时性换数据质量；如果深度学习方法在自采数据上效果不佳，就以信号处理成像为主、深度学习做后处理增强。这样无论哪条路受阻，都能保证主线进度。")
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
para(doc, "本课题预期完成以下几项成果：通过开题并完成开题报告书；搭建一套毫米波雷达数据采集与预处理原型系统；实现复杂场景成像与三维重构算法并形成可复现的实验结果；按学校规范撰写本科毕业论文，正文不少于 10000 字，并完成不少于 6000 印刷符号的外文翻译；整理关键图表、点云结果和核心代码说明，准备开题、中期和答辩 PPT。")
para(doc, "研究进展顺利的话，进一步争取形成学术论文、软件著作权或专利。论文的核心内容预计集中在成像算法和三维重构两个环节，这两部分的可复现结果会作为答辩时展示的重点。")
para(doc, "进度上，成像算法计划在 2027 年 1 月前基本完成，三维重构在 2027 年 3 月前形成初步结果，之后集中做实验验证和论文撰写，为中期检查和正式答辩留出充足时间。")
para(doc, "最终论文会围绕技术路线图里的几个阶段组织章节，正文重点放在成像算法和三维重构上，实验部分给出仿真和实测两组结果，并附上关键图表和核心代码说明，保证成果可复现、可核查。")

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

# ============ 附录：缩略语表 ============
h1(doc, "附录：缩略语表")
abbr = [
 ("FMCW", "线性调频连续波，毫米波雷达常用的调制方式，通过扫频测量目标的距离与速度"),
 ("MIMO", "多输入多输出，多个发射与接收天线组合出更多虚拟通道"),
 ("SAR", "合成孔径雷达，利用平台运动合成大孔径以提高方位分辨率"),
 ("BP", "后向投影，按传播几何把回波投回空间的成像算法"),
 ("NLOS", "非视距，目标不在雷达直视线内、需借反射路径观测的情形"),
 ("LiDAR", "激光雷达，本课题中用于提供点云级真值"),
 ("4D", "距离、方位、俯仰、速度四个维度，指 4D 毫米波雷达"),
 ("F-score", "衡量重建形状与真值相似程度的综合指标"),
 ("Chamfer", "Chamfer 距离，度量两组点集之间平均最近距离"),
 ("RMSE", "均方根误差，衡量重建与真值的偏差"),
 ("PSNR / SSIM", "峰值信噪比 / 结构相似性，图像域重建质量指标"),
 ("PBR", "峰值背景比，衡量成像聚焦质量的指标"),
 ("FPS", "帧率，反映系统实时性"),
 ("ROS2", "第二代机器人操作系统，用于平台集成与数据分发"),
 ("PCL", "点云库，用于点云处理与可视化"),
 ("COTS", "商用现货，指可直接购买的成品雷达器件"),
]
at = doc.add_table(rows=len(abbr), cols=2)
at.alignment = WD_TABLE_ALIGNMENT.CENTER
borders(at)
aw = [Cm(4.0), Cm(11.5)]
for row in at.rows:
    for i, c in enumerate(row.cells):
        c.width = aw[i]
for ri, (k, v) in enumerate(abbr):
    set_cell(at.cell(ri, 0), k, size=10, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    set_cell(at.cell(ri, 1), v, size=10)

# ============ 八、指导教师意见 ============
h1(doc, "八、指导教师意见")
para(doc, "", indent=False); para(doc, "", indent=False); para(doc, "", indent=False)
para(doc, "指导教师签名：____________________", size=12, align=WD_ALIGN_PARAGRAPH.RIGHT, indent=False)
para(doc, "年      月      日", size=12, align=WD_ALIGN_PARAGRAPH.RIGHT, indent=False)

doc.save(OUT)
print("SAVED")

d2 = Document(OUT)
alltext = "\n".join(p.text for p in d2.paragraphs)
cn = sum(1 for ch in alltext if '\u4e00' <= ch <= '\u9fff')
for c in ["科学意义", "研究概况", "应用前景", "研究内容", "技术路线", "试验方案", "可行性分析", "研究计划", "预期成果", "表 1", "图 1", "图 5"]:
    print(c, "OK" if c in alltext else "MISSING")
print("paragraphs:", len(d2.paragraphs), "tables:", len(d2.tables), "images:", len(d2.inline_shapes), "cn_chars:", cn)
