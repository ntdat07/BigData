#!/usr/bin/env python
"""Job 1 - Mapper: thống kê sản lượng và doanh thu theo mã SKU.
Đầu vào: mỗi dòng là một document đơn hàng (JSON Lines).
Đầu ra: <Mã_SKU>\t<Số_lượng>,<Thành_tiền>  (một dòng cho mỗi sản phẩm trong đơn)."""
import sys
import json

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

    for item in order.get("Sản_phẩm_mua", []):
        sku = item.get("Mã_SKU")
        so_luong = item.get("Số_lượng", 0)
        thanh_tien = item.get("Thành_tiền", 0)
        if sku is None:
            continue
        print(f"{sku}\t{so_luong},{thanh_tien}")
