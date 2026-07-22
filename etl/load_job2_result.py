"""Nạp kết quả Job 2 (part-r-* trên HDFS, đã tải về local) vào collection analytics_attribute.
Dòng vào có dạng: <Chất_liệu>|<Phân_loại>\t<Tổng_số_lượng>,<Tổng_doanh_thu>"""
import sys
from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "changagoidem"


def main(local_result_dir):
    import glob
    import os

    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    db.analytics_attribute.drop()

    docs = []
    for path in glob.glob(os.path.join(local_result_dir, "part-*")):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                key, value = line.split("\t", 1)
                chat_lieu, phan_loai = key.split("|", 1)
                qty_str, revenue_str = value.split(",", 1)
                docs.append(
                    {
                        "Chất_liệu": chat_lieu,
                        "Phân_loại": phan_loai,
                        "Tổng_số_lượng": int(qty_str),
                        "Tổng_doanh_thu": int(revenue_str),
                    }
                )

    if docs:
        db.analytics_attribute.insert_many(docs)
    print(f"Loaded {len(docs)} attribute records into analytics_attribute")
    client.close()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python load_job2_result.py <local_result_dir>")
        sys.exit(1)
    main(sys.argv[1])
