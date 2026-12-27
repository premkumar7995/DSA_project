import sqlite3
from pathlib import Path
from datetime import date, timedelta

DB_PATH = Path(__file__).with_name("campusfind.db")

def connect():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, category TEXT NOT NULL,
            description TEXT, location TEXT NOT NULL, date TEXT NOT NULL,
            report_type TEXT NOT NULL CHECK(report_type IN ('lost','found')),
            status TEXT NOT NULL DEFAULT 'active')""")
        con.execute("""CREATE TABLE IF NOT EXISTS claims (
            id INTEGER PRIMARY KEY AUTOINCREMENT, item_id INTEGER NOT NULL,
            claimant TEXT NOT NULL, details TEXT, status TEXT NOT NULL DEFAULT 'pending',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(item_id) REFERENCES items(id))""")
        count = con.execute("SELECT COUNT(*) FROM items").fetchone()[0]
        if count == 0: seed_demo_data(con)

def seed_demo_data(con):
    names = ["Blue Water Bottle", "Student ID Card", "Black Umbrella", "Physics Textbook",
             "USB Drive", "Wireless Earbuds", "House Keys", "Calculator", "Notebook", "Lunch Box"]
    categories = ["Bottle", "ID Card", "Umbrella", "Book", "Electronics", "Electronics", "Keys", "Stationery", "Stationery", "Container"]
    places = ["Library", "Cafeteria", "Main Block", "Lab 2", "Auditorium", "Sports Ground"]
    base = date(2026, 12, 1)
    for i in range(50):
        j = i % len(names)
        kind = "lost" if i % 2 == 0 else "found"
        # Repeated names/categories deliberately exercise duplicate handling and match rules.
        name = names[j] if i % 3 else names[j] + (" - Blue" if i % 2 else "")
        con.execute("""INSERT INTO items(name,category,description,location,date,report_type,status)
            VALUES(?,?,?,?,?,?,?)""",
            (name, categories[j], "Synthetic demonstration record; no real personal data.",
             places[i % len(places)], str(base + timedelta(days=i % 20)), kind, "active"))

def load_items():
    with connect() as con:
        return [dict(r) for r in con.execute("SELECT * FROM items ORDER BY id DESC")]

def save_item(data):
    with connect() as con:
        cur = con.execute("""INSERT INTO items(name,category,description,location,date,report_type,status)
            VALUES(?,?,?,?,?,?,?)""", tuple(data[k] for k in ("name","category","description","location","date","report_type","status")))
        return cur.lastrowid

def update_item(data):
    with connect() as con:
        con.execute("""UPDATE items SET name=?,category=?,description=?,location=?,date=?,report_type=?,status=? WHERE id=?""",
            tuple(data[k] for k in ("name","category","description","location","date","report_type","status")) + (data["id"],))

def delete_item(item_id):
    with connect() as con: con.execute("DELETE FROM items WHERE id=?", (item_id,))

def restore_item(item):
    with connect() as con:
        con.execute("""INSERT OR REPLACE INTO items(id,name,category,description,location,date,report_type,status)
            VALUES(?,?,?,?,?,?,?,?)""",
            tuple(item[k] for k in ("id","name","category","description","location","date","report_type","status")))

def update_item_status(item_id, status):
    with connect() as con: con.execute("UPDATE items SET status=? WHERE id=?", (status, item_id))

def save_claim(data):
    with connect() as con:
        cur = con.execute("INSERT INTO claims(item_id,claimant,details,status) VALUES(?,?,?,'pending')",
                          (data["item_id"], data["claimant"], data["details"]))
        return cur.lastrowid

def load_claims():
    with connect() as con:
        return [dict(r) for r in con.execute("""SELECT c.*, i.name AS item_name FROM claims c
            LEFT JOIN items i ON i.id=c.item_id ORDER BY c.id ASC""")]

def update_claim(claim_id, status):
    with connect() as con: con.execute("UPDATE claims SET status=? WHERE id=?", (status, claim_id))
