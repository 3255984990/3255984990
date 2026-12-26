# -*- coding: utf-8 -*-
"""Build the molybdenum course paper: fill the provided cover, then append the body."""

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = r"C:\Users\Administrator\Desktop\课程论文封面.docx"
OUT = "2023307220813林志机器人工程.docx"

TITLE = "钼的农业功能与环境风险"
AUTHOR = "林志"
MAJOR = "机器人工程2302"
STUDENT_ID = "2023307220813"
COLLEGE = "工学院"
TERM = "2026—2027学年第一学期"

BODY_FONT = "宋体"
HEAD_FONT = "黑体"

ABSTRACT = (
    "钼在植物体内的含量通常不足百万分之一，却支撑着硝酸还原酶、黄嘌呤脱氢酶等几种关键酶的活性，"
    "固氮酶的活性中心同样离不开它。课程指定的四份材料分别从作物生产、新西兰草地、水体微生物"
    "和钼的工业应用切入这个元素。本文按植物、草地、水体、食物链的顺序梳理这些材料，并补充了"
    "有关的文献与标准。新西兰半个多世纪的试验表明，用土壤有效钼预测施钼效果并不可靠，植株钼含量"
    "配合氮含量才有判别力，而有效钼的常规提取值已经贴近方法检出限。水体部分讨论钼限制如何通过"
    "硝酸盐同化和固氮影响初级生产，以及硫化物条件下钼的失活。文章最后讨论钼过量的问题："
    "反刍动物的铜缺乏、人体参考剂量，以及我国农用地土壤和食品污染物标准均未纳入钼、"
    "高钼耕地实际上无标可依的现状。"
)

KEYWORDS = "钼；钼辅因子；硝酸还原酶；土壤有效钼；铜缺乏；风险评估"

SECTIONS = []


def H(text):
    SECTIONS.append(("h", text))


def P(text):
    SECTIONS.append(("p", text))


# ------------------------------------------------------------------ 正文内容
H("一、引言")
P("钼在地壳中的丰度大约 1.2 mg/kg，和钨接近，比铜低将近两个数量级。它很少独立成矿，多数时候以辉钼矿"
  "的形式伴生在斑岩铜矿里，钼的产量在很大程度上是铜矿开采的副产品。20 世纪 30 年代，人们在固氮菌和"
  "高等植物上先后确认了钼的必需性；此后它一直处在微量元素的边缘位置，需要量小，缺乏症状又不够典型，"
  "得到的注意远不如铁和锌。")
P("课程指定阅读的四份材料，切入点差别很大。Kaiser 等人的综述讨论钼在作物生产中的角色"
  "（Kaiser et al., 2005），Morton 回顾了新西兰草地半个多世纪的钼研究（Morton, 2023），Glass 等人"
  "关注水体微生物的氮同化是否受钼限制（Glass et al., 2012），国际钼协会的报告则从材料应用和可持续"
  "发展的角度谈这个元素（IMOA, 2015）。四份材料放在一起，同一个元素在不同尺度上的问题形态完全不同。"
  "叶片里的问题是一个辅因子能否顺利组装；牧场上要回答的是每公顷几十克肥料该不该施；湖水里的麻烦"
  "来自硫化物的化学行为；到了矿区周边的耕地，问题变成一季小麦能不能收、能不能吃。")
P("这篇报告沿着“含量少、容易缺、可能限制、可能过量”这条线把材料串起来。写作时我尽量区分两件事："
  "文献报告了什么结果，以及这些结果能支持多强的判断。")

H("二、钼与植物的氮代谢")
P("钼在植物体内并不直接传递电子。它需要与一种含蝶呤的配体结合，形成钼辅因子（molybdenum cofactor，"
  "Moco），再插入酶蛋白，酶才有活性（Mendel & Kruse, 2012）。植物中依赖钼的酶数量不多，比较明确的"
  "有硝酸还原酶、黄嘌呤脱氢酶、亚硫酸盐氧化酶和醛氧化酶。")
