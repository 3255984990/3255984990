# -*- coding: utf-8 -*-
from docx import Document
p = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/开题报告_基于毫米波雷达精准成像的复杂场景三维重构技术开发.docx"
d = Document(p)

paras = d.paragraphs

def replace_in_para(para, old, new):
    for r in para.runs:
        if old in r.text:
            r.text = r.text.replace(old, new)
            return True
    return False

def delete_para(para):
    el = para._element
    el.getparent().remove(el)

# 1) 删除图4（点云增强示意）：图片段落 + 图题段落
removed_fig = False
for i in range(len(paras)-1, -1, -1):
    if "点云增强效果示意" in paras[i].text:
        # 删除图题段落 i，以及它前面的图片段落 i-1
        delete_para(paras[i])
        if i-1 >= 0:
            delete_para(paras[i-1])
        removed_fig = True
        break

# 2) 删除“说明：……占位”整段
removed_note = False
for para in list(d.paragraphs):
    if para.text.startswith("说明：第（三）、（四）部分"):
        delete_para(para)
        removed_note = True
        break

# 3) 研究内容（三）里删除对图4的引用句
removed_ref = False
for para in d.paragraphs:
    if "图 4 给出了从原始稀疏点云到增强点云的预期效果示意" in para.text:
        replaced = replace_in_para(para, "图 4 给出了从原始稀疏点云到增强点云的预期效果示意。", "")
        removed_ref = replaced
        break

# 4) 图5 -> 图4 重新编号
renum_cap = False
for para in d.paragraphs:
    if para.text.strip().startswith("图 5  总体技术路线"):
        renum_cap = replace_in_para(para, "图 5  总体技术路线", "图 4  总体技术路线")
renum_ref = False
for para in d.paragraphs:
    if "见图 5" in para.text:
        renum_ref = replace_in_para(para, "见图 5", "见图 4")

d.save(p)
print("removed_fig:", removed_fig)
print("removed_note:", removed_note)
print("removed_ref:", removed_ref)
print("renum_cap:", renum_cap, "renum_ref:", renum_ref)

# 验证
d2 = Document(p)
txt = "\n".join(x.text for x in d2.paragraphs)
for w in ["合成", "示意", "占位", "预期效果", "图 5", "点云增强效果"]:
    print("残留 '" + w + "':", txt.count(w))
print("images:", len(d2.inline_shapes), "tables:", len(d2.tables), "paragraphs:", len(d2.paragraphs))
