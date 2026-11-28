import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "database" / "sales_dashboard.db"

EXPECTED_TABLES = {
    "dim_customers",
    "dim_products",
    "dim_regions",
    "dim_date",
    "fact_sales",
    "fact_returns",
}

EXPECTED_PRIMARY_KEYS = {
    "dim_customers": ["customer_id"],
    "dim_products": ["product_id"],
    "dim_regions": ["region_id"],
    "dim_date": ["date_key"],
    "fact_sales": ["sales_id"],
    "fact_returns": ["return_id"],
}

EXPECTED_FOREIGN_KEYS = 7

EXPECTED_INDEXES = {
    "idx_sales_customer",
    "idx_sales_product",
    "idx_sales_region",
    "idx_sales_date",
    "idx_returns_sales",
    "idx_returns_date",
}

def check(label, passed, details=""):
    status = "PASS" if passed else "FAIL"
    print(f"{status}: {label}" + (f" - {details}" if details else ""))
    return passed

if not DB_PATH.exists():
    print(f"FAIL: Database file not found: {DB_PATH}")
    sys.exit(1)

con = sqlite3.connect(DB_PATH)
con.execute("PRAGMA foreign_keys = ON")

results = []

try:
    print("========== P7 DATABASE VALIDATION ==========")

    tables = {
        row[0]
        for row in con.execute("""
            SELECT name FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
        """)
    }

    results.append(check(
        "Expected database tables",
        tables == EXPECTED_TABLES,
        f"Found {len(tables)} of {len(EXPECTED_TABLES)} expected tables"
    ))

    print("\nPRIMARY KEY CHECKS")
    for table, expected in EXPECTED_PRIMARY_KEYS.items():
        if table not in tables:
            results.append(check(f"{table} primary key", False, "Table missing"))
            continue

        columns = con.execute(f'PRAGMA table_info("{table}")').fetchall()
        actual = [row[1] for row in columns if row[5] > 0]
        results.append(check(
            f"{table} primary key",
            actual == expected,
            f"Found {actual}"
        ))

    print("\nFOREIGN KEY CHECKS")
    fk_count = 0
    for table in sorted(tables):
        foreign_keys = con.execute(
            f'PRAGMA foreign_key_list("{table}")'
        ).fetchall()
        fk_count += len(foreign_keys)
        for fk in foreign_keys:
            print(f"  {table}.{fk[3]} -> {fk[2]}.{fk[4]}")

    results.append(check(
        "Foreign-key relationship count",
        fk_count == EXPECTED_FOREIGN_KEYS,
        f"Found {fk_count}; expected {EXPECTED_FOREIGN_KEYS}"
    ))

    fk_violations = con.execute("PRAGMA foreign_key_check").fetchall()
    results.append(check(
        "Foreign-key integrity",
        len(fk_violations) == 0,
        f"{len(fk_violations)} violations"
    ))

    print("\nINDEX CHECKS")
    actual_indexes = set()
    for table in sorted(tables):
        indexes = con.execute(
            f'PRAGMA index_list("{table}")'
        ).fetchall()
        for index in indexes:
            name = index[1]
            if not name.startswith("sqlite_autoindex"):
                actual_indexes.add(name)
                print(f"  {table}: {name}")

    results.append(check(
        "Custom indexes",
        actual_indexes == EXPECTED_INDEXES,
        f"Found {len(actual_indexes)} of {len(EXPECTED_INDEXES)} expected indexes"
    ))

    print("\nDATABASE INTEGRITY")
    integrity = con.execute("PRAGMA integrity_check").fetchone()[0]
    results.append(check(
        "SQLite integrity check",
        integrity == "ok",
        integrity
    ))

    print("\nFOREIGN KEY ENFORCEMENT")
    enforcement = con.execute("PRAGMA foreign_keys").fetchone()[0]
    results.append(check(
        "Foreign keys enabled for validation connection",
        enforcement == 1,
        f"PRAGMA foreign_keys = {enforcement}"
    ))

finally:
    con.close()

print("\n========== FINAL RESULT ==========")
if all(results):
    print("P7 VALIDATION PASSED")
    sys.exit(0)
else:
    print(f"P7 VALIDATION FAILED: {results.count(False)} check(s) need attention")
    sys.exit(1)
