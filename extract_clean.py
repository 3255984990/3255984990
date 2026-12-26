# -*- coding: utf-8 -*-
from docx import Document
d = Document("C:/Users/Administrator/Desktop/开题报告.docx")
paras = [p.text for p in d.paragraphs]
start = end = None
for i,t in enumerate(paras):
    if t.strip().startswith("二、立项依据"): start = i
    if start is not None and t.strip().startswith("三、研究内容"): end = i; break

kept = []
for i in range(start+1, end):
    t = paras[i].strip()
    if not t: continue
    if t.startswith("图") and ("图 1" in t or "图 2" in t or "图 3" in t or "图 4" in t): continue
    if t.startswith("表 1"): continue
    kept.append(t)

out = "\n\n".join(kept)
open("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/kexueyiju.txt","w",encoding="utf-8").write(out)
print("paragraphs:", len(kept), "chars:", len(out))
# 列出包含"图"或"表"的正文句，便于判断
print("=== 含 图/表 的正文 ===")
for t in kept:
    if ("图 1" in t) or ("图 2" in t) or ("表 1" in t):
        print("-", t[:80])