P("其中最重要的是硝酸还原酶。它把硝酸根还原为亚硝酸根，这一步既是硝态氮同化的起点，也是限速步骤。"
  "缺钼时酶活下降，硝酸盐在组织里累积，氨基酸和蛋白质的合成随之受阻，植株矮小、叶色发黄。Kaiser 等"
  "（2005）提醒，这种黄化在田间很容易与缺氮混淆：两者叶片表现接近，只是缺钼植株的硝酸盐含量偏高，"
  "缺氮植株偏低。")
P("另一个含钼的活性中心在固氮酶里。铁钼辅因子（FeMo-co）是氮气还原的场所，根瘤菌、自生固氮菌和固氮"
  "蓝藻都依赖它。豆科作物对钼敏感，原因就在这里。缺钼时根瘤数量减少，固氮酶活下降，植株拿不到足够的"
  "氮，产量和蛋白质含量都受影响。苜蓿、三叶草、大豆、花生都属于这一类。种子携带的钼对幼苗早期的"
  "氮同化也有影响，这一点在豆科种子上研究得比较多。")
P("钼在土壤中的行为与其他微量元素相反。它主要以钼酸根（MoO₄²⁻）的阴离子形态存在，容易被铁铝氧化物"
  "和黏土矿物吸附；pH 越低，吸附越强，植物能吸收的部分越少。施石灰提高 pH，反而让钼变得更有效。"
  "铁、锰、锌、铜都是酸性条件下更活，钼是少数例外。这一条对理解新西兰的经验很关键。硫的供应也会"
  "影响钼的吸收，硫过量可能加重缺钼，相关讨论在 Kaiser 等人的综述里可以找到。")
P("需求量小带来了一个实际困难：诊断。作物地上部的钼含量通常在 0.1~1 mg/kg 之间，缺钼的临界值一般"
  "认为在 0.1~0.2 mg/kg。正常与缺乏之间的差别可能只有零点几毫克每千克，而采样时附着在叶片上的土壤"
  "灰尘、消解过程中的损失或污染，误差很容易达到同一量级。Kaiser 等（2005）的结论是，多数农业区的"
  "缺钼并不普遍，真正需要留意的是酸性砂质土、降雨量大且淋溶强烈的地区，以及豆科和十字花科作物。")

H("三、新西兰草地上的五十年")
P("新西兰的草地以白三叶和多年生黑麦草混播为主，家畜的蛋白质供应和草地的氮素输入都依靠三叶草的共生"
  "固氮。20 世纪 50 年代，研究人员确认钼对豆科和牧草生长是必需的；此后到 80 年代，围绕施钼的试验"
  "做了大量工作（Morton, 2023）。")
P("当地的土壤条件让缺钼变得常见。火山灰土、Pallic 土和 Brown 土质地黏重，铁铝氧化物含量高，pH 多在"
  " 5~6 之间，钼酸根被牢牢吸附；同时降雨量大，淋溶强。土壤全钼未必低，植物能拿到的部分却常常不够。")
P("解决办法很便宜：每公顷几十克钼酸钠，四五年施一次，随过磷酸钙一起撒下去。用量小到几乎可以忽略成本，"
  "效果却很明显，三叶草恢复长势，固氮量上升，载畜量跟着提高。这笔账算下来，施钼是新西兰草地管理里"
  "回报最高的措施之一。")
P("真正的麻烦在判断上。Morton 的综述给出的结论相当明确：用土壤有效钼预测牧草对施钼的反应，效果很差；"
  "三叶草的钼含量更有用，当它低于 0.1 mg/kg、同时三叶草氮含量低于 4.5% 时，施钼才有比较确定的增产。"
  "研究者还常用一种朴素的办法：在地上划出小条带，按每公顷 200 g 的量施钼，过几周看条带内外的三叶草"
  "长势有没有差别。")
P("读到这一段，我有些意外。一个需要“每公顷几十克”的元素，诊断却要求精确到 0.1 mg/kg，这两件事本身"
  "就互相为难。有效钼的常规提取值大多落在 0.05~0.2 mg/kg，已经贴着方法检出限；不同提取剂"
  "（草酸-草酸铵、EDTA、热水）给出的数值之间也不能直接比较。Morton 推荐植株诊断和条带试验，"
  "很大程度上是被这个阈值逼出来的。")
