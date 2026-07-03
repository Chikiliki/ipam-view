import sqlite3


def create_database():
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inventory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product TEXT NOT NULL,
            category TEXT,
            supplier TEXT,
            unit_price REAL DEFAULT 0,
            sales INTEGER NOT NULL,
            stock INTEGER NOT NULL,
            reorder_level INTEGER DEFAULT 20,
            date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def insert_inventory(product, category, supplier, unit_price, sales, stock, reorder_level, date):
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO inventory (
            product, category, supplier, unit_price, sales, stock, reorder_level, date
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (product, category, supplier, unit_price, sales, stock, reorder_level, date))

    conn.commit()
    conn.close()


def get_inventory():
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, product, category, supplier, unit_price, sales, stock, reorder_level, date
        FROM inventory
        ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()
    return data


def update_stock(product_id, new_stock):
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE inventory SET stock=? WHERE id=?",
        (new_stock, product_id)
    )

    conn.commit()
    conn.close()


def delete_product(product_id):
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM inventory WHERE id=?",
        (product_id,)
    )

    conn.commit()
    conn.close()