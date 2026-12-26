# -*- coding: utf-8 -*-
import os
from docx import Document
from docx.oxml.ns import qn
from PIL import Image

path = "C:/Users/Administrator/Desktop/开题报告.docx"
print("exists:", os.path.exists(path))
d = Document(path)
print("paragraphs:", len(d.paragraphs), "inline_shapes:", len(d.inline_shapes), "tables:", len(d.tables))
print("=== 图题 ===")
for i, p in enumerate(d.paragraphs):
    t = p.text.strip()
    if t.startswith("图") and ("图 1" in t or "图 2" in t or "图 3" in t or "图 4" in t or "图 5" in t):
        print(i, "|", t)
print("=== 图片 ===")
import os
os.makedirs("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/imgs", exist_ok=True)
idx = 0
for rel in d.part.rels.values():
    if rel.reltype == "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image":
        part = rel.target_part
        blob = part.blob
        fn = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/imgs/rel_%d_%s" % (idx, part.partname.split("/")[-1])
        open(fn, "wb").write(blob)
        try:
            im = Image.open(fn)
            print("rel", idx, part.partname, len(blob), "B", im.size, im.mode)
        except Exception as e:
            print("rel", idx, part.partname, len(blob), "B (无法解析)", e)
        idx += 1
