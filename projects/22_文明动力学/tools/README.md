# 《文明动力学》核验工具

审校链使用的确定性脚本与裁定数据。所有路径由脚本所在位置推导（`PROJECT = parents[1]`），不依赖任何临时目录；在仓库根目录执行即可。

## 核验脚本（只读正文，不改写）

```bash
python projects/22_文明动力学/tools/check_wmdlx.py      # 24章字数/对白比例/全角引号/禁用词/符号白名单
python projects/22_文明动力学/tools/check_baseline.py   # 48项数字基线不变式 → reviews/数字基线核验.md
python projects/22_文明动力学/tools/check_years.py      # 年份写法扫描（已知唯一误报：「这二十二年里」）
python projects/22_文明动力学/tools/check_ages4.py      # 21处人物年龄（虚岁 ±1 容差）
python projects/22_文明动力学/tools/check_en.py         # 英译残留汉字与术语漂移
python projects/22_文明动力学/tools/check_infodump.py   # 逐段字数实测（论文块「超长」意见的判定依据）
python projects/22_文明动力学/tools/extract_hooks.py    # 各章论文块前最后一段 → reviews/钩子实测.txt
```

本轮最终结果：对白 36.2%；数字基线 48/48；年龄 21 处全通过；英译零残留汉字；论文块占非空白字符 21.6%，散文段最长 323 字。

## 审校裁定（会写回报告，重跑幂等）

```bash
python projects/22_文明动力学/tools/triage_reviews.py   # 24份报告结构化提取 → tools/审校意见提取.txt
python projects/22_文明动力学/tools/apply_verdicts.py   # 按 verdicts.json 把「作者裁定」段追加到各报告末尾
```

`verdicts.json` 保存 24 章的逐条裁定（模型评分 / 判定 / 通过结论）。`apply_verdicts.py` 不会改写审校模型的原文，只在末尾追加/替换「## 作者裁定（人工复核 · 审校链）」段，并同步 `state.json`；重跑不会重复插入水平线。

裁定段的措辞驱动 `pipeline/stages.py` 的 `stage_revise`：含「可直接通过」且不含「需修改」→ 跳过该章；否则按采纳项执行修订。本书 24 章均已裁定通过，故修订阶段 0 章重写——真缺陷已由作者落笔修复并同步中英产物。

## 结果文档

- `reviews/审校裁定.md`：采纳清单与未采纳意见的脚本证据
- `reviews/数字基线核验.md`：48 项不变式逐项结果
- `reviews/全书连续性报告.md`：机器预检 + LLM 跨章复核 + 作者裁定
- `reviews/chapter_001..024_审校.md`：24 份审校报告及逐章作者裁定
