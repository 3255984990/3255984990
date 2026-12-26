# -*- coding: utf-8 -*-
import io, re

targets = {
    "content_a.py": ["作业二", "作业三", "作业四"],
    "content_b.py": ["作业六", "作业七", "作业八", "主要参考文献"],
}

for fname, names in targets.items():
    with io.open(fname, encoding="utf-8") as f:
        text = f.read()
    for name in names:
        old = "# %s\n# =====================================================================\n" % name
        new = old.rstrip("\n") + "\nB((\"sec\", \"%s\"))\n" % name
        new = old.rstrip("\n") + '\nB(("sec", "%s"))\n' % name
        if old not in text:
            raise SystemExit("marker not found: %s in %s" % (name, fname))
        text = text.replace(old, new, 1)
    with io.open(fname, "w", encoding="utf-8") as f:
        f.write(text)
    print("ok", fname, text.count('("sec"'))
