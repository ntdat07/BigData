#!/usr/bin/env python
"""Job 1 - Reducer: cộng dồn sản lượng và doanh thu theo mã SKU.
Dùng lại nguyên trạng làm Combiner (phép cộng có tính kết hợp và giao hoán).
Đầu vào: <Mã_SKU>\t<Số_lượng>,<Thành_tiền> đã được sort theo khóa.
Đầu ra: <Mã_SKU>\t<Tổng_số_lượng>,<Tổng_doanh_thu>"""
import sys

sys.stdin.reconfigure(encoding="utf-8", errors="strict")
sys.stdout.reconfigure(encoding="utf-8")

current_sku = None
total_qty = 0
total_revenue = 0


def emit(sku, qty, revenue):
    print(f"{sku}\t{qty},{revenue}")


for raw_line in sys.stdin:
    line = raw_line.strip()
    if not line:
        continue
    try:
        sku, value = line.split("\t", 1)
        so_luong_str, thanh_tien_str = value.split(",", 1)
        so_luong = int(so_luong_str)
        thanh_tien = int(float(thanh_tien_str))
    except ValueError:
        continue

    if current_sku == sku:
        total_qty += so_luong
        total_revenue += thanh_tien
    else:
        if current_sku is not None:
            emit(current_sku, total_qty, total_revenue)
        current_sku = sku
        total_qty = so_luong
        total_revenue = thanh_tien

if current_sku is not None:
    emit(current_sku, total_qty, total_revenue)
