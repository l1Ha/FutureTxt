# -*- coding: utf-8 -*-
"""《文明动力学》正文自检脚本：字数/对白/引号/禁用词/符号白名单。

用法：
    python "projects/22_文明动力学/tools/check_wmdlx.py"
"""
from pathlib import Path
PROJECT = Path(__file__).resolve().parents[1]
TOOLS = Path(__file__).resolve().parent

import os
import re
import sys

ROOT = str(PROJECT)
CH = os.path.join(ROOT, "chapters")

# 全角引号
LQ, RQ = "\u201c", "\u201d"

# 禁止提前项：出现该章号即违规
FORBID_EARLY = {
    "尺度律": 8,        # 最早第8章
    "缩小律": 21,       # 卷三第21章（04-中心模型 论文块节次映射）
    "可分岔的共识": 18,  # 卷三第18章（04-中心模型 论文块节次映射）
}
BANNED = ["本章", "前文", "读者", "作者想说", "伏笔", "钩子", "大纲", "启示",
          "警示", "值得深思", "人类共同的命运"]
# 禁用数值（04-中心模型.md 第九节「正文可引用的参数白名单」）
BANNED_NUM = ["0.01733", "0.01155", "0.00729", "1.00", "4.00", "0.12", "0.09",
               "0.35", "0.22", "0.14", "0.10", "0.62", "0.050", "0.011",
               "0.011", "0.006", "0.021", "1.1", "0.08", "0.45"]


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def main():
    files = sorted(f for f in os.listdir(CH) if f.endswith(".md"))
    total = 0
    total_dlg = 0
    problems = []
    rows = []
    for name in files:
        n = int(re.search(r"chapter_(\d+)", name).group(1))
        text = read(os.path.join(CH, name))
        body = re.sub(r"^#.*$", "", text, flags=re.M)
        chars = len(re.sub(r"\s", "", body))
        dlg = sum(len(m) for m in re.findall(LQ + r"[^" + LQ + RQ + r"]*" + RQ, body))
        pct = round(dlg * 100 / max(chars, 1), 1)
        # 场景层（论文块之前）单独统计
        scene = body.split("〔论文")[0]
        schars = len(re.sub(r"\s", "", scene))
        sdlg = sum(len(m) for m in re.findall(LQ + r"[^" + LQ + RQ + r"]*" + RQ, scene))
        spct = round(sdlg * 100 / max(schars, 1), 1)
        total += chars
        total_dlg += dlg
        lo, hi = body.count(LQ), body.count(RQ)
        if lo != hi:
            problems.append("%s 引号不成对 %d/%d" % (name, lo, hi))
        if '"' in body or "'" in body:
            problems.append("%s 残留 ASCII 引号" % name)
        if body.count("「") != body.count("」"):
            problems.append("%s 直角引号不成对" % name)
        if "「" in body or "」" in body:
            problems.append("%s 出现直角引号（本书正文用全角“”）" % name)
        for w, earliest in FORBID_EARLY.items():
            if w in body and n < earliest:
                problems.append("%s 提前出现「%s」（最早第%d章）" % (name, w, earliest))
        for w in BANNED:
            if w in body:
                problems.append("%s 出现禁用词「%s」" % (name, w))
        rows.append((name, chars, dlg, pct, spct))
    for name, chars, dlg, pct, spct in rows:
        flag = ""
        if chars < 4250:
            flag += " [字数偏低]"
        if pct < 28:
            flag += " [对白偏低]"
        if pct > 42:
            flag += " [对白偏高]"
        print("%-18s %6d字  对白%5d  %5.1f%%  场景%5.1f%%%s" % (
            name, chars, dlg, pct, spct, flag))
    print("-" * 56)
    print("合计 %d 字（叙事层），对白 %d，占 %.1f%%" % (
        total, total_dlg, total_dlg * 100 / max(total, 1)))
    print("章节数：%d（目标 24）" % len(rows))
    if problems:
        print("\n【问题】")
        for p in problems:
            print(" - " + p)
    else:
        print("\n【检查】全部通过")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
