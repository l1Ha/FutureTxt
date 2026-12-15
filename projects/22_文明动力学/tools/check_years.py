# -*- coding: utf-8 -*-
from pathlib import Path
PROJECT = Path(__file__).resolve().parents[1]
TOOLS = Path(__file__).resolve().parent

"""扫描《文明动力学》正文与设定文档中的年份体例误写。
规则：四位数年份应写作 二一XX / 二二XX / 二〇XX / 一九XX 等（前两位为千位+百位）。
     三位数年份（二二〇年、二三五年的）视为可疑。
     允许例外：二〇九八（2098）这类真二十世纪年份。
"""
import os
import re
import sys

ROOT = str(PROJECT)
CN = "〇一二三四五六七八九"
FOUR = re.compile("[" + CN + "]{4}")
THREE = re.compile("[" + CN + "]{3}")

VALID_PREFIX = {
    "一七", "一八", "一九", "二〇", "二一", "二二", "二三",
}
# 允许出现的真二十世纪年份
ALLOW = {"二〇九八"}


def is_year_token(s):
    # 必须以〇结尾的年份写法：XX〇X / XX一X ... 本法只取形如 二一〇一 的四位块
    return True


def scan(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    out = []
    for i, line in enumerate(lines, 1):
        for m in FOUR.finditer(line):
            tok = m.group(0)
            if tok in ALLOW:
                continue
            pre = tok[:2]
            if pre not in VALID_PREFIX:
                continue
            # 三位前缀 + 单位位；检查后两位是否为合法两位数写法
            tail = tok[2:]
            if not all(c in CN for c in tail):
                continue
            # 合法四位年份：尾两位不能是 "十X" 之外的问题，这里只查明显误写
            # 关键误写：二三XX（应为二二XX）、二一XX 之外的 22xx
            if tok.startswith("二三"):
                out.append((i, tok, "前三XX，疑为二二XX", line.strip()[:80]))
            if tok.startswith("二一") and tail[0] == "二":
                # 二一 二X? 不存在，正常年份 21xx 尾两位 00-99
                pass
            if tok[2] == "十":
                out.append((i, tok, "尾位含「十」，四位年份不写十", line.strip()[:80]))
        for m in THREE.finditer(line):
            tok = m.group(0)
            # 三位数字块若后接「年」或「年代」等，视为可疑三位年份
            tailtxt = line[m.end():m.end() + 2]
            if re.match("^(年|世纪|年代|年[度代])", tailtxt):
                if tok in ALLOW:
                    continue
                out.append((i, tok, "三位年份块", line.strip()[:80]))
    return out


def main():
    files = []
    for base, dirs, names in os.walk(ROOT):
        for n in names:
            if n.endswith(".md"):
                files.append(os.path.join(base, n))
    bad = 0
    for p in sorted(files):
        res = scan(p)
        if res:
            rel = os.path.relpath(p, ROOT)
            print("== %s" % rel)
            for i, tok, why, txt in res:
                print("  L%-5d %s  [%s]  %s" % (i, tok, why, txt))
                bad += 1
    print("total suspicious: %d" % bad)


if __name__ == "__main__":
    main()
