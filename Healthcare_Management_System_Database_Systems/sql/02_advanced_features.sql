CREATE INDEX IF NOT EXISTS idx_patient_name ON patients(last_name,first_name);
CREATE INDEX IF NOT EXISTS idx_appointment_date ON appointments(appointment_at);
CREATE INDEX IF NOT EXISTS idx_appointment_patient ON appointments(patient_id);
CREATE INDEX IF NOT EXISTS idx_appointment_doctor ON appointments(doctor_id);
CREATE INDEX IF NOT EXISTS idx_record_patient_date ON medical_records(patient_id,recorded_at DESC);
CREATE INDEX IF NOT EXISTS idx_lab_status ON laboratory_requests(status);
CREATE INDEX IF NOT EXISTS idx_invoice_patient ON invoices(patient_id);
CREATE INDEX IF NOT EXISTS idx_inventory_reorder ON inventory_items(quantity_on_hand,reorder_level);

CREATE OR REPLACE VIEW vw_appointment_schedule AS
SELECT a.id,a.appointment_no,a.appointment_at,a.status,a.reason,p.patient_no,
 p.first_name||' '||p.last_name AS patient_name,d.staff_no,d.first_name||' '||d.last_name AS doctor_name
FROM appointments a JOIN patients p ON p.id=a.patient_id JOIN doctors d ON d.id=a.doctor_id;

CREATE OR REPLACE VIEW vw_invoice_balances AS
SELECT i.id,i.invoice_number,i.patient_id,i.status,COALESCE(SUM(ii.quantity*ii.unit_price),0) AS invoice_total,
 COALESCE((SELECT SUM(pm.amount) FROM payments pm WHERE pm.invoice_id=i.id),0) AS amount_paid,
 COALESCE(SUM(ii.quantity*ii.unit_price),0)-COALESCE((SELECT SUM(pm.amount) FROM payments pm WHERE pm.invoice_id=i.id),0) AS balance
FROM invoices i LEFT JOIN invoice_items ii ON ii.invoice_id=i.id GROUP BY i.id;

CREATE OR REPLACE FUNCTION fn_invoice_total(p_id BIGINT) RETURNS NUMERIC(12,2) LANGUAGE SQL STABLE AS $$
 SELECT COALESCE(SUM(quantity*unit_price),0)::NUMERIC(12,2) FROM invoice_items WHERE invoice_id=p_id; $$;
CREATE OR REPLACE FUNCTION fn_low_stock_items()
RETURNS TABLE(item_id BIGINT,code VARCHAR,item_name VARCHAR,quantity INTEGER,reorder_level INTEGER) LANGUAGE SQL STABLE AS $$
 SELECT id,item_code,inventory_items.item_name,quantity_on_hand,inventory_items.reorder_level FROM inventory_items
 WHERE quantity_on_hand<=reorder_level ORDER BY item_name; $$;

CREATE OR REPLACE PROCEDURE sp_record_payment(p_invoice BIGINT,p_amount NUMERIC,p_method VARCHAR,p_ref VARCHAR DEFAULT NULL)
LANGUAGE plpgsql AS $$
BEGIN
 IF p_amount<=0 THEN RAISE EXCEPTION 'Payment must be positive'; END IF;
 IF NOT EXISTS(SELECT 1 FROM invoices WHERE id=p_invoice AND status<>'VOID') THEN RAISE EXCEPTION 'Invoice missing or void'; END IF;
 INSERT INTO payments(invoice_id,amount,payment_method,reference_no) VALUES(p_invoice,p_amount,p_method,p_ref);
END; $$;

CREATE OR REPLACE FUNCTION fn_audit_row() RETURNS TRIGGER LANGUAGE plpgsql AS $$
DECLARE rid BIGINT;
BEGIN
 IF TG_OP='DELETE' THEN rid:=OLD.id; ELSE rid:=NEW.id; END IF;
 INSERT INTO audit_log(table_name,operation,record_id,old_data,new_data)
 VALUES(TG_TABLE_NAME,TG_OP,rid,CASE WHEN TG_OP IN ('UPDATE','DELETE') THEN to_jsonb(OLD) END,
 CASE WHEN TG_OP IN ('INSERT','UPDATE') THEN to_jsonb(NEW) END);
 IF TG_OP='DELETE' THEN RETURN OLD; ELSE RETURN NEW; END IF;
END; $$;
DROP TRIGGER IF EXISTS trg_patient_audit ON patients;
CREATE TRIGGER trg_patient_audit AFTER INSERT OR UPDATE OR DELETE ON patients FOR EACH ROW EXECUTE FUNCTION fn_audit_row();
DROP TRIGGER IF EXISTS trg_appointment_audit ON appointments;
CREATE TRIGGER trg_appointment_audit AFTER INSERT OR UPDATE OR DELETE ON appointments FOR EACH ROW EXECUTE FUNCTION fn_audit_row();
DROP TRIGGER IF EXISTS trg_inventory_audit ON inventory_items;
CREATE TRIGGER trg_inventory_audit AFTER INSERT OR UPDATE OR DELETE ON inventory_items FOR EACH ROW EXECUTE FUNCTION fn_audit_row();

CREATE OR REPLACE FUNCTION fn_appointment_number() RETURNS TRIGGER LANGUAGE plpgsql AS $$
BEGIN
 IF NEW.appointment_no IS NULL OR NEW.appointment_no='' THEN
  NEW.appointment_no:='APT-'||TO_CHAR(CURRENT_DATE,'YYYYMMDD')||'-'||LPAD(nextval('appointments_id_seq')::TEXT,6,'0');
 END IF; RETURN NEW;
END; $$;
DROP TRIGGER IF EXISTS trg_appointment_number ON appointments;
CREATE TRIGGER trg_appointment_number BEFORE INSERT ON appointments FOR EACH ROW EXECUTE FUNCTION fn_appointment_number();
