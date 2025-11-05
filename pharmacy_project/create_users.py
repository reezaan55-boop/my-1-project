import sqlite3

# فتح قاعدة البيانات pharmacy.db
conn = sqlite3.connect("pharmacy.db")
cursor = conn.cursor()

# إنشاء جدول المستخدمين
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT CHECK(role IN ('manager','staff')) NOT NULL DEFAULT 'staff'
)
""")

conn.commit()
conn.close()

print("تم إنشاء جدول المستخدمين بنجاح.")