#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
把分片 CSV (.partNN.csv) 还原为完整按天 CSV（去重中间多余表头）。
用法:
  python reassemble.py 20200718
  python reassemble.py 20200817
"""
import os, glob, sys

def reassemble(prefix):
    parts = sorted(glob.glob(prefix + ".part[0-9][0-9].csv"))
    if not parts:
        print(f"未找到分片: {prefix}.partNN.csv")
        return
    out = prefix + ".csv"
    with open(out, "w", encoding="utf-8") as o:
        for i, p in enumerate(parts):
            with open(p, encoding="utf-8", errors="replace") as f:
                lines = f.readlines()
            o.writelines(lines if i == 0 else lines[1:])
            print(f"  + {p} ({len(lines)- (0 if i==0 else 1)} 数据行)")
    print(f"已重组 -> {out}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python reassemble.py <日期前缀，如 20200718>")
        sys.exit(1)
    reassemble(sys.argv[1])
