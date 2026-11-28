import csv
import sqlite3
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
database_path = project_root / "database" / "sales_dashboard.db"
sql_path = project_root / "sql" / "queries.sql"
output_dir = project_root / "reports" / "sql_results"

output_dir.mkdir(parents=True, exist_ok=True)

sql_text = sql_path.read_text(encoding="utf-8-sig")
statements = [s.strip() for s in sql_text.split(";") if s.strip()]

con = sqlite3.connect(database_path)
exported = 0

try:
    for statement in statements:
        cursor = con.execute(statement)

        if cursor.description is None:
            continue

        exported += 1
        headers = [column[0] for column in cursor.description]
        rows = cursor.fetchall()

        output_file = output_dir / f"query_{exported:02d}_results.csv"

        with output_file.open("w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow(headers)
            writer.writerows(rows)

        print(f"Exported: {output_file.name} ({len(rows)} rows)")

finally:
    con.close()

print(f"\nExport completed: {exported} query result files created.")
