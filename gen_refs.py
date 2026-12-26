# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/参考文献总结_毫米波雷达三维重构9篇.docx"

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
    return para(doc, text, size=12, bold=True, indent=False, before=8, after=3, font="黑体")

def set_cell(cell, text, size=10.5, bold=False, font="宋体", align=WD_ALIGN_PARAGRAPH.LEFT):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.line_spacing = 1.15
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
sec.top_margin = Cm(2.3); sec.bottom_margin = Cm(2.3)
sec.left_margin = Cm(2.6); sec.right_margin = Cm(2.4)

normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(12)
normal.element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "宋体")

para(doc, "毫米波雷达三维重构 9 篇参考文献", size=20, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, before=6, after=3, font="黑体")
para(doc, "—— 给毕设“看得懂”的导读版 ——", size=12, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=12)

h1(doc, "一、先看全局：9 篇论文拼成了你的毕设地图")
para(doc, "你的课题是“基于毫米波雷达精准成像的复杂场景三维重构技术开发”。把这 9 篇论文按“它们各自在解决哪一块问题”来分，正好可以归成 4 条主线，和任务书里的 6 项研究内容一一对应：")
para(doc, "主线 A｜信号处理成像：靠雷达波形、阵列和运动，把回波变成“像”。代表是 [8]（单雷达双侧近场成像）。它对应你的第 3 项“复杂场景成像算法”。")
para(doc, "主线 B｜点云增强与重建：雷达点云天生稀疏、有噪，需要“补密、去噪、补全”。代表是 [4]（DREAM-PCD）、[2]（RFconstruct）、[7]（稠密环境建图）、[9]（MLS 增强）。它对应你的第 2 项“采集与预处理”和第 4 项“三维重构”。")
para(doc, "主线 C｜非视距与遮挡：目标被挡住时，只能靠反射波重建。代表是 [3]（mmNorm）和 [6]（RM 核算子）。它对应你的第 3、4 项。")
para(doc, "主线 D｜人体与场景理解：把人、物、场景的运动和语义用起来。代表是 [1]（重心位移编码）和 [5]（时空 Transformer 人体姿态）。它对应你的第 4 项“语义理解”和第 6 项“应用场景”。")
para(doc, "一句话：这套文献给你的毕设提供了“成像—增强—重构—应用”的完整技术链条，你不需要从零发明，而是把这几块拼起来，做出一个面向复杂场景的可行方案。")

