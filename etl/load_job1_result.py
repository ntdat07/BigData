"""Nạp kết quả Job 1 (part-r-* trên HDFS, đã tải về local) vào collection analytics_sku.
Dòng vào có dạng: <Mã_SKU>\t<Tổng_số_lượng>,<Tổng_doanh_thu>"""
import sys
from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "changagoidem"


def main(local_result_dir):
    import glob
    import os

    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    db.analytics_sku.drop()

    docs = []
    for path in glob.glob(os.path.join(local_result_dir, "part-*")):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                sku, value = line.split("\t", 1)
                qty_str, revenue_str = value.split(",", 1)
                docs.append(
                    {
                        "Mã_SKU": sku,
                        "Tổng_số_lượng": int(qty_str),
                        "Tổng_doanh_thu": int(revenue_str),
                    }
                )

    if docs:
        db.analytics_sku.insert_many(docs)
    print(f"Loaded {len(docs)} SKU records into analytics_sku")
    client.close()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python load_job1_result.py <local_result_dir>")
        sys.exit(1)
    main(sys.argv[1])
