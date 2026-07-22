#!/usr/bin/env python
"""Job 5 - Mapper: thống kê số đơn hàng và tổng doanh thu theo từng khách hàng.
Đầu vào: mỗi dòng là một document đơn hàng (JSON Lines).
Đầu ra: <Mã_KH>\t1,<Tổng_tiền>  (một dòng cho mỗi đơn hàng)."""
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

    ma_kh = order.get("Mã_KH")
    tong_tien = order.get("Tổng_tiền", 0)
    if ma_kh is None:
        continue

    print(f"{ma_kh}\t1,{tong_tien}")
