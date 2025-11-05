import sqlite3

DB_NAME = "pharmacy.db"

def add_customer(name, phone, address):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO customers (name, phone, address)
        VALUES (?, ?, ?)
    """, (name, phone, address))
    conn.commit()
    conn.close()
    print("✅ تم إضافة الزبون بنجاح.")

def update_customer(customer_id, name=None, phone=None, address=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    if name:
        cursor.execute("UPDATE customers SET name=? WHERE id=?", (name, customer_id))
    if phone:
        cursor.execute("UPDATE customers SET phone=? WHERE id=?", (phone, customer_id))
    if address:
        cursor.execute("UPDATE customers SET address=? WHERE id=?", (address, customer_id))
    conn.commit()
    conn.close()
    print("✏️ تم تعديل بيانات الزبون.")

def delete_customer(customer_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM customers WHERE id=?", (customer_id,))
    conn.commit()
    conn.close()
    print("🗑️ تم حذف الزبون.")

def search_customer(keyword):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM customers WHERE name LIKE ?", ('%' + keyword + '%',))
    results = cursor.fetchall()
    conn.close()
    return results