P("草地上还有另一半故事，关于动物。钼在瘤胃里会与硫结合成硫代钼酸盐，再与铜形成难溶的复合物，"
  "铜的吸收和利用因此受阻。牛和羊对这套反应特别敏感，缺铜的表现包括持续腹泻、被毛褪色、贫血、"
  "生长缓慢和繁殖障碍（Barceloux, 1999）。新西兰的经验是施钼的同时要看牧场的铜状况，必要时给家畜"
  "补铜。钼在这里的身份有些微妙：对三叶草是营养，对吃草的动物却可能是毒物。")

H("四、水体中的钼限制")
P("Glass 等人（2012）处理的是一群看不见的对象——淡水与海洋中的细菌、蓝藻和藻类。这些微生物同样需要"
  "钼：硝酸还原酶要 Moco，固氮酶要 FeMo-co。环境中的钼不够，硝酸盐的同化会卡住，固氮也会减弱。")
P("文章综合了纯培养和自然群落的证据，还报告了一组现场实验。在 Castle Lake 的分层期，底层水的铵盐"
  "浓度很低，研究人员同时加入钼和硝酸盐，参与氮同化的蛋白活性上升；只加硝酸盐时没有这样的效果。"
  "这个设计把“钼是否限制”换成了“加了钼之后限制是否解除”，比单纯测定浓度更有说服力。")
P("钼在水体中的可用性还受氧化还原条件控制。在缺氧或含硫化氢的水层，钼酸根会转变成硫代钼酸盐"
  "（MoS₄²⁻），被铁硫矿物捕获，生物再也拿不到。海水中的钼浓度约 105 nmol/L，化学行为保守，通常"
  "不构成限制；淡水的情况复杂得多，浓度低、变幅大，受流域地质、pH 和有机质的影响，出现钼限制的"
  "可能性更高。")
P("这条线索和农业是连着的。矿山酸性排水、冶炼废水、燃煤电厂的脱硫废水都会把钼带进水体，磷肥和"
  "含钼肥料也是来源。在已经富营养化的湖库里，额外的钼可能改变藻类的群落组成，蓝藻和硅藻对钼的"
  "需求并不相同。倒过来说，如果某个水体本身缺钼，即使氮磷充足，初级生产也可能被压住。")
P("不过，Glass 等人的结论有边界。Castle Lake 的加富实验是短期的，能说明限制存在，说明不了长期尺度"
  "上的生态后果。固氮微生物还有替代方案：一部分种类可以改用含钒或只含铁的固氮酶，效率低一些，"
  "但不至于完全停止固氮。把淡水的结果外推到贫营养海洋，需要格外小心。")

H("五、过量的钼")
P("钼是必需元素，这一点容易被记住，过量的问题反而少有人提。")
P("人体对钼的耐受量不算低。美国环保署给出的口服参考剂量是 5 μg/(kg·d)，推导时用的最低观察到有害"
  "作用的剂量为 0.14 mg/(kg·d)，不确定系数取 30；关键效应是痛风样症状，血尿酸升高、关节疼痛"
  "（US EPA IRIS）。三氧化钼在吸入途径上被国际癌症研究机构列为 2B 类，可能对人类致癌（IARC, 2018）。"
  "这些数字说明钼的毒性阈值在微量元素里偏高，急性中毒罕见。")
P("反刍动物是另一回事。前面提到的铜钼拮抗在牧场上几乎是一种被设计出来的风险：为了让三叶草长好而"
  "施下去的钼，最后可能让牛羊缺铜。钼矿区与工业暴露的病例在 Barceloux（1999）的综述里有记录，"
  "高钼饲料对反刍动物的影响也在其中。")
P("我国的标准体系在钼这一项上是缺位的。《土壤环境质量 农用地土壤污染风险管控标准》"
  "（GB 15618—2018）列出了镉、汞、砷、铅、铬、铜、镍、锌等项目，没有钼；《食品中污染物限量》"
  "（GB 2762—2022）的项目清单里同样找不到钼；《饲料卫生标准》（GB 13078—2017）也没有设钼的限量。"
  "唯一带钼限值的是《生活饮用水卫生标准》（GB 5749—2022），0.07 mg/L，放在扩展指标里。")
