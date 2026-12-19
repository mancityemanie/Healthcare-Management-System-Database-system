from repositories.base import Repository
patients=Repository("patients",["id","patient_no","first_name","last_name","date_of_birth","sex","phone","email","address","emergency_contact","created_at"],["patient_no","first_name","last_name","phone","email"])
doctors=Repository("doctors",["id","staff_no","first_name","last_name","specialty_id","phone","email","license_no","is_active"],["staff_no","first_name","last_name","phone","email"])
appointments=Repository("appointments",["id","appointment_no","patient_id","doctor_id","appointment_at","reason","status","notes","created_at"],["appointment_no","reason","status"])
records=Repository("medical_records",["id","patient_id","doctor_id","appointment_id","recorded_at","chief_complaint","clinical_notes","diagnosis_code"],["chief_complaint","clinical_notes","diagnosis_code"])
prescriptions=Repository("prescriptions",["id","patient_id","doctor_id","medical_record_id","prescribed_at","notes","status"],["notes","status"])
labs=Repository("laboratory_requests",["id","patient_id","doctor_id","medical_record_id","test_name","requested_at","status","result_summary"],["test_name","status"])
inventory=Repository("inventory_items",["id","item_code","item_name","category","quantity_on_hand","reorder_level","unit","expiry_date","unit_cost"],["item_code","item_name","category"])
invoices=Repository("invoices",["id","invoice_number","patient_id","issue_date","due_date","status","notes"],["invoice_number","status"])
