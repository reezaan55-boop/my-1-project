import sqlite3

DB_NAME = "pharmacy.db"

def add_invoice(customer_id, user_id, items):
    """
    إضافة فاتورة جديدة مع بنودها
    items: قائمة من التوربلات [(drug_id, quantity, price), ...]
    """
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # إدخال الفاتورة
    cursor.execute("""
        INSERT INTO invoices (customer_id, user_id, date, total)
        VALUES (?, ?, datetime('now'), 0)
    """, (customer_id, user_id))
    invoice_id = cursor.lastrowid

    total = 0
    # إدخال البنود
    for drug_id, quantity, price in items:
        cursor.execute("""
            INSERT INTO invoice_items (invoice_id, drug_id, quantity, price)
            VALUES (?, ?, ?, ?)
        """, (invoice_id, drug_id, quantity, price))
        total += quantity * price

    # تحديث المجموع الكلي
    cursor.execute("UPDATE invoices SET total=? WHERE id=?", (total, invoice_id))

    conn.commit()
    conn.close()
    print(f"✅ تم إنشاء الفاتورة رقم {invoice_id} بنجاح.")

def update_invoice(invoice_id, customer_id=None, user_id=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    if customer_id:
        cursor.execute("UPDATE invoices SET customer_id=? WHERE id=?", (customer_id, invoice_id))
    if user_id:
        cursor.execute("UPDATE invoices SET user_id=? WHERE id=?", (user_id, invoice_id))
    conn.commit()
    conn.close()
    print("✏️ تم تعديل بيانات الفاتورة.")

def delete_invoice(invoice_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    # حذف البنود أولاً
    cursor.execute("DELETE FROM invoice_items WHERE invoice_id=?", (invoice_id,))
    # حذف الفاتورة
    cursor.execute("DELETE FROM invoices WHERE id=?", (invoice_id,))
    conn.commit()
    conn.close()
    print("🗑️ تم حذف الفاتورة.")

def search_invoice(invoice_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM invoices WHERE id=?", (invoice_id,))
    invoice = cursor.fetchone()
    cursor.execute("SELECT * FROM invoice_items WHERE invoice_id=?", (invoice_id,))
    items = cursor.fetchall()
    conn.close()
    return invoice, items