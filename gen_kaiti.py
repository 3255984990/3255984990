# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"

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
    return para(doc, text, size=15, bold=False, indent=False, before=12, after=6, font="黑体")

def h2(doc, text):
    return para(doc, text, size=12, bold=True, indent=False, before=6, after=3, font="黑体")

def set_cell(cell, text, size=10.5, bold=False, font="宋体", align=WD_ALIGN_PARAGRAPH.LEFT):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.line_spacing = 1.2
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

doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21); sec.page_height = Cm(29.7)
sec.top_margin = Cm(2.5); sec.bottom_margin = Cm(2.5)
sec.left_margin = Cm(3.0); sec.right_margin = Cm(2.5)

normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(12)
normal.element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "宋体")

# ===== 封面 =====
para(doc, "", indent=False)
para(doc, "", indent=False)
para(doc, "华中农业大学", size=22, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, font="黑体")
para(doc, "学士学位论文开题报告书", size=26, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, before=6, after=24, font="黑体")
para(doc, "题目：基于毫米波雷达精准成像的复杂场景三维重构技术开发", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, before=12, after=12)
para(doc, "", indent=False)
para(doc, "", indent=False)
para(doc, "姓    名：  林  志", size=14, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=6)
para(doc, "专    业：  机械工程（机械 2308）", size=14, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=6)
para(doc, "指导教师：  ______________", size=14, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=6)
para(doc, "学    院：  工学院", size=14, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=6)
para(doc, "日    期：  2026 年 11 月", size=14, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=6)
doc.add_page_break()

# ===== 基本信息 =====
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

set_cell(t.cell(1,0), "姓    名", bold=True)
set_cell(t.cell(1,1), "林  志")
set_cell(t.cell(1,2), "学    号", bold=True)
set_cell(t.cell(1,3), "____________")

set_cell(t.cell(2,0), "专    业", bold=True)
set_cell(t.cell(2,1), "机械工程（机械 2308）")
set_cell(t.cell(2,2), "指导教师", bold=True)
set_cell(t.cell(2,3), "____________")

set_cell(t.cell(3,0), "工    号", bold=True)
set_cell(t.cell(3,1), "____________")
set_cell(t.cell(3,2), "职    称", bold=True)
set_cell(t.cell(3,3), "____________")

set_cell(t.cell(4,0), "课题来源", bold=True)
set_cell(t.cell(4,1), "教师科研项目（以系统填报为准）")
set_cell(t.cell(4,2), "依托或参加教师科研项目名称", bold=True)
set_cell(t.cell(4,3), "____________")

# ===== 二、科学依据 =====
h1(doc, "二、科学依据（包括课题的科学意义；国内外研究概况、水平和发展趋势；应用前景等）")
h2(doc, "（一）课题的科学意义")
para(doc, "毫米波雷达通常指工作在 30～300 GHz（波长约 1～10 mm）的雷达，车载与机器人领域常用 60 GHz、77 GHz 和 79 GHz 频段。与激光雷达和视觉相机相比，毫米波雷达对光照不敏感、能够穿透烟雾与粉尘、受雨雪强干扰影响小，且成本较低、可直接测量目标径向速度，已广泛用于自动驾驶、移动机器人、智能安防与室内感知等场景。但毫米波雷达波束宽、角分辨率低，原始点云稀疏；金属与光滑表面产生的镜面反射会使大量回波信息丢失；在走廊、房间、车辆遮挡等复杂场景中，多径效应与非视距（Non-Line-of-Sight，NLOS）传播又会引入虚假目标与定位偏差。因此，如何从毫米波雷达数据中获得高精度、稠密、完整的三维场景，仍是一个具有挑战性的科学问题。")
para(doc, "本课题以“精准成像＋三维重构”为主线，面向复杂场景中的稀疏点云、多径干扰与遮挡问题，研究毫米波雷达数据采集、成像与三维重建的关键技术。其科学意义在于：一是探索毫米波雷达在复杂环境下由“目标检测”走向“成像与场景理解”的可行路径，为低成本、全天候三维感知提供理论支撑；二是将雷达信号处理与深度学习重建方法相结合，研究面向稀疏、含噪点云的三维重构新方法；三是通过室内外实测验证方法的有效性，形成可复用的技术原型，为自动驾驶与机器人导航等应用提供参考。")

