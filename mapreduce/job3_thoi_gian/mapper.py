#!/usr/bin/env python
"""Job 3 - Mapper: thống kê sản lượng và doanh thu theo tháng mua hàng (Năm-Tháng).
Đầu vào: mỗi dòng là một document đơn hàng (JSON Lines).
Đầu ra: <Năm-Tháng>\t<Số_lượng>,<Thành_tiền>  (một dòng cho mỗi sản phẩm trong đơn)."""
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

    ngay_mua = order.get("Ngày_mua")
    if not ngay_mua or len(ngay_mua) < 7:
        continue
    nam_thang = ngay_mua[:7]  # "YYYY-MM"

    for item in order.get("Sản_phẩm_mua", []):
        so_luong = item.get("Số_lượng", 0)
        thanh_tien = item.get("Thành_tiền", 0)
        print(f"{nam_thang}\t{so_luong},{thanh_tien}")
