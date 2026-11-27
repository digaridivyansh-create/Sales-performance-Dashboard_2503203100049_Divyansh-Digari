import csv
import random
from datetime import date, timedelta
from pathlib import Path

SEED = 42
rng = random.Random(SEED)

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

def write_csv(filename, rows, columns):
    path = RAW / filename
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Created {filename}: {len(rows)} records")

def random_date(start, end):
    days = (end - start).days
    return start + timedelta(days=rng.randint(0, days))

# REGIONS
regions = [
    {"region_id": "R01", "region_name": "North", "region_manager": "Aarav Sharma"},
    {"region_id": "R02", "region_name": "South", "region_manager": "Diya Reddy"},
    {"region_id": "R03", "region_name": "East", "region_manager": "Ishaan Das"},
    {"region_id": "R04", "region_name": "West", "region_manager": "Meera Patel"},
    {"region_id": "R05", "region_name": "Central", "region_manager": "Kabir Verma"},
]
write_csv("regions.csv", regions,
          ["region_id", "region_name", "region_manager"])

# INDIAN STATE AND CITY MAPPING
locations = {
    "R01": [
        ("Delhi", "Delhi"), ("Jaipur", "Rajasthan"),
        ("Lucknow", "Uttar Pradesh"), ("Chandigarh", "Punjab")
    ],
    "R02": [
        ("Chennai", "Tamil Nadu"), ("Bengaluru", "Karnataka"),
        ("Hyderabad", "Telangana"), ("Kochi", "Kerala")
    ],
    "R03": [
        ("Kolkata", "West Bengal"), ("Guwahati", "Assam"),
        ("Bhubaneswar", "Odisha"), ("Patna", "Bihar")
    ],
    "R04": [
        ("Mumbai", "Maharashtra"), ("Pune", "Maharashtra"),
        ("Ahmedabad", "Gujarat"), ("Surat", "Gujarat")
    ],
    "R05": [
        ("Bhopal", "Madhya Pradesh"), ("Indore", "Madhya Pradesh"),
        ("Raipur", "Chhattisgarh"), ("Nagpur", "Maharashtra")
    ],
}

first_names = [
    "Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun",
    "Diya", "Ananya", "Isha", "Meera", "Saanvi",
    "Rohan", "Kabir", "Ishita", "Neha", "Rahul"
]
last_names = [
    "Sharma", "Verma", "Patel", "Singh", "Gupta",
    "Reddy", "Kumar", "Mehta", "Das", "Joshi",
    "Nair", "Rao", "Malhotra", "Iyer", "Chopra"
]

customers = []
for i in range(1, 501):
    region_id = rng.choice([r["region_id"] for r in regions])
    city, state = rng.choice(locations[region_id])
    customers.append({
        "customer_id": f"CUST{i:04d}",
        "customer_name": f"{rng.choice(first_names)} {rng.choice(last_names)}",
        "segment": rng.choice(["Consumer", "Corporate", "Small Business"]),
        "city": city,
        "state": state,
        "region_id": region_id,
        "signup_date": random_date(date(2022, 1, 1), date(2025, 12, 31)).isoformat()
    })

write_csv("customers.csv", customers, [
    "customer_id", "customer_name", "segment", "city",
    "state", "region_id", "signup_date"
])

# PRODUCTS
catalog = {
    "Electronics": ["Mobiles", "Laptops", "Accessories"],
    "Furniture": ["Chairs", "Tables", "Storage"],
    "Clothing": ["Men", "Women", "Kids"],
    "Home & Kitchen": ["Cookware", "Appliances", "Decor"],
    "Office Supplies": ["Stationery", "Printers", "Office Tools"],
}

products = []
for i in range(1, 61):
    category = list(catalog.keys())[(i - 1) % len(catalog)]
    subcategory = rng.choice(catalog[category])
    cost = round(rng.uniform(150, 25000), 2)
    list_price = round(cost * rng.uniform(1.2, 2.0), 2)
    products.append({
        "product_id": f"PROD{i:03d}",
        "product_name": f"{subcategory} Product {i:02d}",
        "category": category,
        "subcategory": subcategory,
        "unit_cost": cost,
        "list_price": list_price
    })

