import sqlite3

DB_NAME = "pharmacy.db"

def add_supplier(name, phone, address):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO suppliers (name, phone, address)
        VALUES (?, ?, ?)
    """, (name, phone, address))
    conn.commit()
    conn.close()
    print("✅ تم إضافة المورد بنجاح.")

def update_supplier(supplier_id, name=None, phone=None, address=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    if name:
        cursor.execute("UPDATE suppliers SET name=? WHERE id=?", (name, supplier_id))
    if phone:
        cursor.execute("UPDATE suppliers SET phone=? WHERE id=?", (phone, supplier_id))
    if address:
        cursor.execute("UPDATE suppliers SET address=? WHERE id=?", (address, supplier_id))
    conn.commit()
    conn.close()
    print("✏️ تم تعديل بيانات المورد.")

def delete_supplier(supplier_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM suppliers WHERE id=?", (supplier_id,))
    conn.commit()
    conn.close()
    print("🗑️ تم حذف المورد.")

def search_supplier(keyword):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM suppliers WHERE name LIKE ?", ('%' + keyword + '%',))
    results = cursor.fetchall()
    conn.close()
    return results