h2(doc, "（二）国内外研究概况、水平和发展趋势")
para(doc, "围绕毫米波雷达三维成像与重构，国内外研究大致可分为三条技术路线。")
para(doc, "第一，“信号处理驱动”的成像路线。以合成孔径雷达（SAR）、多输入多输出（MIMO）阵列、后向投影（BP）和近场球面波前建模为代表，通过相干积累提高方位向分辨率。针对移动机器人仅凭一台前向雷达难以同时观测路径两侧结构的问题，有研究提出运动辅助的双侧近场成像框架：利用双侧发射加权获得宽带方向加权，再以滑动孔径后向投影完成相干聚焦，从而在单次前向扫描中重建机器人轨迹两侧的三维散射结构，横向与前向定位误差分别约为 4.65 cm、5.63 cm 和 5.98 cm，峰值背景比超过 13 dB（文献 8）。此类方法不依赖学习得到的场景表示，物理一致性与可解释性较好。")
para(doc, "第二，“信号处理＋深度学习”的融合路线。毫米波点云存在镜面信息丢失、角分辨率低和干扰严重三大难题。DREAM-PCD 将非相干积累（增加点云密度）、合成孔径积累（提升角分辨率）与“真实—去噪”多帧网络（抑制干扰）三个模块组合，并构建了包含百万帧的 RadarEyes 室内数据集，在重建质量、泛化能力和实时性上均有提升（文献 4）。RFconstruct 面向自动驾驶，先融合两台正交安装雷达的数据并进行里程计感知的时域融合，再以定制的编码器—解码器网络，在不依赖目标先验包围盒的情况下重建车辆、自行车与行人的三维形状（文献 2）。上述工作表明，将雷达物理模型与数据驱动模型结合，是提升稀疏点云重构质量的有效途径。")
para(doc, "第三，“非视距与几何先验”的重建路线。针对镜面反射与遮挡导致的非视距成像问题，mmNorm 放弃传统的后向投影，改为直接从毫米波反射中估计物体表面法向场，再由法向场反演结构等值面并优化求解精确表面；在 60 余类日常物体、110 余次实测中取得 96% 的三维 F-score，显著优于 78% 的最优基线（文献 3）。国内学者则提出基于 RM 核算子学习驱动的非视距毫米波雷达三维成像方法，围绕多径散射、深度展开与稀疏重构展开研究（文献 6）。此外，基于时空 Transformer 的三维人体姿态重构（文献 5）、基于重心位移编码的场景重建（文献 1）、基于移动最小二乘增强的 4D 毫米波雷达三维目标检测（文献 9）以及面向 MIMO 雷达的稠密三维点云环境建图（文献 7）等工作，分别从人体姿态、人—物交互、目标检测与环境建图等角度拓展了毫米波雷达三维感知的边界。")
para(doc, "总体来看，该方向正由“单帧、稀疏、检测级”向“多帧、稠密、重建级”演进，呈现三个明显趋势：一是物理模型与深度学习深度融合，兼顾可解释性与泛化能力；二是从视距成像走向非视距、遮挡与多径场景；三是从离线处理走向实时、嵌入式部署，并伴随大规模数据集与仿真平台的建立。然而，面向复杂场景的“精准成像—点云增强—三维重构”一体化方案仍不成熟，尤其在精度、完整性与实时性的平衡上仍有较大研究空间。")

h2(doc, "（三）应用前景")
para(doc, "本课题成果可服务于多类真实场景：在自动驾驶与高级辅助驾驶中，可作为摄像头与激光雷达在雨雾、扬尘、逆光等恶劣条件下的冗余感知手段；在移动机器人与无人配送中，可用于室内外三维建图、避障与导航；在智慧养老与安防中，可用于非接触式人体姿态与行为监测；在工业检测与应急救援中，可利用毫米波穿透烟雾、粉尘的能力进行环境感知与目标定位。随着 4D 成像雷达与低成本单芯片雷达的普及，毫米波三维重构技术具有较好的产业化前景。")

