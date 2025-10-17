import sqlite3
import os
import pathlib


DB_PATH = 'ims.db'


def create_db():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    cur.execute('''
    CREATE TABLE IF NOT EXISTS product (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price REAL,
        qty INTEGER
    )
    ''')

    cur.execute('''
    CREATE TABLE IF NOT EXISTS category (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT
    )
    ''')

    cur.execute('''
    CREATE TABLE IF NOT EXISTS employee (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        role TEXT
    )
    ''')

    cur.execute('''
    CREATE TABLE IF NOT EXISTS supplier (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        contact TEXT
    )
    ''')

    con.commit()
    con.close()


def seed_data():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    # clear existing rows for deterministic seed
    cur.execute('DELETE FROM product')
    cur.execute('DELETE FROM category')
    cur.execute('DELETE FROM employee')
    cur.execute('DELETE FROM supplier')

    products = [
        ('Apple', 0.5, 100),
        ('Banana', 0.2, 200),
        ('Milk', 1.2, 50),
    ]
    cur.executemany('INSERT INTO product (name, price, qty) VALUES (?, ?, ?)', products)

    categories = [('Fruits',), ('Dairy',), ('Beverages',)]
    cur.executemany('INSERT INTO category (name) VALUES (?)', categories)

    employees = [('Alice', 'Manager'), ('Bob', 'Cashier')]
    cur.executemany('INSERT INTO employee (name, role) VALUES (?, ?)', employees)

    suppliers = [('Supplier A', '111-222-3333'), ('Supplier B', '444-555-6666')]
    cur.executemany('INSERT INTO supplier (name, contact) VALUES (?, ?)', suppliers)

    con.commit()
    con.close()


def create_sample_bills():
    bills_dir = pathlib.Path('Inventory-Management-System/bill')
    bills_dir.mkdir(parents=True, exist_ok=True)
    # create a few empty files as placeholders
    for i in range(1, 4):
        p = bills_dir / f'bill_{i}.txt'
        p.write_text(f'Bill {i}\nTotal: ${(i*10):.2f}\n')


if __name__ == '__main__':
    create_db()
    seed_data()
    create_sample_bills()
    print('Seed complete: created ims.db and sample bills')
