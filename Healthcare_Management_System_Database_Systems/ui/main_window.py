from PyQt6.QtWidgets import *
from PyQt6.QtCore import QDate,QDateTime
from repositories.health import patients,doctors,appointments,records,prescriptions,labs,inventory,invoices
from services.dashboard import summary

class EditDialog(QDialog):
    def __init__(self,title,fields,record=None,parent=None):
        super().__init__(parent); self.setWindowTitle(title); self.widgets={}; form=QFormLayout(self)
        for key,label,kind,opts in fields:
            if kind=="text": w=QLineEdit(str(record.get(key) or "") if record else "")
            elif kind=="memo":
                w=QTextEdit(); w.setPlainText(str(record.get(key) or "") if record else "")
            elif kind=="date":
                w=QDateEdit(); w.setCalendarPopup(True); w.setDisplayFormat("yyyy-MM-dd")
                w.setDate(record[key] if record and record.get(key) else QDate.currentDate())
            elif kind=="datetime":
                w=QDateTimeEdit(); w.setCalendarPopup(True); w.setDisplayFormat("yyyy-MM-dd HH:mm")
                w.setDateTime(record[key] if record and record.get(key) else QDateTime.currentDateTime())
            elif kind=="int":
                w=QSpinBox(); w.setMaximum(99999999); w.setMinimum(0)
                if record and record.get(key) is not None: w.setValue(int(record[key]))
            elif kind=="money":
                w=QDoubleSpinBox(); w.setMaximum(999999999); w.setDecimals(2)
                if record and record.get(key) is not None: w.setValue(float(record[key]))
            elif kind=="choice":
                w=QComboBox(); w.addItems(opts)
                if record and record.get(key) in opts: w.setCurrentText(record[key])
            self.widgets[key]=w; form.addRow(label,w)
        buttons=QDialogButtonBox(QDialogButtonBox.StandardButton.Save|QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self.accept); buttons.rejected.connect(self.reject); form.addRow(buttons)
    def values(self):
        out={}
        for k,w in self.widgets.items():
            if isinstance(w,QLineEdit): v=w.text().strip()
            elif isinstance(w,QTextEdit): v=w.toPlainText().strip()
            elif isinstance(w,QDateEdit): v=w.date().toPyDate()
            elif isinstance(w,QDateTimeEdit): v=w.dateTime().toPyDateTime()
            elif isinstance(w,(QSpinBox,QDoubleSpinBox)): v=w.value()
            else: v=w.currentText()
            out[k]=v if v!="" else None
        return out

class DataTab(QWidget):
    def __init__(self,title,repo,fields):
        super().__init__(); self.repo=repo; self.fields=fields; l=QVBoxLayout(self)
        bar=QHBoxLayout(); self.search=QLineEdit(); self.search.setPlaceholderText("Search "+title)
        self.search.returnPressed.connect(self.refresh); bar.addWidget(self.search)
        for label,fn in [("Search",self.refresh),("Add",self.add),("Edit",self.edit),("Delete",self.delete)]:
            b=QPushButton(label); b.clicked.connect(fn); bar.addWidget(b)
        l.addLayout(bar); self.table=QTableWidget(); self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setAlternatingRowColors(True); l.addWidget(self.table); self.refresh()
    def refresh(self):
        try:
            self.rows=[dict(x) for x in self.repo.list(self.search.text().strip())]
            if not self.rows: self.table.clear(); self.table.setRowCount(0); self.table.setColumnCount(0); return
            cols=list(self.rows[0]); self.table.setColumnCount(len(cols)); self.table.setHorizontalHeaderLabels(cols); self.table.setRowCount(len(self.rows))
            for i,row in enumerate(self.rows):
                for j,k in enumerate(cols): self.table.setItem(i,j,QTableWidgetItem("" if row[k] is None else str(row[k])))
            self.table.resizeColumnsToContents()
        except Exception as e: QMessageBox.critical(self,"Load error",str(e))
    def selected(self):
        i=self.table.currentRow()
        if i<0: raise ValueError("Select a row first.")
        return self.rows[i]
    def add(self):
        d=EditDialog("Add record",self.fields,parent=self)
        if d.exec():
            try: self.repo.create(d.values()); self.refresh()
            except Exception as e: QMessageBox.critical(self,"Save failed",str(e))
    def edit(self):
        try:
            row=self.selected(); d=EditDialog("Edit record",self.fields,row,self)
            if d.exec(): self.repo.update(row["id"],d.values()); self.refresh()
        except Exception as e: QMessageBox.warning(self,"Edit",str(e))
    def delete(self):
        try:
            row=self.selected()
            if QMessageBox.question(self,"Confirm","Delete selected record?")!=QMessageBox.StandardButton.Yes: return
            self.repo.delete(row["id"]); self.refresh()
        except Exception as e: QMessageBox.warning(self,"Delete",str(e))

