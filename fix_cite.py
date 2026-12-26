# -*- coding: utf-8 -*-
import re
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn

p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)

def cn_font(run, name_cn="宋体", size=12, bold=False):
    run.font.name = "Times New Roman"
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn("w:eastAsia"), name_cn)
    run.font.size = Pt(size)
    run.font.bold = bold

# ---- 1) 正文引用：编号 -> 著者-出版年 ----
reps = [
    ("（文献 11、12）", "(Zhang et al 2025, Peng et al 2025)"),
    ("（文献 10）", "(Texas Instruments 2019)"),
    ("这也是文献 8 把近场建模作为重点的原因", "这也是 Wang 等（2026）将近场建模作为研究重点的原因"),
    ("（文献 8）", "(Wang et al 2026)"),
    ("（文献 4）", "(Geng et al 2024)"),
    ("（文献 2）", "(Hussein et al 2025)"),
    ("（文献 3）", "(Dodds et al 2025)"),
    ("（文献 6）", "（陈锟等 2026）"),
    ("（文献 5）", "（余亚男等 2024）"),
    ("（文献 1）", "（张远等 2026）"),
    ("（文献 7）", "(Zeng et al 2024)"),
    ("（文献 9）", "(Shi et al 2025)"),
]
n_rep = 0
for old, new in reps:
    for para in d.paragraphs:
        for r in para.runs:
            if old in r.text:
                r.text = r.text.replace(old, new)
                n_rep += 1

# ---- 2) 重建参考文献（中文在前按拼音，外文在后按字母）----
new_refs = [
    "陈锟，韦顺军，蔡响，等．基于 RM 核算子学习驱动的非视距毫米波雷达三维成像方法．雷达学报（中英文），2026，15（1）：42-63．",
    "余亚男，贾勇，杜玲丽，等．基于时空 Transformer 的毫米波雷达三维人体姿态重构．信号处理，2024，40（10）：1910-1920．",
    "张远，何子恒，吴治．基于重心位移编码的毫米波雷达场景重建方法．清华大学学报（自然科学版），2026，66（9）：1844-1853．",
    "DODDS L, BOROUSHAKI T, ZHOU K, et al. Non-Line-of-Sight 3D Object Reconstruction via mmWave Surface Normal Estimation. In: Proceedings of the 23rd Annual International Conference on Mobile Systems, Applications and Services (MobiSys 2025), 2025.",
    "GENG R, et al. DREAM-PCD: Deep Reconstruction and Enhancement of mmWave Radar Pointcloud. IEEE Transactions on Image Processing, 2024.",
    "HUSSEIN S, GUAN J, NARASHIMAN S, et al. 3D Object Reconstruction with mmWave Radars. arXiv:2504.12348, 2025.",
    "PENG X, TANG M, SUN H, et al. 4D mmWave Radar for Sensing Enhancement in Adverse Environments: Advances and Challenges. In: 2025 IEEE 28th International Conference on Intelligent Transportation Systems (ITSC), 2025.",
    "SHI W, TONG P, BI X. Moving-Least-Squares-Enhanced 3D Object Detection for 4D Millimeter-Wave Radar. Remote Sensing, 2025, 17(8): 1465.",
    "Texas Instruments. TIDEP-01012: Imaging Radar Using Cascaded mmWave Sensor Reference Design (Rev. A). 2019.",
    "WANG Y, CHEN T, WANG Z, et al. Single-Radar Bilateral 3D Near-Field Imaging for Mobile Robots. arXiv:2611.11296, 2026.",
    "ZENG Z, WEN J, LUO J, et al. Dense 3D Point Cloud Environmental Mapping Using Millimeter-Wave Radar. Sensors, 2024, 24(20): 6569.",
    "ZHANG K, MENG X, WANG Q. A review of recent advancements and applications of 4D millimeter-wave radar in smart highways. Urban Lifeline, 2025, 3.",
]

# 删除旧的 [N] 条目
old_ref_paras = [para for para in d.paragraphs if re.match(r"^\[\d+\]", para.text.strip())]
for para in old_ref_paras:
    para._element.getparent().remove(para._element)

# 找到"附录：缩略语表"标题，在其前插入新条目（倒序插入保持正序）
appendix = None
for para in d.paragraphs:
    if para.text.strip() == "附录：缩略语表":
        appendix = para
        break

for i, reftext in enumerate(new_refs):
    if appendix is not None:
        np = appendix.insert_paragraph_before()
        np.paragraph_format.line_spacing = 1.25
        np.paragraph_format.space_after = Pt(3)
        r = np.add_run("[" + str(i+1) + "] " + reftext)
        cn_font(r, "宋体", 10.5)

d.save(p)
print("引用替换:", n_rep, "| 参考文献重排:", len(new_refs))
