import json
from pymongo import MongoClient

with open("data/products.json", encoding="utf-8") as f:
    products = json.load(f)
with open("data/customers.json", encoding="utf-8") as f:
    customers = json.load(f)
with open("data/orders.json", encoding="utf-8") as f:
    orders = json.load(f)

print(f"products: {len(products)}")
print(f"customers: {len(customers)}")
print(f"orders: {len(orders)}")

lines = sum(len(o["Sản_phẩm_mua"]) for o in orders)
print(f"order lines: {lines}")

status_count = {}
for o in orders:
    status_count[o["Trạng_thái"]] = status_count.get(o["Trạng_thái"], 0) + 1
print("status breakdown:", status_count)

client = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=3000)
print("Mongo server info:", client.server_info()["version"])
client.close()
