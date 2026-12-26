# -*- coding: utf-8 -*-
"""Keep each figure paragraph on the same page as its caption."""
import docx
from docx_rewrite_base import OUT14, OUT58
from docx.oxml.ns import qn


def fix(path):
    d = docx.Document(path)
    n = 0
    for p in d.paragraphs:
        has_pic = bool(p._p.xpath('.//w:drawing')) or bool(p._p.xpath('.//w:pict'))
        if has_pic:
            p.paragraph_format.keep_with_next = True
            n += 1
    d.save(path)
    print(path, "figures kept with caption:", n)


fix(OUT14)
fix(OUT58)
