# backend/services/db_service.py

import sqlite3

def save_to_db(data):
    conn = sqlite3.connect("data/reports.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tests (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        test_name TEXT,
        value TEXT,
        unit TEXT,
        reference_range TEXT,
        status TEXT
    )
    """)

    for test in data["tests"]:
        cursor.execute("""
        INSERT INTO tests (test_name, value, unit, reference_range, status)
        VALUES (?, ?, ?, ?, ?)
        """, (
            test.get("test_name"),
            str(test.get("value")),
            test.get("unit"),
            test.get("reference_range"),
            test.get("status")
        ))

    conn.commit()
    conn.close()