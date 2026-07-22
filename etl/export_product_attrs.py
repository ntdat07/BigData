"""Kết xuất Mã_SKU, Chất_liệu, Phân_loại từ MongoDB ra TSV để Job 2 map-side join.
Tệp này được phân phối tới các mapper qua -files và nạp vào bộ nhớ."""
from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "changagoidem"
OUTPUT_PATH = "data/sku_attrs.tsv"


def main():
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]

    count = 0
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        for p in db.products.find({}, {"_id": 0, "Mã_SKU": 1, "Chất_liệu": 1, "Phân_loại": 1}):
            f.write(f"{p['Mã_SKU']}\t{p['Chất_liệu']}\t{p['Phân_loại']}\n")
            count += 1

    print(f"Wrote {count} SKU attribute rows to {OUTPUT_PATH}")
    client.close()


if __name__ == "__main__":
    main()
