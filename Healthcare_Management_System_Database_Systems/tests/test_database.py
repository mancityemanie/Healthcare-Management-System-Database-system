import unittest
from database import db_cursor,test_connection
class DatabaseTests(unittest.TestCase):
 def test_connection(self): self.assertTrue(test_connection()["database"])
 def test_tables(self):
  expected={"patients","doctors","appointments","medical_records","prescriptions","laboratory_requests","inventory_items","invoices","invoice_items","payments"}
  with db_cursor() as c:
   c.execute("SELECT tablename FROM pg_tables WHERE schemaname='public'"); actual={r["tablename"] for r in c.fetchall()}
  self.assertTrue(expected.issubset(actual),f"Missing: {expected-actual}")
 def test_view(self):
  with db_cursor() as c:
   c.execute("SELECT to_regclass('public.vw_appointment_schedule') AS v")
   self.assertIsNotNone(c.fetchone()["v"])
if __name__=="__main__": unittest.main()
