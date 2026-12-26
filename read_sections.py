# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Desktop/开题报告.docx")
paras = [p.text for p in d.paragraphs]
idx = {}
for i,t in enumerate(paras):
    s = t.strip()
    for key in ["四、拟采取","五、试验方案","六、研究计划","七、主要参考文献"]:
        if s.startswith(key) and key not in idx:
            idx[key] = i
print("idx:", idx)
def dump(a,b,label):
    print("===== " + label + " =====")
    for i in range(idx[a], idx[b]):
        t = paras[i].strip()
        if t:
            print(i, "|", t)
dump("四、拟采取","五、试验方案","四 研究方法+技术路线")
print()
dump("五、试验方案","六、研究计划","五 试验方案+可行性")
print()
dump("六、研究计划","七、主要参考文献","六 研究计划+预期成果")
