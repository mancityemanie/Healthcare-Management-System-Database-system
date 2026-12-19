from PyQt6.QtWidgets import QWidget,QVBoxLayout,QLabel,QLineEdit,QPushButton,QMessageBox
from database import db_cursor
from security import verify_password
from ui.main_window import MainWindow
class LoginWindow(QWidget):
    def __init__(self):
        super().__init__(); self.setWindowTitle("HCMS — Sign in"); self.setFixedSize(390,240)
        l=QVBoxLayout(self); title=QLabel("HEALTHCARE MANAGEMENT SYSTEM")
        title.setStyleSheet("font-size:18px;font-weight:bold;color:#123B63"); l.addWidget(title)
        self.u=QLineEdit(); self.u.setPlaceholderText("Username")
        self.p=QLineEdit(); self.p.setPlaceholderText("Password"); self.p.setEchoMode(QLineEdit.EchoMode.Password)
        l.addWidget(self.u); l.addWidget(self.p); b=QPushButton("Sign in"); b.clicked.connect(self.login); l.addWidget(b)
        self.setStyleSheet("QWidget{background:#F4F7FB} QLineEdit{padding:10px} QPushButton{background:#123B63;color:white;padding:10px}")
    def login(self):
        try:
            with db_cursor() as c:
                c.execute("SELECT id,username,password_hash,role FROM app_users WHERE username=%s AND is_active",(self.u.text().strip(),)); user=c.fetchone()
            if not user or not verify_password(self.p.text(),user["password_hash"]):
                QMessageBox.warning(self,"Sign in","Invalid username or password."); return
            self.main=MainWindow(dict(user)); self.main.show(); self.close()
        except Exception as e: QMessageBox.critical(self,"Error",str(e))
