import sqlite3
from pathlib import Path
from typing import Iterable, Dict

DB_PATH = Path(__file__).with_name("inflation_tracker.db")

def create_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    """Create the purchases table and add missing columns to older databases."""
    with create_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS purchases (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product TEXT NOT NULL,
                package_size REAL,
                package_unit TEXT,
                price REAL NOT NULL,
                currency TEXT DEFAULT 'USD',
                store TEXT,
                purchase_date TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        existing = {row[1] for row in conn.execute("PRAGMA table_info(purchases)")}
        migrations = {
            "package_size": "REAL",
            "package_unit": "TEXT",
            "currency": "TEXT DEFAULT 'USD'",
            "store": "TEXT",
            "purchase_date": "TEXT",
        }
        for column, definition in migrations.items():
            if column not in existing:
                conn.execute(f"ALTER TABLE purchases ADD COLUMN {column} {definition}")

def insert_purchases(records: Iterable[Dict]):
    with create_connection() as conn:
        conn.executemany("""
            INSERT INTO purchases
            (product, package_size, package_unit, price, currency, store, purchase_date)
            VALUES (:product, :package_size, :package_unit, :price, :currency, :store, :purchase_date)
        """, [{
            "product": r["product"],
            "package_size": r.get("package_size"),
            "package_unit": r.get("package_unit"),
            "price": float(r["price"]),
            "currency": r.get("currency", "USD"),
            "store": r.get("store"),
            "purchase_date": r.get("purchase_date"),
        } for r in records])

def get_purchases():
    with create_connection() as conn:
        return conn.execute("""
            SELECT id, product, price, currency, store, purchase_date, created_at
            FROM purchases ORDER BY id DESC
        """).fetchall()