P("这意味着什么。假设某矿区周边的耕地全钼达到 1200 mg/kg、小麦籽粒钼达到 200 mg/kg（这是课程作业"
  "给出的情景），按 60 kg 成人每天吃 300 g 面粉估算，钼的摄入量约为 1 mg/(kg·d)，是参考剂量的 200 倍。"
  "即使把加工损失和生物可及性打个对折，仍然远远超出。但在现行标准下，这样的小麦检不出“超标”，"
  "因为没有限值可依。监管部门能做的，大概只有依据饮用水标准去查水源，或者借其他元素的超标间接推断。")
P("钼没有进入这些标准，有它的历史原因。钼的污染事件少，毒性相对温和，它又是必需元素，设限值时要"
  "同时考虑缺乏与过量，技术难度不小。这些理由都成立，解释的却是“为什么过去没有”，回答不了“现在"
  "要不要有”。矿区周边的高钼耕地是一个现实存在的暴露场景，缺的是一把尺子。")
P("还有一个思路上的问题。现行体系主要针对镉、铅、汞这类阳离子重金属，它们在土壤中容易被吸附，"
  "酸性条件下活性升高，治理思路是降活性、控迁移。钼是阴离子，行为几乎相反：酸性条件下被固定，"
  "碱性条件下活化，改良措施的方向也要跟着反过来。把这套逻辑直接套到钼上，容易得出错误的结论。")

H("六、讨论")
P("四份材料的证据类型不一样。Kaiser 等人的综述覆盖面广，具体到某个结论时依赖二手数据；Morton 的"
  "回顾建立在几十年的田间试验上，结论扎实，研究对象却局限在新西兰的土壤和草种；Glass 等人的工作"
  "包括培养实验和一次湖泊加富实验，机制清楚，外推的空间有限；国际钼协会的报告是行业出版物"
  "（IMOA, 2015），数据未必有问题，议题的选择却明显偏向应用端，谈钼在节能减排和材料性能上的贡献多，"
  "谈开采和冶炼的环境代价少。读的时候需要把这几类证据分开对待。")
P("有三个问题我觉得还没有答案。")
P("一是钼的形态与生物有效性怎么测。Wichard 等人（2009）发现，钼与天然有机质络合后，土壤对钼的储存"
  "能力提高，这部分钼对生物依然是可利用的；在深层土壤中，钼同时与铁氧化物和有机质结合。这说明"
  "“全钼”和“有效钼”都不足以描述真实的供应状况，目前还缺少能在原位区分几种形态的方法。")
P("二是钼与铜的联合风险。对人来说，铜钼拮抗的证据主要来自动物实验和职业暴露；对牲畜来说，这是"
  "每天都在发生的生产问题。把两者的剂量—反应关系放在一起评估，比单独看钼更接近实际。")
P("三是富钼农产品的安全窗口。国内已有地方标准对富钼稻谷的钼含量作出规定（0.4~0.9 mg/kg），国家层面"
  "没有统一要求，功能农产品的开发却已经在推进。含量做到多少既能有“富”的意义，又不至于让消费者"
  "接近参考剂量，这个问题需要农学、营养学和标准制定者一起回答。")
P("方法上，钼的研究反复遇到同一个困境：阈值低、误差大。新西兰最后把重心放在植株诊断、条带试验和"
  "动物监测的组合上，是对这个困境的务实回应。水体研究则卡在形态分析这一步，实验室里的加富实验做得"
  "再漂亮，到了野外仍然要先回答“这部分钼能不能被用”。")
P("最后说一点题外话。我是机器人工程专业的学生，读到“划一条带、看三叶草长势”这种判断方式时，第一"
  "反应是它太原始。转念再想，在浓度差异只有零点几毫克每千克的情况下，植物的生长响应可能确实比仪器"
  "读数更稳。这个想法不一定对，先记在这里。")

