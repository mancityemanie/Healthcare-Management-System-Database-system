# Database Test Plan

Run `python -m unittest discover -s tests -v` after database setup.

| Test | Expected result |
|---|---|
| PostgreSQL connection | Python connects using `.env` |
| Required tables | All core tables exist |
| Foreign keys | Invalid patient/doctor references are rejected |
| Unique constraints | Duplicate patient numbers/item codes rejected |
| Check constraints | Negative stock/price rejected |
| Views | Appointment and invoice views return data |
| Function | Invoice total returns sum of line items |
| Procedure | Valid payment inserts; invalid amount raises exception |
| Triggers | Patient/appointment/inventory changes create audit rows |
| Transaction | ROLLBACK undoes test update |
| GUI CRUD | Create/read/update/delete against PostgreSQL |

Record the actual run date, output and tester. Do not report tests as passed until executed locally.
