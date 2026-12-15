# -*- coding: utf-8 -*-
from pathlib import Path
PROJECT = Path(__file__).resolve().parents[1]
TOOLS = Path(__file__).resolve().parent

"""《文明动力学》数字基线不变式核验（确定性脚本，不调 API）。

正文以汉字数字为主（偶用阿拉伯数字），故正则须同时覆盖两种写法。
每条不变式做两件事：
1) 必须出现：正文某处应当出现指定口径（防漏写/漂移）
2) 禁止出现：与基线冲突的近似写法（防各章各自为政）
exempt：豁免章（该章内出现同类写法属合法，如 ch8 逐案给样本值）

输出：终端摘要 + projects/22_文明动力学/reviews/数字基线核验.md
"""
import io
import os
import re

ROOT = str(PROJECT)
CH_DIR = os.path.join(ROOT, "chapters")
REVIEW_DIR = os.path.join(ROOT, "reviews")

RULES = [
    {
        "name": "制度更替周期", "desc": "T_inst = 32 年（ch8 逐案样本值除外）",
        "must": [r"制度更替周期[^。\n]{0,10}(?:三十二|32)\s*年"],
        "forbid": [r"制度更替周期[^。\n]{0,10}(?:三十|三十五|31|33)\s*年"],
        "exempt": {8},
    },
    {
        "name": "崩溃窗口", "desc": "48—96 年，中位 64 年",
        "must": [r"(?:四十八到九十六|48\s*年\s*至\s*96\s*年)",
                 r"中位[^。\n]{0,4}(?:六十四|64)\s*年"],
        "forbid": [r"崩溃窗口[^。\n]{0,24}(?:四十|五十|七十|八十|九十)年"],
        "exempt": set(),
    },
    {
        "name": "q 阈值", "desc": "q* = 0.80",
        "must": [r"q\*\s*=\s*0\.80"],
        "forbid": [r"q\*\s*=\s*(?!0\.80)0\.\d+"],
        "exempt": set(),
    },
    {
        "name": "半径单位", "desc": "1 单位 = 6 公里；R* = 2.69 单位 ≈ 16 公里",
        "must": [r"1\s*单位\s*=\s*6\s*公里", r"2\.69\s*单位"],
        "forbid": [r"2\.69\s*公里"],
        "exempt": set(),
    },
    {
        "name": "c₀ 经验值", "desc": "石环带 4.2、苇原 8.0、南屿 9.5 节点/公里",
        "must": [r"4\.2\s*节点/公里", r"8\.0\s*节点/公里", r"9\.5\s*节点/公里"],
        "forbid": [],
        "custom": "c0",
        "exempt": set(),
    },
    {
        "name": "q_e", "desc": "苇原实测 0.62；分岔区间 [0.45, 0.70]",
        "must": [r"q_e\s*=\s*0\.62", r"0\.45\s*,\s*0\.70"],
        "forbid": [],
        "exempt": set(),
    },
    {
        "name": "联邦重标", "desc": "R_gov = 41 光分钟；R* = 2.7 光分钟；比值 15.2",
        "must": [r"四十一个光分钟", r"二点七个光分钟", r"15\.2"],
        "forbid": [r"管辖半径[^。\n]{0,14}(?:三十|五十|六十)个?光分钟"],
        "exempt": set(),
    },
    {
        "name": "九星断联", "desc": "72 小时；官方死亡十一万两千",
        "must": [r"七十二小时", r"十一万两千"],
        "forbid": [],
        "exempt": set(),
    },
    {
        "name": "第二次失败", "desc": "推迟 19 个月",
        "must": [r"十九个月"],
        "forbid": [r"推迟[^。\n]{0,8}(?:九个月|十八个月|二十个月)"],
        "exempt": set(),
    },
    {
        "name": "南屿人口序列", "desc": "2196 年三万七千；2218 年三万一千六百一十二；2224 年二万九千八百零六",
        "must": [r"三万七千", r"二万九千八百零六"],
        "forbid": [],
        "docs_must": [r"31,612|三万一千六百一十二"],
        "exempt": set(),
    },
    {
        "name": "实验规模", "desc": "三千户 / 九千六百四十二人",
        "must": [r"三千户", r"九千六百四十二人"],
        "forbid": [],
        "exempt": set(),
    },
    {
        "name": "量尺年代", "desc": "ch8 第三把（2201）→ ch13 八年 / ch16 十七年 / ch23 三十八年 / ch24 四十二年",
        "must": [r"用了八年", r"用了十七年", r"用了三十八年", r"三十八年之反复持握", r"四十二年之反复持握"],
        "forbid": [r"(?:量尺|共识量尺|这尺|尺子)[^。\n]{0,12}用了(?:二十二|22)\s*年",
                   r"(?:量尺|共识量尺|这尺|尺子)[^。\n]{0,12}用了(?:五十年|50)\s*年"],
        "exempt": set(),
    },
    {
        "name": "三次失败年份", "desc": "作废 2214／封存 2216／公开 2239／停职 2241",
        "must": [r"二二一四年", r"二二一六年", r"二二三九年", r"二二四一年"],
        "forbid": [],
        "exempt": set(),
    },
    {
        "name": "实验批次", "desc": "三批 337/336/339 户，合计一千零一十二户",
        "must": [r"一千零一十二户", r"三百三十七户", r"三百三十六户", r"三百三十九户"],
        "forbid": [],
        "exempt": set(),
    },
    {
        "name": "末次测量", "desc": "360 单元 / 310 按时 / q=0.86 / R=12 公里",
        "must": [r"三百六十", r"三百一十", r"0\.86", r"十二公里"],
        "forbid": [],
        "exempt": set(),
    },
]