H("七、结语")
P("钼在农业系统中的位置有些特殊。需要量极低，缺乏的后果却不小；补施很便宜，判断却很贵。在缺钼的"
  "地方它是肥料，到了过量的地方，它又成了污染物。四份材料各自照亮了其中一段，拼起来仍有缝隙。"
  "就我国的情况而言，最紧的一环大概在标准：矿区周边的耕地和农产品需要一个可执行的限值，否则风险"
  "评估做得再细，也落不到管理上。")

# ------------------------------------------------------------------ 参考文献
REFS = [
    "Barceloux D G. Molybdenum[J]. Journal of Toxicology: Clinical Toxicology, 1999, 37(2): 231-237.",
    "Glass J B, Axler R P, Chandra S, Goldman C R. Molybdenum limitation of microbial nitrogen "
    "assimilation in aquatic ecosystems and pure cultures[J]. Frontiers in Microbiology, 2012, 3: 331.",
    "IARC Working Group. Welding, Indium Tin Oxide, and Molybdenum Trioxide[R]. IARC Monographs on the "
    "Evaluation of Carcinogenic Risks to Humans, Volume 118. Lyon: IARC, 2018.",
    "International Molybdenum Association. A Sustainable World with Molybdenum[R]. London: IMOA, 2015.",
    "Kaiser B N, Gridley K L, Ngaire Brady J, Phillips T, Tyerman S D. The role of molybdenum in "
    "agricultural plant production[J]. Annals of Botany, 2005, 96(5): 745-754.",
    "Mendel R R, Kruse T. Cell biology of molybdenum in plants and humans[J]. Biochimica et Biophysica "
    "Acta - Molecular Cell Research, 2012, 1823(9): 1568-1579.",
    "Morton J D. A review of research on the molybdenum requirements of New Zealand pastures[J]. "
    "New Zealand Journal of Agricultural Research, 2023, 66(6): 620-633.",
    "U.S. Environmental Protection Agency. IRIS Chemical Assessment Summary: Molybdenum[R]. "
    "Washington, DC: US EPA.",
    "Wichard T, Mishra B, Myneni S C B, Bellenger J P, Kraepiel A M L. Storage and bioavailability of "
    "molybdenum in soils increased by organic matter complexation[J]. Nature Geoscience, 2009, 2(9): 625-629.",
    "国家市场监督管理总局, 国家标准化管理委员会. GB 13078—2017 饲料卫生标准[S]. 北京: 中国标准出版社, 2017.",
    "国家卫生健康委员会, 国家市场监督管理总局. GB 2762—2022 食品安全国家标准 食品中污染物限量[S]. "
    "北京: 中国标准出版社, 2022.",
    "国家卫生健康委员会, 国家市场监督管理总局. GB 5749—2022 生活饮用水卫生标准[S]. "
    "北京: 中国标准出版社, 2022.",
    "生态环境部, 国家市场监督管理总局. GB 15618—2018 土壤环境质量 农用地土壤污染风险管控标准（试行）[S]. "
    "北京: 中国环境出版集团, 2018.",
]


# ------------------------------------------------------------------ 排版工具
def set_font(run, ascii_name, ea_name, size, bold=False, color=None, underline=False):
    run.font.name = ascii_name
    run.font.size = Pt(size)
    run.bold = bold
    run.underline = underline
    if color is not None:
        run.font.color.rgb = color
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), ascii_name)
    rFonts.set(qn("w:hAnsi"), ascii_name)
    rFonts.set(qn("w:eastAsia"), ea_name)
    rFonts.set(qn("w:cs"), ascii_name)


def rewrite_line(paragraph, segments):
    for r in list(paragraph.runs):
        r._element.getparent().remove(r._element)
    for text, underlined in segments:
        run = paragraph.add_run(text)
        set_font(run, "Times New Roman", HEAD_FONT, 16, underline=underlined)


