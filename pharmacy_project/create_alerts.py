import sqlite3

# فتح قاعدة البيانات pharmacy.db
conn = sqlite3.connect("pharmacy.db")
cursor = conn.cursor()

# إنشاء جدول التنبيهات
cursor.execute("""
CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT CHECK(type IN ('low_stock','expiry')) NOT NULL,
    drug_id INTEGER NOT NULL,
    message TEXT NOT NULL,
    created_at TEXT NOT NULL,
    resolved INTEGER NOT NULL DEFAULT 0,
    FOREIGN KEY (drug_id) REFERENCES drugs(id)
)
""")

conn.commit()
conn.close()

print("تم إنشاء جدول التنبيهات بنجاح.")