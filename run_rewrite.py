# -*- coding: utf-8 -*-
import docx
from docx_rewrite_base import apply_edits, SRC14, SRC58, OUT14, OUT58
from content_14 import E14, T14
from content_58 import E58, T58


def run(src, dst, edits, table_edits, label):
    doc = docx.Document(src)
    # show table originals for verification
    for (ti, ri, ci), new in sorted(table_edits.items()):
        old = doc.tables[ti].rows[ri].cells[ci].text
        print(f"  T{ti}[{ri},{ci}] OLD={old!r}")
    missing = apply_edits(doc, edits, table_edits)
    print(f"[{label}] paragraphs mapped: {len(edits) - len(missing)}/{len(edits)}")
    if missing:
        for m in missing:
            print("   MISSING:", m)
        raise SystemExit(1)
    doc.save(dst)
    print(f"[{label}] saved -> {dst}")


if __name__ == "__main__":
    run(SRC14, OUT14, E14, T14, "doc1")
    run(SRC58, OUT58, E58, T58, "doc2")