def fill_cover(doc):
    ps = doc.paragraphs
    ps[3].runs[0].text = "工"
    rewrite_line(ps[6], [("题    目：", False), (TITLE, True), ("　　", True)])
    rewrite_line(ps[7], [("姓    名：", False), (AUTHOR, True), ("　　", True),
                         ("  ", False), ("学    号：", False), (STUDENT_ID, True), ("　", True)])
    rewrite_line(ps[8], [("专业班级：", False), (MAJOR, True), ("  ", False),
                         ("任课教师：", False), ("孙学成", True), ("　", True)])
    rewrite_line(ps[9], [("学年学期：", False), (TERM, True), ("　", True)])


def add_page_field(paragraph, size=9):
    run = paragraph.add_run()
    set_font(run, "Times New Roman", BODY_FONT, size)
    begin = OxmlElement("w:fldChar"); begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = " PAGE "
    sep = OxmlElement("w:fldChar"); sep.set(qn("w:fldCharType"), "separate")
    txt = OxmlElement("w:t"); txt.text = "1"
    end = OxmlElement("w:fldChar"); end.set(qn("w:fldCharType"), "end")
    for el in (begin, instr, sep, txt, end):
        run._r.append(el)


def build_body(doc):
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    sec.left_margin = Cm(3.17)
    sec.right_margin = Cm(3.17)
    sec.top_margin = Cm(2.54)
    sec.bottom_margin = Cm(2.54)

    sectPr = sec._sectPr
    pg = OxmlElement("w:pgNumType")
    pg.set(qn("w:start"), "1")
    grid = sectPr.find(qn("w:docGrid"))
    if grid is not None:
        grid.set(qn("w:type"), "none")
    cols = sectPr.find(qn("w:cols"))
    if cols is not None:
        cols.addprevious(pg)
    else:
        sectPr.append(pg)

    sec.footer.is_linked_to_previous = False
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_page_field(fp)

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.4
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(TITLE)
    set_font(r, HEAD_FONT, HEAD_FONT, 16, bold=True)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("%s（%s　%s）　学号：%s" % (AUTHOR, COLLEGE, MAJOR, STUDENT_ID))
    set_font(r, BODY_FONT, BODY_FONT, 10.5)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(10)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("华中农业大学　《钼——微量元素中闪耀的明星》课程论文")
    set_font(r, BODY_FONT, BODY_FONT, 9, color=RGBColor(0x66, 0x66, 0x66))

    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(21)
    pf.line_spacing = 1.5
    pf.space_after = Pt(4)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run("摘　要：")
    set_font(r, HEAD_FONT, HEAD_FONT, 10.5, bold=True)
    r = p.add_run(ABSTRACT)
    set_font(r, BODY_FONT, BODY_FONT, 10.5)

    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Pt(21)
    pf.line_spacing = 1.5
    pf.space_after = Pt(14)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run("关键词：")
    set_font(r, HEAD_FONT, HEAD_FONT, 10.5, bold=True)
    r = p.add_run(KEYWORDS)
    set_font(r, BODY_FONT, BODY_FONT, 10.5)

    for kind, text in SECTIONS:
        p = doc.add_paragraph()
        pf = p.paragraph_format
        if kind == "h":
            pf.space_before = Pt(12)
            pf.space_after = Pt(4)
            pf.line_spacing = 1.4
            pf.keep_with_next = True
            r = p.add_run(text)
            set_font(r, HEAD_FONT, HEAD_FONT, 14, bold=True)
        else:
            pf.first_line_indent = Pt(24)
            pf.line_spacing = 1.5
            pf.space_after = Pt(2)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            r = p.add_run(text)
            set_font(r, BODY_FONT, BODY_FONT, 12)

    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(14)
    pf.space_after = Pt(6)
    pf.keep_with_next = True
    r = p.add_run("参考文献")
    set_font(r, HEAD_FONT, HEAD_FONT, 14, bold=True)

    for ref in REFS:
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent = Pt(24)
        pf.first_line_indent = Pt(-24)
        pf.line_spacing = 1.25
        pf.space_after = Pt(2)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r = p.add_run(ref)
        set_font(r, BODY_FONT, BODY_FONT, 10.5)


def main():
    doc = Document(SRC)
    fill_cover(doc)
    build_body(doc)
    doc.save(OUT)
    print("saved:", OUT)


if __name__ == "__main__":
    main()
