
from docx import Document
p = r"C:\Users\Administrator\Documents\WeChat Files\wxid_9r17odtxh67m22\FileStorage\File\2025-09\极片尺寸测量辅助工装技术方案 - 副本.docx"
doc = Document(p)
for para in doc.paragraphs:
    t = para.text.strip()
    if t:
        print(t)
for tbl in doc.tables:
    print("--- TABLE ---")
    for row in tbl.rows:
        print(" | ".join(c.text.strip() for c in row.cells))
