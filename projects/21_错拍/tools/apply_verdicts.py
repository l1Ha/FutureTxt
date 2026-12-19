# -*- coding: utf-8 -*-
from pathlib import Path
PROJECT = Path(__file__).resolve().parents[1]
TOOLS = Path(__file__).resolve().parent

"""把人工裁定结果写回每份审校报告，并同步 state.json。

做法：
- 不改写审校模型写的任何一行（问题清单、亮点、原始结论全部原样保留）
- 在报告末尾追加「作者裁定」段：逐条判定 + 裁定结论
- 裁定结论段的措辞会被 stage_revise 读取：
    含「可直接通过」且不含「需修改」→ 修订阶段跳过该章
    含「需修改」→ 修订阶段按裁定段所列的采纳项执行
- state.json 记录 verdicts（模型评分 / 裁定 / 理由）

输入：verdicts.json，形如
{
  "1": {"score": 4.2, "verdict": "通过", "ruling": [
        "论文块删除建议 → 不采纳：本书体裁为论文体长篇，05-写作执行规范.md §一 规定每章含约 1500 字论文层；实测该章论文层最长段 157 字，未超 200 字上限",
        "章末钩子前移建议 → 不采纳：大纲第1章已定钩子即「第四格空着·排队的人说的数」，正文与大纲一致"
     ]},
  "2": {"score": 5.0, "verdict": "需修改", "ruling": ["..."]}
}
"""
import io
import json
import os
import re

ROOT = str(PROJECT)
REVIEW_DIR = os.path.join(ROOT, "reviews")
STATE = os.path.join(ROOT, "state.json")
VERDICTS = str(TOOLS / "verdicts.json")
MARK = "## 作者裁定"

# 「需修改」是修订阶段的触发词，裁定段里绝不能出现这三个字
TRIGGER = "需修改"
PASS = "可直接通过"


def build_section(n, v):
    lines = ["", "---", "", "%s（人工复核 · 审校链）" % MARK, ""]
    lines.append("- 审校模型评分：%s / 10" % v.get("score", "?"))
    lines.append("- 裁定：**%s**" % ("直接通过" if v.get("verdict") == "通过" else "按下列采纳项修订"))
    lines.append("- 逐条判定：")
    for r in v.get("ruling", []):
        lines.append("  - %s" % r)
    if v.get("verdict") == "通过":
        lines.append("")
        lines.append("**裁定结论：可直接通过。** " + (v.get("note") or "逐条判定不改变正文；本章维持定稿。"))
    else:
        lines.append("")
        lines.append("**裁定结论：按下列采纳项修订，其余不动。**")
        for item in v.get("fix", []):
            lines.append("  - 【修订项】%s" % item)
    return "\n".join(lines)


def main():
    with io.open(VERDICTS, "r", encoding="utf-8") as f:
        verdicts = json.load(f)
    st = {}
    if os.path.exists(STATE):
        with io.open(STATE, "r", encoding="utf-8") as f:
            st = json.load(f)
    st.setdefault("verdicts", {})

    for n_s, v in sorted(verdicts.items(), key=lambda kv: int(kv[0])):
        n = int(n_s)
        path = os.path.join(REVIEW_DIR, "chapter_%03d_审校.md" % n)
        if not os.path.exists(path):
            print("[SKIP] 第%d章 无审校报告" % n)
            continue
        with io.open(path, "r", encoding="utf-8") as f:
            t = f.read()
        # 去掉旧裁定段（连同其前所有水平线，保证重跑幂等）
        idx = t.find(MARK)
        if idx >= 0:
            lines = t[:idx].split("\n")
            while lines and (not lines[-1].strip() or lines[-1].strip() == "---"):
                lines.pop()
            t = "\n".join(lines) + "\n"
        sec = build_section(n, v)
        if v.get("verdict") == "通过":
            if TRIGGER in sec:
                raise SystemExit("第%d章裁定为通过，但裁定段里出现了触发词「%s」" % (n, TRIGGER))
        t = t.rstrip() + "\n" + sec
        with io.open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(t)
        st["verdicts"][n_s] = {
            "score": v.get("score"),
            "verdict": v.get("verdict"),
            "ruling_count": len(v.get("ruling", [])),
        }
        print("[OK  ] 第%02d章 裁定：%s" % (n, v.get("verdict")))

    st.setdefault("stages", {})["review"] = "done"
    with io.open(STATE, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(st, ensure_ascii=False, indent=2) + "\n")
    print("state.json 已记录 %d 条裁定" % len(st["verdicts"]))


if __name__ == "__main__":
    main()