h1(doc, "二、逐篇精读（按“解决什么→怎么做→结论→跟你的关系”）")
papers = [
 ("[1] 张远 等（2026，清华大学学报） 基于重心位移编码的毫米波雷达场景重建方法",
  "用“人体重心的移动轨迹”来编码和重建毫米波雷达看到的场景。",
  "毫米波点云稀疏、噪声大，直接重建“人—物交互”场景很困难。",
  "把人在场景中移动时重心的相对位移轨迹提取出来，作为刻画人—物交互“宏观动态”的特征，再据此重建场景。",
  "说明“运动信息”本身可以当作很强的先验，弥补雷达分辨率不足。",
  "对应你第 4 项（场景语义理解/重构）与第 6 项（应用场景），“利用运动先验”是可以借鉴的思路。"),
 ("[2] Hussein 等（2025，arXiv:2504.12348，RFconstruct） 3D Object Reconstruction with mmWave Radars",
  "用两台正交安装的商用毫米波雷达＋深度学习，重建自动驾驶场景里车、自行车、行人的三维形状。",
  "雷达角分辨率低、有镜面反射、点云稀疏，单雷达看不全。",
  "①两台雷达分别拍正交平面并融合；②带里程计的时域融合，让点云更密；③定制编码器—解码器网络，不用目标包围盒先验，直接输出三维形状。",
  "重建形状与深度相机＋LiDAR 的真值接近，能重建车、自行车、行人。",
  "直接对应你第 2 项（多视角/多帧融合）和第 4 项（深度学习重构网络），“正交双雷达＋时域融合”可作采集系统设计参考。"),
 ("[3] Dodds 等（2025，MobiSys，mmNorm） Non-Line-of-Sight 3D Object Reconstruction via mmWave Surface Normal Estimation",
  "不靠“反投影”，而是先估计物体表面的“法线方向”，再把法线积分还原出三维表面。",
  "非视距（NLOS）场景下雷达看不到物体正面，传统后向投影效果差。",
  "从毫米波反射里直接估计表面法向场 → 反演结构等值面 → 用优化求解精确表面；用 TI IWR1443＋UR5e 机械臂做了 110 余次实验、60 余种物体。",
  "三维 F-score 达 96%，显著高于最优基线（78%）。",
  "对应你第 3 项（非视距成像）。“先估法向再重建”是你方案里很值得写的一个技术选项。"),
 ("[4] Geng 等（2024，IEEE TIP，DREAM-PCD） Deep Reconstruction and Enhancement of mmWave Radar Pointcloud",
  "把信号处理（非相干积累、合成孔径）和深度学习（多帧去噪）拼起来，实时重建稠密毫米波点云。",
  "毫米波点云三大病：镜面信息丢失、角分辨率低、干扰严重。",
  "三个模块：非相干积累（提密度）＋合成孔径积累（提角分辨率）＋“真实—去噪”多帧网络（去干扰）；并构建 RadarEyes 数据集（100 万＋帧，双正交雷达＋LiDAR＋相机）。",
  "重建质量、泛化能力与实时性均超过现有方法。",
  "是你“点云增强”部分最核心的参考，也是你选数据集和对比方法的来源。"),
 ("[5] 余亚男 等（2024，信号处理） 基于时空 Transformer 的毫米波雷达三维人体姿态重构",
  "用时空 Transformer 从毫米波雷达点云里重建三维人体姿态。",
  "人体姿态重建需要同时利用“帧内空间关系”和“帧间时间关系”，而雷达点云又稀疏。",
  "时空 Transformer 同时建模空间结构与时间演化。",
  "在该任务上验证了时空 Transformer 对雷达时序点云的有效性。",
  "若你的场景里有人（室内感知、智慧养老），这是“人体”这条线的参考；也说明 Transformer 适合处理雷达时序点云。"),
 ("[6] 陈锟 等（2026，雷达学报） 基于 RM 核算子学习驱动的非视距毫米波雷达三维成像方法",
  "用“RM 核算子＋深度学习（深度展开＋稀疏重构）”做非视距毫米波三维成像。",
  "NLOS 场景多径散射复杂，传统成像模型不准、稀疏重构难。",
  "把物理成像算子（RM 核）与学习结合，用深度展开网络求解稀疏重构问题。",
  "为 NLOS 三维成像提供了“模型驱动＋数据驱动”的融合范式。",
  "对应你第 3 项，与 [3] 是同一问题的两种思路（几何法 vs 模型/学习法），综述里可对比着写。"),
 ("[7] Sensors 2024（24(20):6569） Dense 3D Point Cloud Environmental Mapping Using Millimeter-Wave Radar",
  "针对 MIMO 毫米波雷达点云稀疏的问题，做稠密三维点云环境建图。",
  "MIMO 雷达环境建图时点云太稀，难以形成可用的三维地图。",
  "在点云生成/建图环节做稠密化处理，提升环境点云密度。",
  "能得到更稠密的三维环境点云。",
  "对应你第 2、5 项（采集/建图/系统集成），是“环境建图”这条线的参考。"),
 ("[8] Wang 等（2026，arXiv:2611.11296） Single-Radar Bilateral 3D Near-Field Imaging for Mobile Robots",
  "只用一台前向毫米波雷达，靠机器人运动，重建机器人路径“左右两侧”的三维结构。",
  "单台前向雷达视野窄、近场波前弯曲、遮挡导致只能看到一侧。",
  "近场球面波前建模＋双侧发射加权＋滑动孔径后向投影＋Top-K 功率融合＋高度分层提取与自适应修正。",
  "办公室/书房/走廊实测，横向—前向定位误差 4.65/5.63/5.98 cm，峰值背景比＞13 dB。",
  "对应你第 3 项（近场成像）与第 5 项（实测），“运动辅助＋近场建模”很贴合移动机器人场景。"),
 ("[9] Remote Sensing 2025（17(8):1465） Moving-Least-Squares-Enhanced 3D Object Detection for 4D Millimeter-Wave Radar",
  "用移动最小二乘（MLS）增强 4D 毫米波雷达点云，提升三维目标检测。",
  "4D 雷达（距离＋方位＋俯仰＋多普勒）点云仍有噪声和稀疏问题，影响检测。",
  "用 MLS 对点云做平滑/增强，再做三维检测。",
  "检测性能得到提升。",
  "对应你第 4 项（点云增强/重建）与第 6 项（应用），是“点云后处理”的轻量技巧，容易实现、可作 baseline。"),
]

for title, what, problem, how, result, rel in papers:
    h2(doc, title)
    para(doc, "它解决什么：" + what, indent=True)
    para(doc, "问题在哪：" + problem, indent=True)
    para(doc, "怎么做：" + how, indent=True)
    para(doc, "结论：" + result, indent=True)
    para(doc, "跟你的关系：" + rel, indent=True)

