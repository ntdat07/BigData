#!/usr/bin/env python
"""Job 2 - Mapper: thống kê sản lượng và doanh thu theo Chất_liệu + Phân_loại.
Đầu vào: mỗi dòng là một document đơn hàng (JSON Lines).
Tệp phụ trợ sku_attrs.tsv (localized cùng mapper qua -files) ánh xạ
Mã_SKU -> Chất_liệu, Phân_loại để join (map-side join).
Đầu ra: <Chất_liệu>|<Phân_loại>\t<Số_lượng>,<Thành_tiền>  (một dòng cho mỗi sản phẩm trong đơn)."""
import sys
import json

sys.stdin.reconfigure(encoding="utf-8", errors="strict")
sys.stdout.reconfigure(encoding="utf-8")


def load_sku_attrs(path="sku_attrs.tsv"):
    attrs = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            sku, chat_lieu, phan_loai = line.split("\t")
            attrs[sku] = f"{chat_lieu}|{phan_loai}"
    return attrs


SKU_ATTRS = load_sku_attrs()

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
        key = SKU_ATTRS.get(sku)
        if key is None:
            continue
        print(f"{key}\t{so_luong},{thanh_tien}")
