# -*- coding: utf-8 -*-
import sys, docx
from docx.oxml.ns import qn

p = sys.argv[1]
d = docx.Document(p)
print("STYLES used:")
used = {}
for para in d.paragraphs:
    used[para.style.name] = used.get(para.style.name, 0) + 1
for k, v in used.items():
    print("  ", k, v)

for i, para in enumerate(d.paragraphs):
    al = para.paragraph_format.alignment
    print(f"--- P{i} style={para.style.name} align={al} runs={len(para.runs)}")
    for j, r in enumerate(para.runs):
        f = r.font
        print(f"    run{j}: name={f.name} size={f.size} bold={f.bold} color={f.color.rgb if f.color and f.color.type else None} text={r.text!r}")
    if para._p.xpath('.//w:drawing'):
        print("    [DRAWING]")
