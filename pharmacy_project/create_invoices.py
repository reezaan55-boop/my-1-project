import sqlite3

# فتح قاعدة البيانات pharmacy.db
conn = sqlite3.connect("pharmacy.db")
cursor = conn.cursor()

# إنشاء جدول الفواتير
cursor.execute("""
CREATE TABLE IF NOT EXISTS invoices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER,
    date TEXT NOT NULL,
    total REAL DEFAULT 0,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
)
""")

# إنشاء جدول تفاصيل الفاتورة
cursor.execute("""
CREATE TABLE IF NOT EXISTS invoice_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    invoice_id INTEGER NOT NULL,
    drug_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK(quantity > 0),
    unit_price REAL NOT NULL CHECK(unit_price >= 0),
    line_total REAL GENERATED ALWAYS AS (quantity * unit_price) VIRTUAL,
    FOREIGN KEY (invoice_id) REFERENCES invoices(id),
    FOREIGN KEY (drug_id) REFERENCES drugs(id)
)
""")

conn.commit()
conn.close()

print("تم إنشاء جداول الفواتير وتفاصيلها بنجاح.")