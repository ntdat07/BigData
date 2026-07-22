#!/usr/bin/env python
"""Job 4 - Mapper: đếm số lần các cặp Mã_SKU được mua chung trong cùng một đơn hàng
(market basket analysis / "mua kèm").
Đầu vào: mỗi dòng là một document đơn hàng (JSON Lines).
Đầu ra: <Mã_SKU_A>|<Mã_SKU_B>\t1  (A, B sắp theo alphabet để 1 cặp chỉ có 1 khóa duy nhất)."""
import sys
import json
from itertools import combinations

sys.stdin.reconfigure(encoding="utf-8", errors="strict")
sys.stdout.reconfigure(encoding="utf-8")

for raw_line in sys.stdin:
    line = raw_line.strip()
    if not line:
        continue
    try:
        order = json.loads(line)
    except json.JSONDecodeError:
        continue

    if order.get("Trạng_thái") == "Đã hủy":
        continue

    skus = sorted(
        {
            item.get("Mã_SKU")
            for item in order.get("Sản_phẩm_mua", [])
            if item.get("Mã_SKU")
        }
    )
    if len(skus) < 2:
        continue

    for sku_a, sku_b in combinations(skus, 2):
        print(f"{sku_a}|{sku_b}\t1")