# ===== 三、研究内容 =====
h1(doc, "三、研究内容")
para(doc, "围绕“复杂场景下毫米波雷达精准成像与三维重构”这一总目标，拟开展以下六方面研究：")
para(doc, "1. 毫米波雷达精准成像与三维重构技术现状分析。系统梳理 SAR、MIMO、近场成像、非视距成像与深度学习等方法，重点分析复杂场景下稀疏点云、多径干扰、遮挡等问题的成因与现有对策，明确本课题的技术切入点。")
para(doc, "2. 毫米波雷达数据采集与预处理系统设计。完成雷达参数（频段、带宽、chirp 配置、天线阵列）优化，设计多视角／多帧数据采集方案，研究点云去噪、坐标配准、时域融合与增强方法，为后续成像与重构提供高质量输入。")
para(doc, "3. 复杂场景毫米波成像算法研究。研究近场成像、合成孔径处理、非视距成像与点云密度提升方法，探索在遮挡、多径条件下恢复场景结构信息的成像策略。")
para(doc, "4. 三维重构关键技术研究。研究点云补全、形状重建、场景语义理解以及深度学习驱动的重构网络，提升稀疏、含噪点云的重构精度与完整性。")
para(doc, "5. 系统集成与实验验证。将采集、成像与重构模块集成为原型系统，在室内外复杂场景开展测试，从精度、完整性、实时性与鲁棒性四个维度进行评估。")
para(doc, "6. 应用场景探索与性能优化。面向自动驾驶、机器人导航、室内感知等典型场景进行适配与优化，分析方法的适用范围与局限。")

# ===== 四、研究方法、技术路线、实验方案及可行性 =====
h1(doc, "四、拟采取的研究方法、技术路线、实验方案及可行性分析")
h2(doc, "（一）研究方法")
para(doc, "1. 文献研究法：系统研读毫米波成像、非视距成像、点云补全与三维重建相关文献，提炼可借鉴的模型与算法。")
para(doc, "2. 理论建模法：建立 MIMO 与近场球面波前条件下的雷达回波信号模型，推导成像与点云生成的数学表达。")
para(doc, "3. 仿真实验法：基于 MATLAB／Python 搭建雷达仿真环境，在可控条件下验证成像与重构算法。")
para(doc, "4. 算法设计法：将传统信号处理（BP、SAR、非相干积累）与深度学习（编码器—解码器、Transformer、点云网络）相结合，设计面向复杂场景的成像与重构算法。")
para(doc, "5. 实测验证法：搭建毫米波雷达采集平台，在室内外典型场景采集数据，以激光雷达／深度相机为真值，定量评价方法性能。")

h2(doc, "（二）技术路线")
para(doc, "总体技术路线为“数据采集 → 预处理 → 成像 → 点云增强 → 三维重构 → 评估优化”的闭环：")
para(doc, "① 搭建雷达采集平台，完成参数配置与多视角／多帧采集；")
para(doc, "② 对原始回波进行去噪、坐标配准与时域融合；")
para(doc, "③ 采用近场／SAR／非视距成像算法生成三维点云或距离—方位—高度图像；")
para(doc, "④ 通过非相干积累、合成孔径与学习式去噪提升点云密度与质量；")
para(doc, "⑤ 采用点云补全与形状重建网络完成三维重构；")
para(doc, "⑥ 以激光雷达／深度相机为真值，评估精度、完整性、实时性与鲁棒性，并迭代优化。")

h2(doc, "（三）实验方案")
para(doc, "1. 硬件平台：选用 TI AWR／IWR 系列（或同等）毫米波雷达评估板，配合转台、机械臂或移动底盘实现多视角采集；以激光雷达和深度相机提供真值。")
para(doc, "2. 场景设计：设置室内（走廊、房间、遮挡）与室外（道路、停车场、行人／车辆）两类场景，覆盖视距、非视距、多径与遮挡等典型条件。")
para(doc, "3. 评价指标：点云／网格层面采用 Chamfer 距离、F-score 与 RMSE；图像层面采用 PSNR／SSIM；系统层面统计点云密度、重建完整率与帧率（FPS）。")
para(doc, "4. 对比实验：与 BP、SAR、DREAM-PCD、RFconstruct 等代表性方法进行对比，分析本方法的优势与不足。")