write_csv("products.csv", products, [
    "product_id", "product_name", "category",
    "subcategory", "unit_cost", "list_price"
])

# SALES: 3,000 original sales lines
sales = []
valid_sales_for_returns = []
start_date = date(2024, 1, 1)
end_date = date(2025, 12, 31)

for i in range(1, 3001):
    customer = rng.choice(customers)
    product = rng.choice(products)
    quantity = rng.randint(1, 8)
    discount = round(rng.choice([0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30]), 2)
    unit_price = round(product["list_price"] * rng.uniform(0.95, 1.05), 2)

    row = {
        "sales_id": f"SALE{i:05d}",
        "order_id": f"ORD{rng.randint(1, 1800):05d}",
        "order_date": random_date(start_date, end_date).isoformat(),
        "customer_id": customer["customer_id"],
        "product_id": product["product_id"],
        "region_id": customer["region_id"],
        "quantity": quantity,
        "unit_price": unit_price,
        "discount_pct": discount,
        "payment_method": rng.choice(
            ["UPI", "Credit Card", "Debit Card", "Cash", "Net Banking"]
        )
    }
    sales.append(row)

    if quantity > 0:
        valid_sales_for_returns.append(row)

# Introduce 6 invalid quantities
invalid_quantity_indexes = [100, 508, 998, 1499, 2199, 2749]
invalid_quantities = [0, -1, -2, 0, -3, -1]
for index, bad_quantity in zip(invalid_quantity_indexes, invalid_quantities):
    sales[index]["quantity"] = bad_quantity

# Introduce 8 discounts greater than 50%
high_discount_indexes = [150, 450, 750, 1050, 1350, 1650, 2050, 2450]
for index in high_discount_indexes:
    sales[index]["discount_pct"] = round(rng.uniform(0.55, 0.80), 2)

# Introduce 10 missing region IDs
missing_region_indexes = [50, 250, 550, 850, 1150, 1450, 1750, 2050, 2350, 2650]
for index in missing_region_indexes:
    sales[index]["region_id"] = ""

# Add 8 exact duplicate sales rows
sales.extend([dict(sales[i]) for i in range(8)])

write_csv("sales.csv", sales, [
    "sales_id", "order_id", "order_date", "customer_id",
    "product_id", "region_id", "quantity", "unit_price",
    "discount_pct", "payment_method"
])

# RETURNS: 300 return records linked to valid original sales lines
eligible_sales = [
    row for row in valid_sales_for_returns
    if int(row["quantity"]) > 0
]
selected_sales = rng.sample(eligible_sales, 300)

return_reasons = [
    "Damaged Product", "Wrong Item", "Customer Changed Mind",
    "Late Delivery", "Product Not as Described"
]

returns = []
for i, sale in enumerate(selected_sales, start=1):
    order_date = date.fromisoformat(sale["order_date"])
    return_date = order_date + timedelta(days=rng.randint(1, 30))
    return_quantity = rng.randint(1, int(sale["quantity"]))
    refund = (
        float(sale["unit_price"])
        * return_quantity
        * (1 - float(sale["discount_pct"]))
    )
    returns.append({
        "return_id": f"RET{i:04d}",
        "sales_id": sale["sales_id"],
        "return_date": return_date.isoformat(),
        "return_quantity": return_quantity,
        "return_reason": rng.choice(return_reasons),
        "refund_amount": round(refund, 2)
    })

write_csv("returns.csv", returns, [
    "return_id", "sales_id", "return_date",
    "return_quantity", "return_reason", "refund_amount"
])

print("\nDATA GENERATION COMPLETE")
print(f"Random seed: {SEED}")
print(f"Raw data folder: {RAW}")
print("Expected quality issues:")
print("- 8 duplicate sales rows")
print("- 10 missing sales region IDs")
print("- 6 invalid sales quantities")
print("- 8 discounts above 50%")
