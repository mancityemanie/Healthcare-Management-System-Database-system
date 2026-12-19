# Physical Model and 3NF Notes

## Entities and relationships
- Departments 1—many Doctors; Specialties 1—many Doctors.
- Patients 1—many Appointments; Doctors 1—many Appointments.
- Patients and Doctors each 1—many Medical Records.
- An Appointment may be linked to one Medical Record.
- Patients and Doctors each 1—many Prescriptions; Prescriptions 1—many Prescription Items; Medications 1—many Prescription Items.
- Patients 1—many Laboratory Requests and Invoices.
- Invoices 1—many Invoice Items and Payments.

## Mermaid ERD
```mermaid
erDiagram
 DEPARTMENTS ||--o{ DOCTORS : has
 SPECIALTIES ||--o{ DOCTORS : classifies
 PATIENTS ||--o{ APPOINTMENTS : books
 DOCTORS ||--o{ APPOINTMENTS : attends
 PATIENTS ||--o{ MEDICAL_RECORDS : owns
 DOCTORS ||--o{ MEDICAL_RECORDS : writes
 APPOINTMENTS o|--o| MEDICAL_RECORDS : may_create
 PRESCRIPTIONS ||--|{ PRESCRIPTION_ITEMS : contains
 MEDICATIONS ||--o{ PRESCRIPTION_ITEMS : item
 PATIENTS ||--o{ PRESCRIPTIONS : receives
 PATIENTS ||--o{ LABORATORY_REQUESTS : requests
 PATIENTS ||--o{ INVOICES : billed
 INVOICES ||--|{ INVOICE_ITEMS : contains
 INVOICES ||--o{ PAYMENTS : paid_by
```

## Normalization
- 1NF: atomic fields; repeating prescription and invoice line-items are separate tables.
- 2NF: line-item attributes depend on the line-item key; parent-level facts are stored in parent tables.
- 3NF: department, specialty and medication descriptions are stored in lookup/catalogue tables; patient, doctor, appointment and invoice attributes remain in their own entities. This reduces duplication and update anomalies.
