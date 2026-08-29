#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
铸剑复利银行 · 复利计算器（纯本地计算，无网络、无第三方依赖）
用法:
    python scripts/bank.py                 # 默认: 本金0, 每天存10, 30天, 日息1%
    python scripts/bank.py 100 20 60 0.01  # 本金100, 每天存20, 60天, 日息1%
对应: extensions/铸剑复利银行.md（每天存入 + 日息1%复利）
"""
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def run(principal, daily_deposit, days, rate):
    balance = principal
    print("=== 铸剑复利银行 · 复利计算 ===")
    print("本金 %.2f | 每天存入 %.2f | %d 天 | 日息 %.1f%%" % (principal, daily_deposit, days, rate * 100))
    print("-" * 46)
    for d in range(1, days + 1):
        balance += daily_deposit          # 存入今日收益
        interest = balance * rate         # 按日加息（复利）
        balance += interest
        if d <= 7 or d % 10 == 0 or d == days:
            print("第%3d天  存入+%6.2f  利息+%6.2f  结余 %8.2f" % (d, daily_deposit, interest, balance))
    print("-" * 46)
    print("结余: %.2f（每天存一点，日日加息，百炼成钢）" % balance)
    return balance


if __name__ == "__main__":
    principal = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
    daily_deposit = float(sys.argv[2]) if len(sys.argv) > 2 else 10.0
    days = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    rate = float(sys.argv[4]) if len(sys.argv) > 4 else 0.01
    run(principal, daily_deposit, days, rate)