class Dashboard(QWidget):
    def __init__(self):
        super().__init__(); self.l=QVBoxLayout(self); self.refresh()
    def refresh(self):
        while self.l.count():
            item=self.l.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        self.l.addWidget(QLabel("SYSTEM OVERVIEW"))
        try: data=summary()
        except Exception as e: self.l.addWidget(QLabel(str(e))); return
        row=QHBoxLayout()
        for k,label in [("patients","Patients"),("doctors","Active doctors"),("today","Appointments today"),("scheduled","Scheduled"),("unpaid","Unpaid invoices"),("low_stock","Low stock")]:
            box=QGroupBox(label); v=QVBoxLayout(box); n=QLabel(str(data[k])); n.setStyleSheet("font-size:25px;font-weight:bold;color:#087E8B"); v.addWidget(n); row.addWidget(box)
        self.l.addLayout(row); self.l.addWidget(QLabel("Select a module tab to manage records.")); self.l.addStretch()

class MainWindow(QMainWindow):
    def __init__(self,user):
        super().__init__(); self.setWindowTitle(f"Healthcare Management System — {user['username']} ({user['role']})"); self.resize(1350,820)
        central=QWidget(); l=QVBoxLayout(central); title=QLabel("HEALTHCARE MANAGEMENT SYSTEM"); title.setStyleSheet("font-size:22px;font-weight:bold;color:#123B63"); l.addWidget(title)
        self.tabs=QTabWidget(); l.addWidget(self.tabs); self.dash=Dashboard(); self.tabs.addTab(self.dash,"Dashboard")
        defs=[
        ("Patients",patients,[("patient_no","Patient number","text",None),("first_name","First name","text",None),("last_name","Last name","text",None),("date_of_birth","Date of birth","date",None),("sex","Sex","choice",["UNSPECIFIED","FEMALE","MALE","OTHER"]),("phone","Phone","text",None),("email","Email","text",None),("address","Address","memo",None),("emergency_contact","Emergency contact","text",None)]),
        ("Doctors",doctors,[("staff_no","Staff number","text",None),("first_name","First name","text",None),("last_name","Last name","text",None),("specialty_id","Specialty ID","int",None),("phone","Phone","text",None),("email","Email","text",None),("license_no","License number","text",None),("is_active","Active","choice",["True","False"])]),
        ("Appointments",appointments,[("appointment_no","Appointment number (optional)","text",None),("patient_id","Patient ID","int",None),("doctor_id","Doctor ID","int",None),("appointment_at","Appointment date/time","datetime",None),("reason","Reason","text",None),("status","Status","choice",["SCHEDULED","CONFIRMED","COMPLETED","CANCELLED","NO_SHOW"]),("notes","Notes","memo",None)]),
        ("Medical records",records,[("patient_id","Patient ID","int",None),("doctor_id","Doctor ID","int",None),("appointment_id","Appointment ID (optional)","int",None),("recorded_at","Recorded at","datetime",None),("chief_complaint","Chief complaint","text",None),("clinical_notes","Clinical notes","memo",None),("diagnosis_code","Diagnosis code","text",None)]),
        ("Prescriptions",prescriptions,[("patient_id","Patient ID","int",None),("doctor_id","Doctor ID","int",None),("medical_record_id","Medical record ID","int",None),("prescribed_at","Prescribed at","date",None),("notes","Notes","memo",None),("status","Status","choice",["ACTIVE","COMPLETED","CANCELLED"])]),
        ("Laboratory",labs,[("patient_id","Patient ID","int",None),("doctor_id","Doctor ID","int",None),("medical_record_id","Medical record ID","int",None),("test_name","Test name","text",None),("requested_at","Requested at","date",None),("status","Status","choice",["REQUESTED","IN_PROGRESS","COMPLETED","CANCELLED"]),("result_summary","Result summary","memo",None)]),
        ("Inventory",inventory,[("item_code","Item code","text",None),("item_name","Item name","text",None),("category","Category","text",None),("quantity_on_hand","Quantity","int",None),("reorder_level","Reorder level","int",None),("unit","Unit","text",None),("expiry_date","Expiry date","date",None),("unit_cost","Unit cost","money",None)]),
        ("Invoices",invoices,[("invoice_number","Invoice number","text",None),("patient_id","Patient ID","int",None),("issue_date","Issue date","date",None),("due_date","Due date","date",None),("status","Status","choice",["UNPAID","PARTIAL","PAID","VOID"]),("notes","Notes","memo",None)])]
        for name,repo,fields in defs: self.tabs.addTab(DataTab(name,repo,fields),name)
        self.tabs.currentChanged.connect(lambda i:self.dash.refresh() if i==0 else None)
        self.setCentralWidget(central)
        self.setStyleSheet("QMainWindow,QWidget{background:#F4F7FB;color:#243447} QTabBar::tab{background:#DCE7F1;padding:9px} QTabBar::tab:selected{background:#123B63;color:white} QPushButton{background:#123B63;color:white;padding:7px;border-radius:4px} QLineEdit,QTextEdit,QDateEdit,QDateTimeEdit,QComboBox,QSpinBox,QDoubleSpinBox{background:white;padding:6px;border:1px solid #CBD5E1}")
