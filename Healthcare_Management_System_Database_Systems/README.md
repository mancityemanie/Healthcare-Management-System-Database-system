# Healthcare Management System (HCMS)

Academic desktop project using Python, PyQt6 and PostgreSQL.

## Features
- PBKDF2 administrator authentication
- Live dashboard summary
- CRUD tabs: patients, doctors, appointments, medical records, prescription headers, laboratory requests, inventory and invoice headers
- PostgreSQL relational schema, foreign keys, unique/check constraints and sample data
- Views, indexes, SQL functions, stored procedure, audit triggers and transaction examples
- Database integration tests and physical model/3NF documentation

> Educational prototype only. Not a certified clinical information system. Do not enter real patient data or use it for clinical decisions. Production use requires professional clinical, privacy, security, backup, legal and regulatory review.

## Setup (Windows PowerShell)
1. Install PostgreSQL 14+ and Python 3.10+.
2. In pgAdmin create database `healthcare_db`.
3. Run SQL scripts in this order using Query Tool: `sql/01_schema.sql`, `sql/02_advanced_features.sql`, `sql/03_sample_data.sql`.
4. In project root run:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
5. Edit `.env` with your PostgreSQL password. Never commit `.env`.
6. Create administrator:
```powershell
$env:HCMS_ADMIN_USERNAME="admin"
$env:HCMS_ADMIN_PASSWORD="Use-A-Unique-Password-12plus"
python create_admin.py
```
7. Run `python main.py`.
8. Tests: `python -m unittest discover -s tests -v`.

## SQL assignment mapping
- Analysis, physical model and normalization: `docs/PHYSICAL_MODEL.md`
- Tables/keys/constraints: `sql/01_schema.sql`
- Sample data: `sql/03_sample_data.sql`
- CRUD/query demonstrations and transaction: `sql/04_demo_queries.sql`
- Views, indexes, function, procedure, triggers: `sql/02_advanced_features.sql`
- Python/PostgreSQL integration: `database.py`, `repositories/`, `ui/`
- Tests: `tests/test_database.py`, `docs/TEST_PLAN.md`

