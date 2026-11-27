import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
CLEAN_DIR = BASE_DIR / "data" / "clean"
REPORT_DIR = BASE_DIR / "reports"

CLEAN_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

def read_csv(filename):
    path = RAW_DIR / filename
    with path.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        return reader.fieldnames, rows

def write_csv(path, fieldnames, rows):
    with path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

quality_log = []

def log_issue(issue, count, rule):
    quality_log.append({
        "issue": issue,
        "rows_affected": count,
        "rule_applied": rule
    })

# 1. Copy reference datasets without changing their contents.
customers_fields, customers = read_csv("customers.csv")
products_fields, products = read_csv("products.csv")
regions_fields, regions = read_csv("regions.csv")
returns_fields, returns = read_csv("returns.csv")

write_csv(CLEAN_DIR / "customers.csv", customers_fields, customers)
write_csv(CLEAN_DIR / "products.csv", products_fields, products)
write_csv(CLEAN_DIR / "regions.csv", regions_fields, regions)

# 2. Build a customer-to-region lookup.
customer_region = {
    row["customer_id"]: row["region_id"]
    for row in customers
    if row.get("customer_id") and row.get("region_id")
}

# 3. Read sales and remove exact duplicate rows.
sales_fields, sales = read_csv("sales.csv")

unique_sales = []
seen_rows = set()
duplicate_count = 0

for row in sales:
    row_signature = tuple(row.get(column, "") for column in sales_fields)

    if row_signature in seen_rows:
        duplicate_count += 1
        continue

    seen_rows.add(row_signature)
    unique_sales.append(row.copy())

log_issue(
    "Exact duplicate sales records",
    duplicate_count,
    "Kept the first occurrence and removed subsequent exact copies"
)

# 4. Recover missing regions and quarantine unresolved records.
recovered_region_count = 0
unresolved_region_rows = []
region_ready_sales = []

for row in unique_sales:
    if not row.get("region_id", "").strip():
        customer_id = row.get("customer_id", "")
        recovered_region = customer_region.get(customer_id)

        if recovered_region:
            row["region_id"] = recovered_region
            recovered_region_count += 1
        else:
            unresolved_region_rows.append(row)
            continue

    region_ready_sales.append(row)

log_issue(
    "Missing sales region IDs recovered",
    recovered_region_count,
    "Filled missing region IDs using the matching customer record"
)

log_issue(
    "Sales records with unresolved region IDs",
    len(unresolved_region_rows),
    "Moved unresolved records to a separate quarantine file for review"
)

write_csv(
    CLEAN_DIR / "sales_unresolved_region_quarantine.csv",
    sales_fields,
    unresolved_region_rows
)

# 5. Quarantine sales records with zero or negative quantities.
valid_sales = []
invalid_quantity_rows = []

for row in region_ready_sales:
    try:
        quantity = int(row["quantity"])
    except (ValueError, TypeError):
        quantity = 0

    if quantity <= 0:
        invalid_quantity_rows.append(row)
    else:
        valid_sales.append(row)

log_issue(
    "Sales records with invalid quantities",
    len(invalid_quantity_rows),
    "Moved zero or negative quantity records to quarantine"
)

write_csv(
    CLEAN_DIR / "sales_invalid_quantity_quarantine.csv",
    sales_fields,
    invalid_quantity_rows
)

# 6. Flag discounts above 50%; retain these sales for investigation.
high_discount_rows = []

for row in valid_sales:
    try:
        discount = float(row["discount_pct"])
    except (ValueError, TypeError):
        continue

    if discount > 0.50:
        high_discount_rows.append(row)

log_issue(
    "Sales records with discounts above 50%",
    len(high_discount_rows),
    "Flagged records for investigation and retained them in cleaned sales"
)

write_csv(
    CLEAN_DIR / "sales_high_discount_review.csv",
    sales_fields,
    high_discount_rows
)

# 7. Save the cleaned sales dataset.
write_csv(CLEAN_DIR / "sales.csv", sales_fields, valid_sales)

# 8. Keep only returns linked to sales that remain in the cleaned dataset.
clean_sales_ids = {
    row["sales_id"] for row in valid_sales
}

valid_returns = []
unmatched_returns = []

for row in returns:
    if row.get("sales_id") in clean_sales_ids:
        valid_returns.append(row)
    else:
        unmatched_returns.append(row)

write_csv(CLEAN_DIR / "returns.csv", returns_fields, valid_returns)

write_csv(
    CLEAN_DIR / "returns_unmatched_quarantine.csv",
    returns_fields,
    unmatched_returns
)

log_issue(
    "Return records without a matching cleaned sales record",
    len(unmatched_returns),
    "Moved unmatched returns to quarantine for review"
)

# 9. Save the data-quality log.
log_fields = ["issue", "rows_affected", "rule_applied"]
write_csv(REPORT_DIR / "data_quality_log.csv", log_fields, quality_log)

# 10. Print a summary.
print("\n========== DATA CLEANING SUMMARY ==========")
print(f"Raw sales records: {len(sales)}")
print(f"Exact duplicate rows removed: {duplicate_count}")
print(f"Missing regions recovered: {recovered_region_count}")
print(f"Unresolved region records quarantined: {len(unresolved_region_rows)}")
print(f"Invalid quantity records quarantined: {len(invalid_quantity_rows)}")
print(f"High discount records flagged: {len(high_discount_rows)}")
print(f"Clean sales records: {len(valid_sales)}")
print(f"Raw return records: {len(returns)}")
print(f"Clean return records: {len(valid_returns)}")
print(f"Unmatched return records quarantined: {len(unmatched_returns)}")
print("\nCleaned files saved in:", CLEAN_DIR)
print("Quality log saved in:", REPORT_DIR / "data_quality_log.csv")
print("===========================================\n")