h1(doc, "三、一张表看懂 9 篇论文")
rows = [
 ("序号", "论文/方法", "核心问题", "方法关键词", "对你毕设的用处"),
 ("[1]", "张远 2026", "场景重建", "重心位移编码", "运动先验/场景理解"),
 ("[2]", "RFconstruct 2025", "稀疏点云重建", "双雷达+时域融合+编解码网络", "多视角融合+深度学习重构"),
 ("[3]", "mmNorm 2025", "非视距重建", "表面法向估计+等值面反演", "NLOS 成像方案"),
 ("[4]", "DREAM-PCD 2024", "点云稀疏/低分辨率/干扰", "非相干积累+合成孔径+多帧去噪", "点云增强核心参考"),
 ("[5]", "余亚男 2024", "人体姿态", "时空 Transformer", "人体/时序建模"),
 ("[6]", "陈锟 2026", "非视距成像", "RM 核+深度展开+稀疏重构", "模型驱动 NLOS 成像"),
 ("[7]", "Sensors 2024", "环境建图稀疏", "稠密点云建图", "环境建图"),
 ("[8]", "Wang 2026", "单雷达双侧近场", "近场建模+滑动孔径 BP", "近场成像+实测"),
 ("[9]", "MLS-4D 2025", "4D 点云检测", "移动最小二乘增强", "点云后处理 baseline"),
]
tb = doc.add_table(rows=len(rows), cols=5)
tb.alignment = WD_TABLE_ALIGNMENT.CENTER
borders(tb)
tw = [Cm(1.3), Cm(3.4), Cm(3.0), Cm(4.6), Cm(3.7)]
for r in tb.rows:
    for i, c in enumerate(r.cells):
        c.width = tw[i]
for ri, rowdata in enumerate(rows):
    for ci, val in enumerate(rowdata):
        set_cell(tb.cell(ri, ci), val, size=9, bold=(ri == 0), align=WD_ALIGN_PARAGRAPH.CENTER)

h1(doc, "四、关键术语小词典（听懂组会/答辩用）")
terms = [
 ("毫米波雷达", "波长 1～10 mm（频率 30～300 GHz）的雷达，能测距、测速、测角，对光照和雨雾不敏感。"),
 ("点云", "三维空间里的一堆点 (x, y, z)，用来表示物体表面或环境。"),
 ("角分辨率", "雷达能区分两个方向相近目标的最小角度差，越小越好。"),
 ("镜面反射", "光滑表面像镜子，把雷达波反射走，导致收不到回波、信息丢失。"),
 ("多径", "雷达波经墙壁、地面多次反射后才返回，会产生虚假目标。"),
 ("非视距（NLOS）", "目标不在雷达直视线内（被挡住），只能靠反射波间接“看到”。"),
 ("SAR（合成孔径雷达）", "依靠平台运动“合成”一个大孔径，从而提高分辨率。"),
 ("MIMO", "多天线收发，提高角度分辨能力。"),
 ("后向投影（BP）", "一种成像算法：把回波按几何关系“投回”空间对应位置。"),
 ("非相干积累", "把多帧/多点的能量叠加，让点云变密（不要求相位一致）。"),
 ("合成孔径积累", "利用运动合成孔径，提高角分辨率。"),
 ("深度展开", "把传统迭代算法的每一步“展开”成神经网络层，兼顾物理模型与学习能力。"),
 ("点云补全", "把残缺的点云补成完整形状。"),
 ("Chamfer 距离 / F-score", "衡量重建形状与真值形状相似程度的常用指标。"),
 ("4D 雷达", "能同时测距离、方位、俯仰、速度（多普勒）的毫米波雷达。"),
 ("RM（距离徙动）", "SAR/ISAR 成像中的概念，指目标回波在距离—方位平面上的弯曲轨迹。"),
]
for term, expl in terms:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.4
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.first_line_indent = Pt(24)
    r1 = p.add_run(term + "：")
    cn_font(r1, "黑体", 11, bold=True)
    r2 = p.add_run(expl)
    cn_font(r2, "宋体", 11)

h1(doc, "五、一句话记住你的毕设思路")
para(doc, "用毫米波雷达做到“看得清、看得全、看得懂”：先做精准成像（让点云更密更准），再做三维重构（把残缺的点云补成完整场景），最后放到自动驾驶、机器人导航、室内感知等场景里验证。这 9 篇论文分别覆盖了“信号处理成像、深度学习增强、非视距重建、人体/场景理解、点云后处理”几块拼图，你的工作就是把这些拼图按“复杂场景”这个约束重新组合，做出一个能跑通、能验证的方案。")

doc.save(OUT)
print("SAVED:", OUT)

d2 = Document(OUT)
alltext = "\n".join(p.text for p in d2.paragraphs)
for c in ["先看全局", "逐篇精读", "一张表看懂", "术语小词典", "一句话记住", "mmNorm", "DREAM-PCD"]:
    print(c, "OK" if c in alltext else "MISSING")
print("paragraphs:", len(d2.paragraphs))
print("tables:", len(d2.tables))
