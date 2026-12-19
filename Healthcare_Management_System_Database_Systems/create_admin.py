import os
from getpass import getpass
from database import db_cursor
from security import hash_password
username=os.getenv("HCMS_ADMIN_USERNAME") or input("Administrator username: ").strip()
password=os.getenv("HCMS_ADMIN_PASSWORD") or getpass("Password (12+ characters): ")
with db_cursor() as cur:
    cur.execute("SELECT id FROM app_users WHERE username=%s",(username,))
    old=cur.fetchone()
    if old: cur.execute("UPDATE app_users SET password_hash=%s,role='ADMIN',is_active=TRUE WHERE id=%s",(hash_password(password),old["id"]))
    else: cur.execute("INSERT INTO app_users(username,password_hash,role) VALUES(%s,%s,'ADMIN')",(username,hash_password(password)))
print("Administrator account created/updated.")
