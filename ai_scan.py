# -*- coding: utf-8 -*-
from docx import Document
import re
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)
paras = [x.text for x in d.paragraphs if x.text.strip()]
txt = "\n".join(paras)

print("===== AI 句式 =====")
for pat in ["不是","而是","一方面","另一方面","首先","其次","再次","最后","综上","综上所述","总之","总而言之","众所周知","值得注意的是","需要指出","值得一提的是","由此可见"]:
    n = txt.count(pat)
    if n: print(f"  {pat}: {n}")

print("===== 模板词 =====")
for pat in ["赋能","助力","深度融合","一体化","显著","重要","有力","抓手","聚焦","着力","底座","闭环","多维度","全方位","系统化","规范化","高质量","关键","核心","重要支撑","保驾护航"]:
    n = txt.count(pat)
    if n: print(f"  {pat}: {n}")

print("===== 机械连词 =====")
for pat in ["此外","同时","并且","而且","另外","与此同时","进而","从而"]:
    n = txt.count(pat)
    if n: print(f"  {pat}: {n}")

print("===== 机械排比/枚举 =====")
for pat in ["一是","二是","三是","四是","五是","六是","其一","其二","其三","其四","其五","其六"]:
    n = txt.count(pat)
    if n: print(f"  {pat}: {n}")

print("===== 破折号/冒号列表 =====")
print("  ——:", txt.count("——"))
print("  【】:", txt.count("【"))

# 段落开头重复检测
print("===== 段落开头词（前4字）频率 =====")
from collections import Counter
opens = Counter()
for p in paras:
    opens[p[:6]] += 1
for w, n in opens.most_common(12):
    if n >= 2:
        print(f"  [{w}] x{n}")
