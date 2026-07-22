"""Nạp kết quả Job 3 (part-r-* trên HDFS, đã tải về local) vào collection analytics_thoi_gian.
Dòng vào có dạng: <Năm-Tháng>\t<Tổng_số_lượng>,<Tổng_doanh_thu>"""
import sys
from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "changagoidem"


def main(local_result_dir):
    import glob
    import os

    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    db.analytics_thoi_gian.drop()

    docs = []
    for path in glob.glob(os.path.join(local_result_dir, "part-*")):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                nam_thang, value = line.split("\t", 1)
                qty_str, revenue_str = value.split(",", 1)
                nam_str, thang_str = nam_thang.split("-", 1)
                docs.append(
                    {
                        "Năm_Tháng": nam_thang,
                        "Năm": int(nam_str),
                        "Tháng": int(thang_str),
                        "Tổng_số_lượng": int(qty_str),
                        "Tổng_doanh_thu": int(revenue_str),
                    }
                )

    if docs:
        db.analytics_thoi_gian.insert_many(docs)
    print(f"Loaded {len(docs)} time-based records into analytics_thoi_gian")
    client.close()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python load_job3_result.py <local_result_dir>")
        sys.exit(1)
    main(sys.argv[1])
