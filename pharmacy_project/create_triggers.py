import sqlite3

# فتح قاعدة البيانات pharmacy.db
conn = sqlite3.connect("pharmacy.db")
cursor = conn.cursor()

# تريغر لتخفيض المخزون بعد إدراج بند فاتورة
cursor.execute("""
CREATE TRIGGER IF NOT EXISTS trg_reduce_stock_after_sale
AFTER INSERT ON invoice_items
BEGIN
    UPDATE drugs
    SET quantity = quantity - NEW.quantity
    WHERE id = NEW.drug_id;

    -- تنبيه انخفاض المخزون إذا أصبحت الكمية <= 5
    INSERT INTO alerts (type, drug_id, message, created_at, resolved)
    SELECT
        'low_stock',
        id,
        printf('تنبيه: انخفاض مخزون الدواء رقم %d - الكمية الحالية: %d', id, quantity),
        datetime('now'),
        0
    FROM drugs
    WHERE id = NEW.drug_id AND quantity <= 5;
END;
""")

# تريغر لإضافة تنبيه انتهاء صلاحية عند تحديث تاريخ الدواء
cursor.execute("""
CREATE TRIGGER IF NOT EXISTS trg_expiry_alert_on_update
AFTER UPDATE OF expiry_date ON drugs
BEGIN
    INSERT INTO alerts (type, drug_id, message, created_at, resolved)
    SELECT
        'expiry',
        id,
        printf('تنبيه: اقتراب انتهاء صلاحية الدواء رقم %d - تاريخ الانتهاء: %s', id, expiry_date),
        datetime('now'),
        0
    FROM drugs
    WHERE id = NEW.id
      AND julianday(expiry_date) - julianday('now') <= 30;
END;
""")

conn.commit()
conn.close()

print("تم إنشاء المحفّزات لتخفيض المخزون والتنبيه بنجاح.")