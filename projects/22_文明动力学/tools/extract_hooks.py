# -*- coding: utf-8 -*-
from pathlib import Path
PROJECT = Path(__file__).resolve().parents[1]
TOOLS = Path(__file__).resolve().parent

"""提取每章「论文块之前的最后一段」——即真正的章末钩子，用于人工核对手法雷同。"""
import io
import os
import re

ROOT = str(PROJECT / "chapters")
PAPER = re.compile(r"^〔论文·")


def main():
    out = []
    for n in range(1, 25):
        p = os.path.join(ROOT, "chapter_%03d.md" % n)
        with io.open(p, "r", encoding="utf-8") as f:
            t = f.read()
        blocks = [b.strip() for b in re.split(r"\n\s*\n", t) if b.strip()]
        # 找论文块起点
        idx = None
        for i, b in enumerate(blocks):
            if PAPER.match(b):
                idx = i
                break
        narrative = blocks[:idx] if idx is not None else blocks
        # 末尾 2 段（去掉 —— 分隔符）
        tail = [b for b in narrative if b not in ("——", "---", "* * *")]
        last = tail[-1] if tail else ""
        prev = tail[-2] if len(tail) > 1 else ""
        out.append("=" * 70)
        out.append("第%d章" % n)
        out.append("  末段-1：%s" % (prev[:180] if prev else "（无）"))
        out.append("  末段  ：%s" % last[:220])
    path = str(PROJECT / "reviews" / "钩子实测.txt")
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    print("已写出 %s" % path)


if __name__ == "__main__":
    main()
