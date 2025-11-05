import sqlite3

# إنشاء أو فتح قاعدة بيانات باسم pharmacy.db
conn = sqlite3.connect("pharmacy.db")
cursor = conn.cursor()

# إنشاء جدول الأدوية
cursor.execute("""
CREATE TABLE IF NOT EXISTS drugs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT,
    quantity INTEGER DEFAULT 0,
    expiry_date TEXT,
    price REAL
)
""")

# حفظ التغييرات وإغلاق الاتصال
conn.commit()
conn.close()

print("تم إنشاء قاعدة البيانات وجدول الأدوية بنجاح.")