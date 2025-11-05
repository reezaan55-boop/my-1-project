import sqlite3

# فتح قاعدة البيانات pharmacy.db
conn = sqlite3.connect("pharmacy.db")
cursor = conn.cursor()

# إنشاء جدول الموردين
cursor.execute("""
CREATE TABLE IF NOT EXISTS suppliers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT,
    email TEXT,
    address TEXT
)
""")

# حفظ التغييرات وإغلاق الاتصال
conn.commit()
conn.close()

print("تم إنشاء جدول الموردين بنجاح.")