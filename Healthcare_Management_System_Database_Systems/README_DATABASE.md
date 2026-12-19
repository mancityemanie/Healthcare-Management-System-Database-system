# Healthcare Management System — Database Systems GitHub Submission

**Course:** Database Systems  
**Database:** PostgreSQL  
**Application integration:** Python / PyQt6 / psycopg2
**Student name** Emanie Beckley
**ID** 5290
**class** DIT 1102

## Brief alignment
The Database Systems brief requires the database for the same system selected in OOP 1. This package provides the HCMS relational schema and its Python/PyQt6 integration.

| Brief requirement | Project evidence |
|---|---|
| Analyse data requirements | `docs/PHYSICAL_MODEL.md` and full project report |
| Physical model and relational design | `docs/PHYSICAL_MODEL.md` |
| Normalize to 3NF | `docs/PHYSICAL_MODEL.md` and report |
| PostgreSQL tables, keys, relationships, constraints | `sql/01_schema.sql` |
| Sample data | `sql/03_sample_data.sql` |
| SQL CRUD/query demonstrations | `sql/04_demo_queries.sql` |
| Views and indexes | `sql/02_advanced_features.sql` |
| Functions and stored procedure | `sql/02_advanced_features.sql` |
| Triggers and audit trail | `sql/02_advanced_features.sql` |
| Transactions | `sql/04_demo_queries.sql` (BEGIN/ROLLBACK example; COMMIT can be demonstrated separately) |
| Python/PyQt6 integration | `database.py`, `repositories/`, `services/`, `ui/` |
| Testing | `tests/test_database.py`, `docs/TEST_PLAN.md` |
| Project report | `docs/Healthcare_Management_System_Full_Project_Report.docx` |

## Setup
Use the steps in `README.md`. Create `healthcare_db`, execute SQL files in order (`01_schema.sql`, `02_advanced_features.sql`, `03_sample_data.sql`), configure `.env` locally, create an administrator and run `python main.py`.

## Important scope notes
The current GUI has CRUD screens for patients, doctors, appointments, medical records, prescription headers, laboratory requests, inventory and invoice headers. Some related tables (including prescription items, medication catalogue, invoice items and payments) are database-side structures without dedicated GUI workflows in this release. Authentication exists, but role-specific authorization is not fully enforced. Review `docs/DEVELOPMENT_ROADMAP.md`.
