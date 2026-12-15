# -*- coding: utf-8 -*-
from pathlib import Path
PROJECT = Path(__file__).resolve().parents[1]
TOOLS = Path(__file__).resolve().parent

"""英译产物自检：章首行、残留中文、术语一致性、公式块还原。"""
import os
import re
from collections import Counter

EN = str(PROJECT / "chapters_en")

KEY = ["Cheng Yan", "Qi Lingyi", "Qu Yao", "Shang Shuo", "Shao Yang",
       "Ying Liang", "Ke Yuan", "Meng Jiming", "Lizhou", "Nanyu", "Weiyuan",
       "Stone Ring Belt", "Consensus Ruler", "Exit Register", "Coercion Register",
       "Half-Seal", "Voluntary Compliance Rate", "Coordination-Demand Radius",
       "Universal Text", "Tingkou", "Banyu"]


def main():
    files = sorted(f for f in os.listdir(EN) if f.endswith(".md"))
    cjk = Counter()
    problems = []
    total = 0
    for f in files:
        n = int(re.search(r"chapter_(\d+)", f).group(1))
        with open(os.path.join(EN, f), "r", encoding="utf-8") as fh:
            t = fh.read()
        total += len(re.sub(r"\s+", "", t))
        head = t.splitlines()[0] if t.splitlines() else ""
        if not re.match(r"^# Chapter %d: \S" % n, head):
            problems.append("%s 章首行异常：%s" % (f, head[:60]))
        # 残留汉字（允许专名误译，但应极少）
        han = re.findall(r"[\u4e00-\u9fa5]+", t)
        if han:
            cjk[f] = sum(len(h) for h in han)
        # 残留占位符
        if "\x00" in t:
            problems.append("%s 残留代码占位符" % f)
        # 代码块配对
        if t.count("```") % 2 != 0:
            problems.append("%s 代码块未闭合（%d 个 ```）" % (f, t.count("```")))
    print("英文章节数：%d；非空白字符合计：%d" % (len(files), total))
    print("残留汉字的章节：%s" % (dict(cjk) if cjk else "无"))
    # 术语一致性
    blob = "\n".join(open(os.path.join(EN, f), encoding="utf-8").read() for f in files)
    print("— 关键术语出现次数 —")
    for k in KEY:
        print("  %-26s %d" % (k, blob.count(k)))
    print("— 疑似译名漂移 —")
    drift = ["Lishou", "Cheng Yan ", "Shao Yangh", "Nanyu Autonomous Community",
             "Cooperation-Demand", "Required Coordination", "Consensus Register",
             "Exit Book", "Half Seal", "Coercion List", "Half-Print", "Half Stamp"]
    found = False
    for d in drift:
        c = blob.count(d)
        if c:
            print("  ⚠ %s ×%d" % (d, c))
            found = True
    if not found:
        print("  无")
    print("— 问题 —")
    if problems:
        for p in problems:
            print("  ⚠ " + p)
    else:
        print("  无")


if __name__ == "__main__":
    main()
