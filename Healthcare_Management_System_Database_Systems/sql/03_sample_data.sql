INSERT INTO departments(department_name,description) VALUES
('General Medicine','Outpatient administration'),('Laboratory','Diagnostic services') ON CONFLICT DO NOTHING;
INSERT INTO specialties(specialty_name) VALUES('General Practice'),('Paediatrics'),('Laboratory Science') ON CONFLICT DO NOTHING;
INSERT INTO patients(patient_no,first_name,last_name,date_of_birth,sex,phone,email,address,emergency_contact) VALUES
('PT-0001','Aminata','Kamara','1998-04-12','FEMALE','076000001','aminata@example.test','Freetown','076000002'),
('PT-0002','Joseph','Conteh','1985-09-20','MALE','076000003','joseph@example.test','Bo','076000004') ON CONFLICT DO NOTHING;
INSERT INTO doctors(staff_no,first_name,last_name,specialty_id,department_id,phone,email,license_no)
SELECT 'DR-0001','Mariama','Sesay',s.id,d.id,'076100001','doctor@example.test','LIC-DEMO-001'
FROM specialties s CROSS JOIN departments d WHERE s.specialty_name='General Practice' AND d.department_name='General Medicine'
ON CONFLICT DO NOTHING;
INSERT INTO inventory_items(item_code,item_name,category,quantity_on_hand,reorder_level,unit,unit_cost) VALUES
('INV-001','Examination gloves','PPE',120,30,'box',5.50),('INV-002','Gauze dressing','Supplies',12,20,'pack',2.25) ON CONFLICT DO NOTHING;
