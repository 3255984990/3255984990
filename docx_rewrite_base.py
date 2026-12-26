# -*- coding: utf-8 -*-
"""Rewrite lab report docx files: paraphrase body text, keep images/tables/layout."""
import copy
import datetime
import sys
import docx

NAME = "林志"
SID = "2023307220813"
OLD_NAME = "徐鸣海"
OLD_SID = "2023307220806"

DESK = "C:/Users/Administrator/Desktop/"
SRC14 = DESK + "机器人实验课_MATLAB仿真实验报告（实验1-4）.docx"
SRC58 = DESK + "机器人实验课_MATLAB仿真实验报告（实验5-8）.docx"
OUT14 = DESK + "机器人实验课_MATLAB仿真实验报告（实验1-4）_林志.docx"
OUT58 = DESK + "机器人实验课_MATLAB仿真实验报告（实验5-8）_林志.docx"

HEAD_OLD = ["一、实验目的", "四、实验结果"]
HEAD_NEW = ["一、实验目的与要求", "四、实验结果与分析"]


def set_para_text(p, text):
    runs = p.runs
    if not runs:
        p.add_run(text)
        return
    runs[0].text = text
    for r in runs[1:]:
        r._element.getparent().remove(r._element)


def apply_edits(doc, edits, table_edits, fix_identity=True):
    missing = []
    used = {}
    for p in doc.paragraphs:
        t = p.text
        if t in edits:
            set_para_text(p, edits[t])
            used[t] = used.get(t, 0) + 1
    for old, new in edits.items():
        if old not in used:
            missing.append(old)

    for (ti, ri, ci), new in table_edits.items():
        cell = doc.tables[ti].rows[ri].cells[ci]
        paras = cell.paragraphs
        set_para_text(paras[0], new)
        for extra in paras[1:]:
            extra._element.getparent().remove(extra._element)

    if fix_identity:
        for p in doc.paragraphs[:12]:
            for r in p.runs:
                if r.text == OLD_NAME:
                    r.text = NAME
                elif r.text == OLD_SID:
                    r.text = SID

    cp = doc.core_properties
    now = datetime.datetime.now()
    cp.author = NAME
    cp.last_modified_by = NAME
    cp.created = now
    cp.modified = now
    cp.title = "机器人实验课程 MATLAB 仿真实验报告"
    cp.comments = ""
    return missing
