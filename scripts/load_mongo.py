"""Nạp 3 tệp JSON gốc vào MongoDB (collections: products, customers, orders)
và tạo các chỉ mục theo thiết kế mục 3.2.2."""
import json
from pymongo import MongoClient, ASCENDING

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "changagoidem"


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main():
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]

    products = load_json("data/products.json")
    customers = load_json("data/customers.json")
    orders = load_json("data/orders.json")

    db.products.drop()
    db.customers.drop()
    db.orders.drop()

    db.products.insert_many(products)
    db.customers.insert_many(customers)
    db.orders.insert_many(orders)

    db.products.create_index([("Mã_SKU", ASCENDING)], unique=True)
    db.products.create_index(
        [("Chất_liệu", ASCENDING), ("Kích_thước", ASCENDING), ("Phân_loại", ASCENDING)]
    )

    db.customers.create_index([("Mã_KH", ASCENDING)], unique=True)
    db.customers.create_index([("Phân_loại_khách", ASCENDING)])

    db.orders.create_index([("Mã_ĐH", ASCENDING)], unique=True)
    db.orders.create_index([("Mã_KH", ASCENDING)])
    db.orders.create_index([("Ngày_mua", ASCENDING)])
    db.orders.create_index([("Trạng_thái", ASCENDING)])

    print(f"products: {db.products.count_documents({})}")
    print(f"customers: {db.customers.count_documents({})}")
    print(f"orders: {db.orders.count_documents({})}")
    print("Indexes created.")
    client.close()


if __name__ == "__main__":
    main()
