# -*- coding: utf-8 -*-
"""Drop stray blank spacer paragraphs that sit right before a figure."""
import docx
from docx_rewrite_base import OUT14, OUT58


def cleanup(path):
    d = docx.Document(path)
    removed = 0
    paras = d.paragraphs
    for i, p in enumerate(paras):
        nxt = paras[i + 1] if i + 1 < len(paras) else None
        if nxt is None:
            continue
        nxt_has_pic = bool(nxt._p.xpath('.//w:drawing')) or bool(nxt._p.xpath('.//w:pict'))
        is_empty = (p.text.strip() == "") and not p._p.xpath('.//w:drawing') and not p._p.xpath('.//w:pict')
        if is_empty and nxt_has_pic:
            p._element.getparent().remove(p._element)
            removed += 1
    d.save(path)
    print(path, "blank paragraphs before figures removed:", removed)


cleanup(OUT14)
cleanup(OUT58)
