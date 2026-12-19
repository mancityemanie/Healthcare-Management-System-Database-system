from database import db_cursor
def summary():
    with db_cursor() as c:
        c.execute("""SELECT (SELECT count(*) FROM patients) patients,
        (SELECT count(*) FROM doctors WHERE is_active) doctors,
        (SELECT count(*) FROM appointments WHERE appointment_at::date=CURRENT_DATE) today,
        (SELECT count(*) FROM appointments WHERE status='SCHEDULED') scheduled,
        (SELECT count(*) FROM invoices WHERE status='UNPAID') unpaid,
        (SELECT count(*) FROM inventory_items WHERE quantity_on_hand<=reorder_level) low_stock""")
        return c.fetchone()