def load():
    texts = {}
    for f in sorted(os.listdir(CH_DIR)):
        if f.startswith("chapter_") and f.endswith(".md"):
            n = int(re.search(r"chapter_(\d+)", f).group(1))
            with io.open(os.path.join(CH_DIR, f), "r", encoding="utf-8") as fh:
                texts[n] = fh.read()
    return texts


def find_hits(texts, rx, exempt):
    pat = re.compile(rx)
    hits = []
    for n, t in sorted(texts.items()):
        if n in exempt:
            continue
        for line in t.splitlines():
            if pat.search(line):
                s = line.strip()
                if len(s) > 110:
                    s = s[:110] + "…"
                hits.append((n, s))
    return hits


C0_EXPECTED = {"石环带": "4.2", "苇原": "8.0", "南屿": "9.5"}


def check_c0(texts):
    """逐子句核对 c₀ 经验值：同一子句内共同体名与数值必须配套（中文逗号不算句末）。"""
    hits = []
    for n, t in sorted(texts.items()):
        for line in t.splitlines():
            for clause in re.split(r"[。；，、\n]", line):
                if "节点/公里" not in clause:
                    continue
                m = re.search(r"(\d(?:\.\d)?)\s*节点/公里", clause)
                if not m:
                    continue
                name = None
                for k in C0_EXPECTED:
                    if k in clause:
                        name = k
                        break
                if name is None:
                    continue
                if m.group(1) != C0_EXPECTED[name]:
                    hits.append((n, clause.strip()))
    return hits


def load_docs():
    docs = {}
    for name in ("03-大纲.md", "05-写作执行规范.md"):
        path = os.path.join(ROOT, name)
        if os.path.exists(path):
            with io.open(path, "r", encoding="utf-8") as fh:
                docs[name] = fh.read()
    return docs


def main():
    texts = load()
    docs = load_docs()
    lines = ["# 《文明动力学》数字基线核验（确定性脚本）", "",
             "- 范围：正文 24 章（`chapters/`）；标注「设定稿」的条目改查 `03-大纲.md`／`05-写作执行规范.md`",
             "- 方法：每条不变式跑「必须出现」与「禁止出现」两组正则；正文以汉字数字为主，正则同时覆盖两种写法",
             "- 豁免章：`ch8` 的制度更替周期逐案样本值（32/30/35）属合法分案值",
             ""]
    fails = total = 0
    for rule in RULES:
        exempt = rule.get("exempt", set())
        lines.append("## %s —— %s" % (rule["name"], rule["desc"]))
        lines.append("")
        for rx in rule["must"]:
            total += 1
            hits = find_hits(texts, rx, exempt)
            if hits:
                lines.append("- [必须出现 ✓] `%s` —— 命中 %d 处（%s）" % (
                    rx, len(hits), "、".join("ch%02d" % n for n, _ in hits[:12])))
            else:
                fails += 1
                lines.append("- [必须出现 ✗] `%s` —— **全书未命中**" % rx)
        for rx in rule.get("docs_must", []):
            total += 1
            hit_docs = [name for name, text in docs.items() if re.search(rx, text)]
            if hit_docs:
                lines.append("- [设定稿须有 ✓] `%s` —— 命中 %s" % (rx, "、".join(hit_docs)))
            else:
                fails += 1
                lines.append("- [设定稿须有 ✗] `%s` —— **设定稿未命中**" % rx)
        if rule.get("custom") == "c0":
            total += 1
            hits = check_c0(texts)
            if hits:
                fails += 1
                lines.append("- [子句配套 ✗] c₀ 值须与共同体名同子句配套 —— 命中 %d 处：" % len(hits))
                for n, s in hits[:8]:
                    lines.append("    - ch%02d  %s" % (n, s))
            else:
                lines.append("- [子句配套 ✓] c₀ 值须与共同体名同子句配套 —— 无异常")
        for rx in rule["forbid"]:
            total += 1
            hits = find_hits(texts, rx, exempt)
            if hits:
                fails += 1
                lines.append("- [禁止出现 ✗] `%s` —— 命中 %d 处：" % (rx, len(hits)))
                for n, s in hits[:8]:
                    lines.append("    - ch%02d  %s" % (n, s))
            else:
                lines.append("- [禁止出现 ✓] `%s` —— 无命中" % rx)
        lines.append("")
    lines += ["---", "", "总计 %d 项检查，未通过 %d 项。" % (total, fails)]
    os.makedirs(REVIEW_DIR, exist_ok=True)
    out = os.path.join(REVIEW_DIR, "数字基线核验.md")
    with io.open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    print("未通过 %d / %d 项；报告：%s" % (fails, total, out))
    for line in lines:
        if "✗" in line:
            print("  " + line)


if __name__ == "__main__":
    main()
