"""Nạp kết quả Job 5 (part-r-* trên HDFS, đã tải về local) vào collection analytics_khach_hang.
Dòng vào có dạng: <Mã_KH>\t<Số_đơn>,<Tổng_doanh_thu>"""
import sys
from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "changagoidem"


def main(local_result_dir):
    import glob
    import os

    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    db.analytics_khach_hang.drop()

    docs = []
    for path in glob.glob(os.path.join(local_result_dir, "part-*")):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                ma_kh, value = line.split("\t", 1)
                so_don_str, revenue_str = value.split(",", 1)
                docs.append(
                    {
                        "Mã_KH": ma_kh,
                        "Số_đơn": int(so_don_str),
                        "Tổng_doanh_thu": int(revenue_str),
                    }
                )

    if docs:
        db.analytics_khach_hang.insert_many(docs)
    print(f"Loaded {len(docs)} customer records into analytics_khach_hang")
    client.close()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python load_job5_result.py <local_result_dir>")
        sys.exit(1)
    main(sys.argv[1])
