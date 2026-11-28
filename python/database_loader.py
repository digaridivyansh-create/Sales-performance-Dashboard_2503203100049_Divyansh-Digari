import csv
import sqlite3
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "clean"
DB_PATH = ROOT / "database" / "sales_dashboard.db"

EXPECTED_COUNTS = {
    "customers": 500,
    "products": 60,
    "regions": 5,
    "sales": 2994,
    "returns": 300,
}


def read_csv(filename):
    path = DATA_DIR / filename
    with path.open("r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def parse_date(value):
    return datetime.strptime(value.strip(), "%Y-%m-%d").date()


def date_key(value):
    return int(parse_date(value).strftime("%Y%m%d"))


def date_dimension_row(value):
    d = parse_date(value)
    return (
        int(d.strftime("%Y%m%d")),
        d.isoformat(),
        d.year,
        (d.month - 1) // 3 + 1,
        d.month,
        d.strftime("%B"),
        d.day,
        d.strftime("%A"),
    )


def main():
    customers = read_csv("customers.csv")
    products = read_csv("products.csv")
    regions = read_csv("regions.csv")
    sales = read_csv("sales.csv")
    returns = read_csv("returns.csv")

    actual_counts = {
        "customers": len(customers),
        "products": len(products),
        "regions": len(regions),
        "sales": len(sales),
        "returns": len(returns),
    }

    print("SOURCE CSV ROW COUNTS")
    for name, count in actual_counts.items():
        print(f"{name}: {count}")

    if actual_counts != EXPECTED_COUNTS:
        raise ValueError(
            f"CSV row counts do not match expected values: {actual_counts}"
        )

    # Build a date dimension from both order dates and return dates.
    all_dates = set()

    for row in sales:
        all_dates.add(row["order_date"].strip())

    for row in returns:
        all_dates.add(row["return_date"].strip())

    date_rows = [
        date_dimension_row(value)
        for value in sorted(all_dates)
    ]

    con = sqlite3.connect(DB_PATH)

    try:
        con.execute("PRAGMA foreign_keys = ON")

        if con.execute("PRAGMA foreign_keys").fetchone()[0] != 1:
            raise RuntimeError("SQLite foreign-key enforcement is disabled.")

        con.execute("BEGIN")

        # Clear existing rows in dependency order.
        con.execute("DELETE FROM fact_returns")
        con.execute("DELETE FROM fact_sales")
        con.execute("DELETE FROM dim_date")
        con.execute("DELETE FROM dim_customers")
        con.execute("DELETE FROM dim_products")
        con.execute("DELETE FROM dim_regions")

        # Load regions first because customers and sales reference them.
        con.executemany(
            """
            INSERT INTO dim_regions
            (region_id, region_name, region_manager)
            VALUES (?, ?, ?)
            """,
            [
                (
                    r["region_id"],
                    r["region_name"],
                    r["region_manager"] or None,
                )
                for r in regions
            ],
        )

        con.executemany(
            """
            INSERT INTO dim_customers
            (customer_id, customer_name, segment, city, state,
             region_id, signup_date)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    r["customer_id"],
                    r["customer_name"],
                    r["segment"],
                    r["city"] or None,
                    r["state"] or None,
                    r["region_id"] or None,
                    r["signup_date"] or None,
                )
                for r in customers
            ],
        )

        con.executemany(
            """
            INSERT INTO dim_products
            (product_id, product_name, category, subcategory,
             unit_cost, list_price)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    r["product_id"],
                    r["product_name"],
                    r["category"],
                    r["subcategory"] or None,
                    float(r["unit_cost"]),
                    float(r["list_price"]),
                )
                for r in products
            ],
        )

        con.executemany(
            """
            INSERT INTO dim_date
            (date_key, full_date, year, quarter, month,
             month_name, day, day_name)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            date_rows,
        )

        con.executemany(
            """
            INSERT INTO fact_sales
            (sales_id, order_id, order_date, date_key, customer_id,
             product_id, region_id, quantity, unit_price,
             discount_pct, payment_method)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    r["sales_id"],
                    r["order_id"],
                    r["order_date"],
                    date_key(r["order_date"]),
                    r["customer_id"],
                    r["product_id"],
                    r["region_id"],
                    int(r["quantity"]),
                    float(r["unit_price"]),
                    float(r["discount_pct"]),
                    r["payment_method"] or None,
                )
                for r in sales
            ],
        )

        con.executemany(
            """
            INSERT INTO fact_returns
            (return_id, sales_id, return_date, return_date_key,
             return_quantity, return_reason, refund_amount)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    r["return_id"],
                    r["sales_id"],
                    r["return_date"],
                    date_key(r["return_date"]),
                    int(r["return_quantity"]),
                    r["return_reason"] or None,
                    float(r["refund_amount"]),
                )
                for r in returns
            ],
        )

        # Validate loaded row counts before committing.
        expected_tables = {
            "dim_regions": 5,
            "dim_customers": 500,
            "dim_products": 60,
            "fact_sales": 2994,
            "fact_returns": 300,
            "dim_date": len(date_rows),
        }

        print("\nDATABASE ROW COUNTS")
        for table, expected in expected_tables.items():
            actual = con.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()[0]
            print(f"{table}: {actual} (expected {expected})")
            if actual != expected:
                raise ValueError(
                    f"Row count mismatch in {table}: {actual} != {expected}"
                )

        violations = con.execute("PRAGMA foreign_key_check").fetchall()
        if violations:
            raise ValueError(f"Foreign-key violations found: {violations}")

        integrity = con.execute("PRAGMA integrity_check").fetchone()[0]
        if integrity != "ok":
            raise ValueError(f"Database integrity check failed: {integrity}")

        con.commit()

        print("\nForeign-key check: passed")
        print("Database integrity check:", integrity)
        print("P8 DATA LOADING COMPLETED SUCCESSFULLY")

    except Exception:
        con.rollback()
        raise

    finally:
        con.close()


if __name__ == "__main__":
    main()
