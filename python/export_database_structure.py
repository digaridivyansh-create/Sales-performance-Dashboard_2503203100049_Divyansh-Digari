import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "database" / "sales_dashboard.db"
OUTPUT = ROOT / "sql" / "database_structure.md"

con = sqlite3.connect(DB_PATH)

lines = [
    "# Sales Performance Dashboard - Database Structure",
    "",
    "Database: SQLite",
    "",
    "This document is generated from the SQLite database.",
    "Primary-key columns are identified separately because SQLite PRAGMA",
    "metadata may report notnull = 0 for primary-key declarations.",
    ""
]

tables = con.execute("""
    SELECT name FROM sqlite_master
    WHERE type = 'table'
      AND name NOT LIKE 'sqlite_%'
    ORDER BY name
""").fetchall()

for (table,) in tables:
    lines.extend([
        f"## Table: {table}",
        "",
        "| Column | Data Type | Primary Key | Not Null |",
        "|---|---|---|---|"
    ])

    columns = con.execute(
        f'PRAGMA table_info("{table}")'
    ).fetchall()

    for col in columns:
        name, data_type, not_null, primary_key = col[1], col[2], col[3], col[5]

        pk_text = "Yes" if primary_key else "No"
        if primary_key:
            not_null_text = "Yes (primary key)"
        else:
            not_null_text = "Yes" if not_null else "No"

        lines.append(
            f"| {name} | {data_type} | {pk_text} | {not_null_text} |"
        )

    lines.extend(["", "### Foreign Keys", ""])

    foreign_keys = con.execute(
        f'PRAGMA foreign_key_list("{table}")'
    ).fetchall()

    if foreign_keys:
        for fk in foreign_keys:
            lines.append(
                f"- `{fk[3]}` references `{fk[2]}.{fk[4]}`"
            )
    else:
        lines.append("No foreign keys.")

    lines.extend(["", "### Indexes", ""])

    indexes = con.execute(
        f'PRAGMA index_list("{table}")'
    ).fetchall()

    custom_indexes = [
        idx[1] for idx in indexes
        if not idx[1].startswith("sqlite_autoindex")
    ]

    if custom_indexes:
        for index_name in custom_indexes:
            lines.append(f"- `{index_name}`")
    else:
        lines.append("No custom indexes.")

    lines.append("")

con.close()

OUTPUT.write_text("\n".join(lines), encoding="utf-8")
print("Database structure exported:", OUTPUT)
