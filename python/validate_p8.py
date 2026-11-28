import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "database" / "sales_dashboard.db"

checks = []

def check(name, passed, detail=""):
    print(f"{'PASS' if passed else 'FAIL'}: {name}" +
          (f" - {detail}" if detail else ""))
    checks.append(passed)

con = sqlite3.connect(DB)

try:
    con.execute("PRAGMA foreign_keys = ON")

    check(
        "Duplicate sales IDs",
        con.execute("""
            SELECT COUNT(*) FROM (
                SELECT sales_id FROM fact_sales
                GROUP BY sales_id HAVING COUNT(*) > 1
            )
        """).fetchone()[0] == 0
    )

    check(
        "Duplicate return IDs",
        con.execute("""
            SELECT COUNT(*) FROM (
                SELECT return_id FROM fact_returns
                GROUP BY return_id HAVING COUNT(*) > 1
            )
        """).fetchone()[0] == 0
    )

    check(
        "Sales date-key mismatches",
        con.execute("""
            SELECT COUNT(*)
            FROM fact_sales fs
            LEFT JOIN dim_date dd ON fs.date_key = dd.date_key
            WHERE dd.date_key IS NULL
               OR fs.order_date <> dd.full_date
        """).fetchone()[0] == 0
    )

    check(
        "Return date-key mismatches",
        con.execute("""
            SELECT COUNT(*)
            FROM fact_returns fr
            LEFT JOIN dim_date dd
                ON fr.return_date_key = dd.date_key
            WHERE dd.date_key IS NULL
               OR fr.return_date <> dd.full_date
        """).fetchone()[0] == 0
    )

    check(
        "Returns exceeding sold quantity",
        con.execute("""
            SELECT COUNT(*)
            FROM (
                SELECT fs.sales_id
                FROM fact_sales fs
                JOIN fact_returns fr ON fs.sales_id = fr.sales_id
                GROUP BY fs.sales_id, fs.quantity
                HAVING SUM(fr.return_quantity) > fs.quantity
            )
        """).fetchone()[0] == 0
    )

    check(
        "Invalid sales quantities",
        con.execute("""
            SELECT COUNT(*) FROM fact_sales WHERE quantity <= 0
        """).fetchone()[0] == 0
    )

    check(
        "Invalid return quantities",
        con.execute("""
            SELECT COUNT(*) FROM fact_returns
            WHERE return_quantity <= 0
        """).fetchone()[0] == 0
    )

    fk_violations = con.execute(
        "PRAGMA foreign_key_check"
    ).fetchall()

    check("Foreign-key integrity", len(fk_violations) == 0,
          f"{len(fk_violations)} violations")

    integrity = con.execute(
        "PRAGMA integrity_check"
    ).fetchone()[0]

    check("Database integrity", integrity == "ok", integrity)

finally:
    con.close()

print("\n========== P8 VALIDATION RESULT ==========")

if all(checks):
    print("P8 VALIDATION: PASSED")
    sys.exit(0)
else:
    print(f"P8 VALIDATION: FAILED ({checks.count(False)} failed checks)")
    sys.exit(1)
