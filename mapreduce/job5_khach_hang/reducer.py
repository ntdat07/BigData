#!/usr/bin/env python
"""Job 5 - Reducer: cộng dồn số đơn hàng và tổng doanh thu theo Mã_KH.
Dùng lại nguyên trạng làm Combiner (phép cộng có tính kết hợp và giao hoán).
Đầu vào: <Mã_KH>\t<Số_đơn>,<Doanh_thu> đã được sort theo khóa.
Đầu ra: <Mã_KH>\t<Tổng_số_đơn>,<Tổng_doanh_thu>"""
import sys

sys.stdin.reconfigure(encoding="utf-8", errors="strict")
sys.stdout.reconfigure(encoding="utf-8")

current_key = None
total_don = 0
total_revenue = 0


def emit(key, so_don, revenue):
    print(f"{key}\t{so_don},{revenue}")


for raw_line in sys.stdin:
    line = raw_line.strip()
    if not line:
        continue
    try:
        key, value = line.split("\t", 1)
        so_don_str, revenue_str = value.split(",", 1)
        so_don = int(so_don_str)
        revenue = int(float(revenue_str))
    except ValueError:
        continue

    if current_key == key:
        total_don += so_don
        total_revenue += revenue
    else:
        if current_key is not None:
            emit(current_key, total_don, total_revenue)
        current_key = key
        total_don = so_don
        total_revenue = revenue

if current_key is not None:
    emit(current_key, total_don, total_revenue)
