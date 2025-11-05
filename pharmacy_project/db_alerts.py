import sqlite3

DB_NAME = "pharmacy.db"

def add_alert(alert_type, drug_id, message, created_at, resolved=0):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO alerts (type, drug_id, message, created_at, resolved)
        VALUES (?, ?, ?, ?, ?)
    """, (alert_type, drug_id, message, created_at, resolved))
    conn.commit()
    conn.close()
    print("✅ تم إضافة التنبيه بنجاح.")

def update_alert(alert_id, resolved=None, message=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    if resolved is not None:
        cursor.execute("UPDATE alerts SET resolved=? WHERE id=?", (resolved, alert_id))
    if message:
        cursor.execute("UPDATE alerts SET message=? WHERE id=?", (message, alert_id))
    conn.commit()
    conn.close()
    print("✏️ تم تعديل بيانات التنبيه.")

def delete_alert(alert_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM alerts WHERE id=?", (alert_id,))
    conn.commit()
    conn.close()
    print("🗑️ تم حذف التنبيه.")

def search_alert(keyword):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM alerts WHERE message LIKE ?", ('%' + keyword + '%',))
    results = cursor.fetchall()
    conn.close()
    return results

def get_unresolved_alerts():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM alerts WHERE resolved=0")
    results = cursor.fetchall()
    conn.close()
    return results