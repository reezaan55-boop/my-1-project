import sqlite3

DB_NAME = "pharmacy.db"

def add_user(username, password, role):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO users (username, password, role)
        VALUES (?, ?, ?)
    """, (username, password, role))
    conn.commit()
    conn.close()
    print("✅ تم إضافة المستخدم بنجاح.")

def update_user(user_id, username=None, password=None, role=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    if username:
        cursor.execute("UPDATE users SET username=? WHERE id=?", (username, user_id))
    if password:
        cursor.execute("UPDATE users SET password=? WHERE id=?", (password, user_id))
    if role:
        cursor.execute("UPDATE users SET role=? WHERE id=?", (role, user_id))
    conn.commit()
    conn.close()
    print("✏️ تم تعديل بيانات المستخدم.")

def delete_user(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id=?", (user_id,))
    conn.commit()
    conn.close()
    print("🗑️ تم حذف المستخدم.")

def search_user(keyword):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username LIKE ?", ('%' + keyword + '%',))
    results = cursor.fetchall()
    conn.close()
    return results