h2(doc, "（四）可行性分析")
para(doc, "1. 理论基础可行：毫米波成像、MIMO 阵列与三维重建已有较成熟的理论体系，本课题参考文献覆盖信号处理、深度学习与非视距成像三条主线，可为研究提供支撑。")
para(doc, "2. 硬件条件可行：实验室具备毫米波雷达评估板、机器人／转台平台及激光雷达、深度相机等真值设备，可满足采集与验证需要。")
para(doc, "3. 软件条件可行：MATLAB、Python、PyTorch、ROS2 等工具链成熟，开源数据集与代码（如 mmNorm、DREAM-PCD）可作参考。")
para(doc, "4. 时间安排可行：课题按“文献—平台—成像—重构—验证—论文”分阶段推进，各阶段任务量适中，进度留有缓冲。")
para(doc, "5. 风险与对策：毫米波点云稀疏、实测数据获取周期较长是主要风险；拟通过仿真与开源数据集先行验证算法，再逐步过渡到实测，以降低进度风险。")

# ===== 五、研究计划及预期成果 =====
h1(doc, "五、研究计划及预期成果")
h2(doc, "（一）研究计划")
para(doc, "根据课题任务书要求，研究进度安排如下：")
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
sw = [Cm(3.4), Cm(8.4), Cm(3.7)]
for row in st.rows:
    for i, c in enumerate(row.cells):
        c.width = sw[i]
heads = ["时间段", "主要工作内容", "预期成果"]
for i, htext in enumerate(heads):
    set_cell(st.cell(0, i), htext, size=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
for ri, (a, b, c) in enumerate(sched, start=1):
    set_cell(st.cell(ri, 0), a, size=10.5, align=WD_ALIGN_PARAGRAPH.CENTER)
    set_cell(st.cell(ri, 1), b, size=10.5)
    set_cell(st.cell(ri, 2), c, size=10.5, align=WD_ALIGN_PARAGRAPH.CENTER)

h2(doc, "（二）预期成果")
para(doc, "1. 完成《华中农业大学学士学位论文开题报告书》并通过开题；")
para(doc, "2. 完成毫米波雷达数据采集与预处理原型系统；")
para(doc, "3. 实现复杂场景成像与三维重构算法，形成可复现的实验结果；")
para(doc, "4. 撰写符合学校规范的本科毕业论文（正文不少于 10000 字），并完成外文翻译（不少于 6000 印刷符号）；")
para(doc, "5. 整理关键图表、点云结果与核心代码说明，准备开题、中期与答辩 PPT；")
para(doc, "6. 视研究进展，争取形成学术论文、软件著作权或专利等成果。")

# ===== 六、主要参考文献 =====
h1(doc, "六、主要参考文献")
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
]
for rtext in refs:
    para(doc, rtext, size=10.5, indent=False, line=1.25, after=3)

# ===== 七、指导教师意见 =====
h1(doc, "七、指导教师意见")
para(doc, "", indent=False)
para(doc, "", indent=False)
para(doc, "", indent=False)
para(doc, "指导教师签名：____________________", size=12, align=WD_ALIGN_PARAGRAPH.RIGHT, indent=False)
para(doc, "年      月      日", size=12, align=WD_ALIGN_PARAGRAPH.RIGHT, indent=False)

doc.save(OUT)
print("SAVED:", OUT)

# verify
d2 = Document(OUT)
alltext = "\n".join(p.text for p in d2.paragraphs)
checks = ["基于毫米波雷达精准成像", "科学依据", "研究内容", "技术路线", "研究计划", "指导教师意见", "DREAM-PCD", "mmNorm", "RFconstruct", "参考文献"]
for c in checks:
    print(c, "OK" if c in alltext else "MISSING")
print("paragraphs:", len(d2.paragraphs))
print("tables:", len(d2.tables))
