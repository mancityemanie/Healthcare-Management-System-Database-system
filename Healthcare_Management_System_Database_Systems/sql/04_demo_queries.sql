-- CRUD demonstration
SELECT * FROM patients;
INSERT INTO patients(patient_no,first_name,last_name) VALUES('PT-DEMO-003','Demo','Patient');
UPDATE patients SET phone='076999999' WHERE patient_no='PT-DEMO-003';
DELETE FROM patients WHERE patient_no='PT-DEMO-003';
-- Views, function, procedure
SELECT * FROM vw_appointment_schedule;
SELECT * FROM vw_invoice_balances;
SELECT * FROM fn_low_stock_items();
SELECT fn_invoice_total(1);
-- CALL sp_record_payment(1,10.00,'CASH','DEMO-REF');
-- Transaction: ROLLBACK demonstrates undo; use COMMIT to persist instead.
BEGIN;
UPDATE inventory_items SET quantity_on_hand=quantity_on_hand-1 WHERE item_code='INV-001';
SELECT * FROM inventory_items WHERE item_code='INV-001';
ROLLBACK;
SELECT * FROM audit_log ORDER BY changed_at DESC;
