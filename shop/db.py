import sqlite3

SCHEMA = """
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price INTEGER NOT NULL,
    stock INTEGER NOT NULL
)
"""


def connect(path=":memory:"):
    conn = sqlite3.connect(path)
    conn.execute(SCHEMA)
    return conn


def seed(conn, products):
    conn.executemany("INSERT INTO products (id, name, price, stock) VALUES (?, ?, ?, ?)", products)
    conn.commit()
