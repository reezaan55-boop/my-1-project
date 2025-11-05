import sqlite3

DB_NAME = "pharmacy.db"

def add_drug(name, quantity, expiry_date, price):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO drugs (name, quantity, expiry_date, price)
        VALUES (?, ?, ?, ?)
    """, (name, quantity, expiry_date, price))
    conn.commit()
    conn.close()
    print("✅ تم إضافة الدواء بنجاح.")

def update_drug(drug_id, name=None, quantity=None, expiry_date=None, price=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    if name:
        cursor.execute("UPDATE drugs SET name=? WHERE id=?", (name, drug_id))
    if quantity is not None:
        cursor.execute("UPDATE drugs SET quantity=? WHERE id=?", (quantity, drug_id))
    if expiry_date:
        cursor.execute("UPDATE drugs SET expiry_date=? WHERE id=?", (expiry_date, drug_id))
    if price is not None:
        cursor.execute("UPDATE drugs SET price=? WHERE id=?", (price, drug_id))
    conn.commit()
    conn.close()
    print("✏️ تم تعديل بيانات الدواء.")

def delete_drug(drug_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM drugs WHERE id=?", (drug_id,))
    conn.commit()
    conn.close()
    print("🗑️ تم حذف الدواء.")

def search_drug(keyword):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM drugs WHERE name LIKE ?", ('%' + keyword + '%',))
    results = cursor.fetchall()
    conn.close()
    return results