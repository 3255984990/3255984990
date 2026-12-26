# -*- coding: utf-8 -*-
import re
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn

src = "C:/Users/Administrator/Desktop/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
dst = "C:/Users/Administrator/Desktop/开题报告_顺序编码版.docx"
d = Document(src)

def cn_font(run, name_cn="宋体", size=12, bold=False):
    run.font.name = "Times New Roman"
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn("w:eastAsia"), name_cn)
    run.font.size = Pt(size)
    run.font.bold = bold

# 旧上标编号 -> 新上标编号（按正文首次出现顺序）
sup_map = {
    "[9]": "[1]",      # Texas Instruments（350 m，首现）
    "[7,12]": "[2,3]", # Peng, Zhang K（约2°，次现）
    "[10]": "[4]",     # Wang
    "[5]": "[5]",      # Geng（不变）
    "[6]": "[6]",      # Hussein（不变）
    "[4]": "[7]",      # Dodds
    "[1]": "[8]",      # 陈锟
    "[2]": "[9]",      # 余亚男
    "[3]": "[10]",     # 张远
    "[11]": "[11]",    # Zeng（不变）
    "[8]": "[12]",     # Shi
}
n_sup = 0
for para in d.paragraphs:
    for r in para.runs:
        if r.font.superscript and r.text in sup_map:
            r.text = sup_map[r.text]
            n_sup += 1

# 参考文献按新顺序重排
new_refs = [
    "Texas Instruments. TIDEP-01012: Imaging Radar Using Cascaded mmWave Sensor Reference Design (Rev. A). 2019.",
    "PENG X, TANG M, SUN H, et al. 4D mmWave Radar for Sensing Enhancement in Adverse Environments: Advances and Challenges. In: 2025 IEEE 28th International Conference on Intelligent Transportation Systems (ITSC), 2025.",
    "ZHANG K, MENG X, WANG Q. A review of recent advancements and applications of 4D millimeter-wave radar in smart highways. Urban Lifeline, 2025, 3.",
    "WANG Y, CHEN T, WANG Z, et al. Single-Radar Bilateral 3D Near-Field Imaging for Mobile Robots. arXiv:2611.11296, 2026.",
    "GENG R, et al. DREAM-PCD: Deep Reconstruction and Enhancement of mmWave Radar Pointcloud. IEEE Transactions on Image Processing, 2024.",
    "HUSSEIN S, GUAN J, NARASHIMAN S, et al. 3D Object Reconstruction with mmWave Radars. arXiv:2504.12348, 2025.",
    "DODDS L, BOROUSHAKI T, ZHOU K, et al. Non-Line-of-Sight 3D Object Reconstruction via mmWave Surface Normal Estimation. In: Proceedings of the 23rd Annual International Conference on Mobile Systems, Applications and Services (MobiSys 2025), 2025.",
    "陈锟，韦顺军，蔡响，等．基于 RM 核算子学习驱动的非视距毫米波雷达三维成像方法．雷达学报（中英文），2026，15（1）：42-63．",
    "余亚男，贾勇，杜玲丽，等．基于时空 Transformer 的毫米波雷达三维人体姿态重构．信号处理，2024，40（10）：1910-1920．",
    "张远，何子恒，吴治．基于重心位移编码的毫米波雷达场景重建方法．清华大学学报（自然科学版），2026，66（9）：1844-1853．",
    "ZENG Z, WEN J, LUO J, et al. Dense 3D Point Cloud Environmental Mapping Using Millimeter-Wave Radar. Sensors, 2024, 24(20): 6569.",
    "SHI W, TONG P, BI X. Moving-Least-Squares-Enhanced 3D Object Detection for 4D Millimeter-Wave Radar. Remote Sensing, 2025, 17(8): 1465.",
]

old_refs = [para for para in d.paragraphs if re.match(r"^\[\d+\]", para.text.strip())]
for para in old_refs:
    para._element.getparent().remove(para._element)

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

d.save(dst)
print("saved:", dst)
print("上标更新:", n_sup)
