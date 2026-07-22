#!/usr/bin/env python
"""Job 4 - Reducer: cộng dồn số lần mua chung cho mỗi cặp Mã_SKU.
Dùng lại nguyên trạng làm Combiner (phép cộng có tính kết hợp và giao hoán).
Đầu vào: <SKU_A>|<SKU_B>\t1 đã được sort theo khóa.
Đầu ra: <SKU_A>|<SKU_B>\t<Tổng_số_lần_mua_chung>"""
import sys

sys.stdin.reconfigure(encoding="utf-8", errors="strict")
sys.stdout.reconfigure(encoding="utf-8")

current_key = None
total_count = 0


def emit(key, count):
    print(f"{key}\t{count}")


for raw_line in sys.stdin:
    line = raw_line.strip()
    if not line:
        continue
    try:
        key, value = line.split("\t", 1)
        count = int(value)
    except ValueError:
        continue

    if current_key == key:
        total_count += count
    else:
        if current_key is not None:
            emit(current_key, total_count)
        current_key = key
        total_count = count

if current_key is not None:
    emit(current_key, total_count)
