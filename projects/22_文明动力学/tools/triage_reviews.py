# -*- coding: utf-8 -*-
from pathlib import Path
PROJECT = Path(__file__).resolve().parents[1]
TOOLS = Path(__file__).resolve().parent

"""审校报告结构化提取（兼容多种问题条目的书写格式）。"""
import io
import os
import re

ROOT = str(PROJECT / "reviews")
OUT = str(TOOLS / "审校意见提取.txt")

SEV = re.compile(r"(?:【严重度\s*[:：]?\s*(?P<s1>[高中低])】|\*\*(?:【(?P<s2>[高中低])】)\*\*|【(?P<s3>[高中低])】)")
POS = re.compile(r"位置[：:]\s*(?P<pos>[^→\-]{0,80})")
SCORE = re.compile(r"\*\*(\d+(?:\.\d+)?)\s*/\s*10\*\*")


def main():
    files = sorted(f for f in os.listdir(ROOT) if re.match(r"chapter_\d+_审校\.md$", f))
    out = ["审校报告：%d 份" % len(files)]
    for f in files:
        n = int(re.search(r"chapter_(\d+)", f).group(1))
        with io.open(os.path.join(ROOT, f), "r", encoding="utf-8") as fh:
            t = fh.read()
        m = SCORE.search(t)
        score = m.group(1) if m else "?"
        lines = t.splitlines()
        issues = []
        for i, line in enumerate(lines):
            mm = SEV.search(line)
            if not mm:
                continue
            sev = mm.group("s1") or mm.group("s2") or mm.group("s3")
            body = line.strip()
            pm = POS.search(body)
            pos = pm.group("pos").strip() if pm else ""
            rest = body[body.find("→") + 1:].strip() if "→" in body else body
            # 位置之后、→之前的问题描述
            if pm and "→" in body:
                prob = body[pm.end():body.find("→")].strip(" ：:")
            else:
                prob = ""
            issues.append((sev, pos, prob, rest[:220]))
        concl = ""
        if "## 结论" in t:
            tail = t.split("## 结论", 1)[1]
            concl = " ".join(x.strip() for x in tail.splitlines() if x.strip())[:100]
        cross = ""
        for line in lines:
            if "跨章检查" in line and ("：" in line or ":" in line):
                cross = line.strip()[:180]
                break
        out.append("")
        out.append("=" * 72)
        out.append("第%d章  评分 %s  问题 %d 条  结论：%s" % (n, score, len(issues), concl))
        out.append("跨章：%s" % (cross or "—"))
        for sev, pos, prob, rest in issues:
            out.append("  [%s] %s" % (sev, (prob or pos)[:110]))
            out.append("       → %s" % rest[:200])
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    print("已写出 %s（%d 份）" % (OUT, len(files)))


if __name__ == "__main__":
    main()
