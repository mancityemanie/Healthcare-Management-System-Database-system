import sys
from PyQt6.QtWidgets import QApplication, QMessageBox
from database import test_connection
from ui.login_window import LoginWindow
if __name__ == "__main__":
    app=QApplication(sys.argv)
    try: test_connection()
    except Exception as e:
        QMessageBox.critical(None,"PostgreSQL connection failed",str(e)); sys.exit(1)
    w=LoginWindow(); w.show(); sys.exit(app.exec())
