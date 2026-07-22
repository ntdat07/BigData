"""Kết xuất collection orders từ MongoDB ra tệp JSON Lines để đưa lên HDFS.
Mỗi đơn hàng chiếm trọn một dòng, vì TextInputFormat của Hadoop đọc theo dòng."""
import json
from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "changagoidem"
OUTPUT_PATH = "data/orders.jsonl"


def main():
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]

    count = 0
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        for order in db.orders.find({}, {"_id": 0}):
            f.write(json.dumps(order, ensure_ascii=False))
            f.write("\n")
            count += 1

    print(f"Wrote {count} orders to {OUTPUT_PATH}")
    client.close()


if __name__ == "__main__":
    main()
