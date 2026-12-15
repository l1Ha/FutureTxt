# -*- coding: utf-8 -*-
from pathlib import Path
PROJECT = Path(__file__).resolve().parents[1]
TOOLS = Path(__file__).resolve().parent

"""《文明动力学》人物年龄自洽核验。
规则：以 02-角色.md 既定生年为准，正文出现的岁数必须等于 (场景年 - 生年)，
      或等于场景年 - 生年 ± 1（中文虚岁容差）。多场景章取任一场景年成立即可。
"""
import os
import re

ROOT = str(PROJECT / "chapters")

BIRTH = {
    "程砚": 2149, "祁令仪": 2141, "曲遥": 2186, "商朔": 2136, "邵秧": 2157,
    "应良": 2164, "孟既明": 2120, "邢野": 2173, "柯远": 2190, "晏河": 2135,
    "靳长庚": 2175, "纪姓管理员": 2125, "温": 2136, "郝维": 2126,
    "骆平": 2129, "郗兰": 2131, "庄静": 2132, "韦安": 2145, "阎先生": 2118,
    "陶广田": 2177, "蔺二柱": 2184,
}

SCENES = {
    1: [2187], 2: [2188], 3: [2189], 4: [2191], 5: [2194],
    6: [2195, 2196], 7: [2197], 8: [2200, 2201], 9: [2201, 2202, 2203],
    10: [2203, 2204, 2205], 11: [2206], 12: [2209], 13: [2209], 14: [2211],
    15: [2216], 16: [2218], 17: [2218], 18: [2221, 2223], 19: [2224],
    20: [2226, 2227], 21: [2229, 2230, 2231, 2232],
    22: [2233, 2235, 2236, 2237], 23: [2238, 2239], 24: [2241, 2243],
}

CN_NUM = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7,
          "八": 8, "九": 9, "〇": 0, "十": 10, "两": 2}


def cn2int(s):
    s = s.strip()
    if not s:
        return None
    if s == "十":
        return 10
    if "十" in s:
        a, _, b = s.partition("十")
        tens = CN_NUM.get(a, 1) if a else 1
        ones = CN_NUM.get(b, 0) if b else 0
        return tens * 10 + ones
    if s in CN_NUM:
        return CN_NUM[s]
    # 多字数字，如 九十九
    if all(ch in CN_NUM for ch in s):
        n = 0
        for ch in s:
            n = n * 10 + CN_NUM[ch]
        return n
    return None


def main():
    files = sorted(f for f in os.listdir(ROOT) if f.startswith("chapter_"))
    problems = []
    checked = 0
    for f in files:
        ch = int(re.search(r"chapter_(\d+)", f).group(1))
        years = SCENES.get(ch, [])
        with open(os.path.join(ROOT, f), "r", encoding="utf-8") as fh:
            lines = fh.readlines()
        for i, line in enumerate(lines, 1):
            for name in BIRTH:
                for m in re.finditer(
                    re.escape(name) + r"[^，。！？；：“”\n]{0,10}?([零一二三四五六七八九十两]{1,3})岁",
                    line):
                    num = m.group(1)
                    age = cn2int(num)
                    if age is None or age > 130:
                        continue
                    birth = BIRTH[name]
                    checked += 1
                    ok = any(abs((y - birth) - age) <= 1 for y in years)
                    if not ok:
                        problems.append((f, i, name, age, birth, years,
                                         line.strip()[:70]))
    print("已核验年龄出现次数：%d" % checked)
    if not problems:
        print("【年龄自洽】全部通过")
        return
    for f, i, name, age, birth, years, txt in problems:
        print("  %s L%-4d %s：正文 %d 岁，生年 %d -> 期望 %s；场景年 %s | %s"
              % (f, i, name, age, birth,
                 "/".join(str(y - birth) for y in years), years, txt))
    print("可疑条目：%d" % len(problems))


if __name__ == "__main__":
    main()
