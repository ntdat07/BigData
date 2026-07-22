"""Nạp kết quả Job 4 (part-r-* trên HDFS, đã tải về local) vào collection analytics_mua_kem.
Dòng vào có dạng: <Mã_SKU_A>|<Mã_SKU_B>\t<Số_lần_mua_chung>"""
import sys
from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "changagoidem"


def main(local_result_dir):
    import glob
    import os

    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    db.analytics_mua_kem.drop()

    docs = []
    for path in glob.glob(os.path.join(local_result_dir, "part-*")):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                key, value = line.split("\t", 1)
                sku_a, sku_b = key.split("|", 1)
                docs.append(
                    {
                        "Mã_SKU_A": sku_a,
                        "Mã_SKU_B": sku_b,
                        "Số_lần_mua_chung": int(value),
                    }
                )

    if docs:
        db.analytics_mua_kem.insert_many(docs)
    print(f"Loaded {len(docs)} SKU pair records into analytics_mua_kem")
    client.close()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python load_job4_result.py <local_result_dir>")
        sys.exit(1)
    main(sys.argv[1])
