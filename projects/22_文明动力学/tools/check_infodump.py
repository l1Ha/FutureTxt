# -*- coding: utf-8 -*-
from pathlib import Path
PROJECT = Path(__file__).resolve().parents[1]
TOOLS = Path(__file__).resolve().parent

"""实测《文明动力学》正文：逐段长度、论文块结构，核对「单段技术解释 ≤ 200 字」红线。

- 段落切分：空行分隔；代码块 ``` 内的内容单列（公式不算说明文）
- 统计：最长说明文段落、>200 字段落清单、论文块总长度占比
"""
import io
import os
import re

ROOT = str(PROJECT / "chapters")

PAPER_RE = re.compile(r"^〔论文·")


def split_segments(text):
    """返回 (kind, content) 序列：kind ∈ {prose, code, paper_head}"""
    out = []
    in_code = False
    for block in re.split(r"\n\s*\n", text):
        b = block.strip()
        if not b:
            continue
        if b.startswith("```"):
            # 代码块整体（可能含前后文字）
            parts = re.split(r"```[a-zA-Z]*\n?", b)
            for i, p in enumerate(parts):
                p = p.strip()
                if not p:
                    continue
                if i % 2 == 1:
                    out.append(("code", p))
                else:
                    out.append(("prose", p))
            continue
        out.append(("prose", b))
    return out


def main():
    longest = []
    over200 = []
    paper_chars = 0
    total_chars = 0
    per_chapter = []
    for n in range(1, 25):
        p = os.path.join(ROOT, "chapter_%03d.md" % n)
        with io.open(p, "r", encoding="utf-8") as f:
            t = f.read()
        segs = split_segments(t)
        in_paper = False
        ch_paper = 0
        ch_longest = 0
        for kind, body in segs:
            if kind == "prose" and PAPER_RE.match(body):
                in_paper = True
                continue
            L = len(re.sub(r"\s+", "", body))
            total_chars += L
            if in_paper:
                paper_chars += L
                ch_paper += L
            if kind == "prose" and L > ch_longest:
                ch_longest = L
            if kind == "prose" and L > 200:
                over200.append((n, L, body[:40]))
            longest.append((L, n, body[:30]))
        per_chapter.append((n, ch_paper, ch_longest, len(segs)))
    longest.sort(reverse=True)
    print("全书正文（不含代码块）非空白字符：%d" % total_chars)
    print("论文块部分：%d（占 %.1f%%）" % (paper_chars, 100.0 * paper_chars / total_chars))
    print()
    print("== 单段 >200 字的段落清单 ==")
    if not over200:
        print("  无")
    for n, L, head in sorted(over200, key=lambda x: -x[1]):
        print("  ch%02d  %4d 字  %s…" % (n, L, head))
    print()
    print("== 最长 15 个说明文段落 ==")
    for L, n, head in longest[:15]:
        print("  ch%02d  %4d 字  %s…" % (n, L, head))
    print()
    print("== 逐章：论文块字符 / 最长段落 / 段数 ==")
    for n, cp, cl, seg in per_chapter:
        print("  ch%02d  论文 %5d  最长段 %4d  段数 %3d" % (n, cp, cl, seg))


if __name__ == "__main__":
    main()
