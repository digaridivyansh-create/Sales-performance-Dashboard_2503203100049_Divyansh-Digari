import sqlite3
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
schema_file = project_root / "sql" / "schema.sql"
database_file = project_root / "database" / "sales_dashboard.db"

connection = sqlite3.connect(database_file)

try:
    connection.execute("PRAGMA foreign_keys = ON")

    schema = schema_file.read_text(encoding="utf-8-sig")
    connection.executescript(schema)

    tables = connection.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
        ORDER BY name
    """).fetchall()

    print("Database created successfully!")
    print("Database location:", database_file)
    print("\nTables created:")

    for table in tables:
        print("-", table[0])

    print("\nForeign key enforcement:",
          connection.execute("PRAGMA foreign_keys").fetchone()[0])

finally:
    connection.close()
