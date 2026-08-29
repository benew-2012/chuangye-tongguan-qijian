#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
主线关卡自检（演示"风险最大的先验证"的贝叶斯纪律）
对应: data/验证路线图.md 〇 主线关卡
用法:
    python scripts/gate_check.py                  # 交互式自检
    python scripts/gate_check.py --auto y y n n   # 非交互（AI/CI 环境，按顺序给 y/n）
"""
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

GATES = [
    ("关卡1 问题关", "已完成 >=5-10 个目标用户访谈，且 >=3 个有强痛点（行为证据）"),
    ("关卡2 需求关", "已有首批真实付费（预售/白手套/落地页）"),
    ("关卡3 单元经济关", "50 单实验跑通，收入 > 成本"),
    ("关卡4 规模化关", "100 单跑通，渠道可复制"),
]
PASS = "[PASS]"
FAIL = "[FAIL]"
WARN = "[!]"


def ask(prompt):
    """安全输入：非交互环境（EOF）友好退出；空输入视为未通过。"""
    try:
        ans = input(prompt).strip().lower()
    except EOFError:
        print("      [!] 当前环境不支持交互输入，已自动退出。")
        print("      可用非交互模式：python gate_check.py --auto y y n n")
        return None
    return ans if ans else "n"


def main():
    args = sys.argv[1:]
    auto = None
    if args and args[0] == "--auto":
        auto = [a.strip().lower() for a in args[1:5]]
    print("=== 主线关卡自检（按顺序，前一关不过则不能进入下一关）===")
    print("（对应 Zappos / Dropbox / Airbnb 的最小验证逻辑：风险最大的先验证）")
    print("")
    passed = 0
    for i, (name, standard) in enumerate(GATES, 1):
        print("[%d/4] %s" % (i, name))
        print("      通过标准: %s" % standard)
        if auto is not None:
            ans = auto[i - 1] if i - 1 < len(auto) else "n"
        else:
            ans = ask("      通过了吗? (y=通过 / n=未通过 / q=退出): ")
            if ans is None:
                break
        if ans == "q":
            break
        if ans == "y":
            passed += 1
            print("      %s 通过，进入下一关" % PASS)
            print("")
        else:
            print("      %s 未通过——教练必须拦：先补齐本关再继续。" % FAIL)
            print("      %s 跳过 = 大概率死（先验证最致命的假设）" % WARN)
            print("")
            break
    print("当前主线进度：通过 %d/4 关" % passed)
    if passed < 4:
        print("继续练对应技能的剑，补齐证据后再来。")


if __name__ == "__main__":
    main()
