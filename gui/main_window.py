from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QAbstractItemView, QComboBox, QGridLayout, QGroupBox,
                             QHBoxLayout, QHeaderView, QLabel, QLineEdit, QMainWindow,
                             QMessageBox, QPushButton, QTableWidget, QTableWidgetItem,
                             QTabWidget, QVBoxLayout, QWidget)

from models.appointment import Appointment
from models.doctor import Doctor
from models.patient import Patient

BLOOD_GROUPS = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]


class FormGrid(QGridLayout):
    """Two-column form: each field has a small caption above its input."""

    def __init__(self, columns=2):
        super().__init__()
        self.columns = columns
        self.count = 0
        self.setHorizontalSpacing(24)
        self.setVerticalSpacing(14)
        for c in range(columns):
            self.setColumnStretch(c, 1)

    def addRow(self, label, widget):
        box = QVBoxLayout()
        box.setSpacing(5)
        caption = QLabel(label)
        caption.setObjectName("FieldLabel")
        box.addWidget(caption)
        box.addWidget(widget)
        row, col = divmod(self.count, self.columns)
        self.addLayout(box, row, col)
        self.count += 1


class CrudTab(QWidget):
    """Base tab: a details card (form + buttons), a search box and a table.
    Subclasses (inheritance) fill in the form, the table and the actions."""

    headers = []
    form_title = "Details"
    list_name = "Records"

    def __init__(self, manager):
        super().__init__()
        self.manager = manager
        self.inputs = {}
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(10)

        # --- details card: two columns of fields, buttons on the right ---
        card = QGroupBox(self.form_title)
        card_layout = QVBoxLayout(card)
        grid = QGridLayout()
        grid.setHorizontalSpacing(20)
        grid.setVerticalSpacing(8)
        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)
        grid.setColumnStretch(2, 1)
        self.build_form(grid)
        card_layout.addLayout(grid)

        buttons = QHBoxLayout()
        buttons.addStretch()
        for text, slot in (("Add", self.add), ("Update", self.update),
                           ("Delete", self.delete), ("Clear", self.clear_form)):
            btn = QPushButton(text)
            btn.setObjectName(text)
            btn.setMinimumWidth(110)
            btn.clicked.connect(slot)
            buttons.addWidget(btn)
        card_layout.addLayout(buttons)
        layout.addWidget(card)

        # --- list title and search box ---
        list_row = QHBoxLayout()
        self.list_title = QLabel(self.list_name)
        self.list_title.setObjectName("ListTitle")
        self.search = QLineEdit()
        self.search.setPlaceholderText("Search...")
        self.search.setMaximumWidth(280)
        self.search.textChanged.connect(self.filter_rows)
        list_row.addWidget(self.list_title)
        list_row.addStretch()
        list_row.addWidget(self.search)
        layout.addLayout(list_row)

        # --- table ---
        self.table = QTableWidget(0, len(self.headers))
        self.table.setHorizontalHeaderLabels(self.headers)
        self.table.setAlternatingRowColors(True)
        self.table.verticalHeader().setVisible(False)
        self.table.verticalHeader().setDefaultSectionSize(34)
        self.table.setShowGrid(False)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setDefaultAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        self.table.itemSelectionChanged.connect(self.on_select)
        self.table.setMinimumHeight(220)
        layout.addWidget(self.table, 1)  # table gets all the spare height
        self.refresh()

    # ----- helpers -----
    def add_field(self, form, key, label, widget=None):
        """Label above the input, placed in a 2-column grid."""
        if widget is None:
            widget = QLineEdit()
        self.inputs[key] = widget
        cell = QVBoxLayout()
        cell.setSpacing(4)
        caption = QLabel(label)
        caption.setObjectName("FieldLabel")
        cell.addWidget(caption)
        cell.addWidget(widget)
        index = len(self.inputs) - 1
        form.addLayout(cell, index // 3, index % 3)

    def filter_rows(self, text):
        text = text.lower().strip()
        for r in range(self.table.rowCount()):
            cells = [self.table.item(r, c) for c in range(self.table.columnCount())]
            match = any(text in item.text().lower() for item in cells if item)
            self.table.setRowHidden(r, not match)

    def value(self, key):
        w = self.inputs[key]
        return w.currentText() if isinstance(w, QComboBox) else w.text().strip()

    def set_value(self, key, text):
        w = self.inputs[key]
        if isinstance(w, QComboBox):
            w.setCurrentText(text)
        else:
            w.setText(text)

    def selected_id(self):
        row = self.table.currentRow()
        return int(self.table.item(row, 0).text()) if row >= 0 else None

    def cell(self, key_col):
        return self.table.item(self.table.currentRow(), key_col).text()

    def fill_table(self, rows):
        self.table.setRowCount(0)
        for row in rows:
            r = self.table.rowCount()
            self.table.insertRow(r)
            for c, v in enumerate(row):
                self.table.setItem(r, c, QTableWidgetItem(str(v)))
        self.list_title.setText(f"{self.list_name} ({self.table.rowCount()})")
        self.filter_rows(self.search.text())

    def run(self, action):
        """Run an action, show errors in a message box, then refresh every tab."""
        try:
            action()
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))
            try:
                self.manager.reload()
            except Exception:
                pass
        self.window().refresh_all()

    def need_selection(self):
        sid = self.selected_id()
        if sid is None:
            QMessageBox.information(self, "Select a row", "Please select a row in the table first.")
        return sid

    def clear_form(self):
        for key in self.inputs:
            w = self.inputs[key]
            if isinstance(w, QLineEdit):
                w.clear()
        self.table.clearSelection()

    # ----- to be implemented by subclasses -----
    def build_form(self, form): raise NotImplementedError
    def refresh(self): raise NotImplementedError
    def on_select(self): pass
    def add(self): raise NotImplementedError
    def update(self): raise NotImplementedError
    def delete(self): raise NotImplementedError


class PatientTab(CrudTab):
    form_title = "Patient Details"
    list_name = "Registered Patients"
    headers = ["ID", "Name", "Phone", "Date of birth", "National ID", "Blood group"]

    def build_form(self, form):
        self.add_field(form, "name", "Name")
        self.add_field(form, "phone", "Phone")
        self.add_field(form, "dob", "Date of birth")
        self.inputs["dob"].setPlaceholderText("YYYY-MM-DD")
        self.add_field(form, "nid", "National ID")
        self.add_field(form, "bg", "Blood group", QComboBox())
        self.inputs["bg"].addItems(BLOOD_GROUPS)

    def refresh(self):
        self.fill_table([[p.patient_id, p.name, p.phone, p.date_of_birth, p.national_id,
                          p.blood_group] for p in self.manager.patients.values()])

    def on_select(self):
        if self.table.currentRow() < 0:
            return
        for key, col in (("name", 1), ("phone", 2), ("dob", 3), ("bg", 5)):
            self.set_value(key, self.cell(col))
        self.inputs["nid"].clear()
        self.inputs["nid"].setPlaceholderText("Leave blank to keep the current ID")

    def add(self):
        self.run(lambda: self.manager.add_patient(Patient(
            self.value("name"), self.value("phone"), self.value("dob"),
            self.value("nid"), self.value("bg"))))
        self.clear_form()

    def update(self):
        pid = self.need_selection()
        if pid is None:
            return
        fields = dict(name=self.value("name"), phone=self.value("phone"),
                      date_of_birth=self.value("dob"), blood_group=self.value("bg"))
        if self.value("nid"):
            fields["national_id"] = self.value("nid")
        self.run(lambda: self.manager.update_patient(pid, **fields))

    def delete(self):
        pid = self.need_selection()
        if pid is not None and QMessageBox.question(
                self, "Confirm", "Delete this patient and all their records?"
        ) == QMessageBox.StandardButton.Yes:
            self.run(lambda: self.manager.delete_patient(pid))
            self.clear_form()


class DoctorTab(CrudTab):
    form_title = "Doctor Details"
    list_name = "Registered Doctors"
    headers = ["ID", "Name", "Phone", "Date of birth", "Specialization", "Licence no."]

    def build_form(self, form):
        self.add_field(form, "name", "Name")
        self.add_field(form, "phone", "Phone")
        self.add_field(form, "dob", "Date of birth")
        self.inputs["dob"].setPlaceholderText("YYYY-MM-DD")
        self.add_field(form, "spec", "Specialization")
        self.add_field(form, "lic", "Licence no.")

    def refresh(self):
        self.fill_table([[d.doctor_id, d.name, d.phone, d.date_of_birth, d.specialization,
                          d.license_no] for d in self.manager.doctors.values()])

    def on_select(self):
        if self.table.currentRow() < 0:
            return
        for key, col in (("name", 1), ("phone", 2), ("dob", 3), ("spec", 4), ("lic", 5)):
            self.set_value(key, self.cell(col))

    def add(self):
        self.run(lambda: self.manager.add_doctor(Doctor(
            self.value("name"), self.value("phone"), self.value("dob"),
            self.value("spec"), self.value("lic"))))
        self.clear_form()

    def update(self):
        did = self.need_selection()
        if did is None:
            return
        self.run(lambda: self.manager.update_doctor(
            did, name=self.value("name"), phone=self.value("phone"),
            date_of_birth=self.value("dob"), specialization=self.value("spec"),
            license_no=self.value("lic")))

    def delete(self):
        did = self.need_selection()
        if did is not None and QMessageBox.question(
                self, "Confirm", "Delete this doctor and their appointments?"
        ) == QMessageBox.StandardButton.Yes:
            self.run(lambda: self.manager.delete_doctor(did))
            self.clear_form()


class AppointmentTab(CrudTab):
    form_title = "Appointment Details"
    list_name = "Appointments"
    headers = ["ID", "Patient", "Doctor", "Date", "Status"]

    def build_form(self, form):
        self.add_field(form, "patient", "Patient", QComboBox())
        self.add_field(form, "doctor", "Doctor", QComboBox())
        self.add_field(form, "date", "Date")
        self.inputs["date"].setPlaceholderText("YYYY-MM-DD")
        self.add_field(form, "status", "Status", QComboBox())
        self.inputs["status"].addItems(Appointment.VALID_STATUSES)

    def refresh(self):
        self.inputs["patient"].clear()
        for p in self.manager.patients.values():
            self.inputs["patient"].addItem(p.name, p.patient_id)
        self.inputs["doctor"].clear()
        for d in self.manager.doctors.values():
            self.inputs["doctor"].addItem(f"Dr. {d.name}", d.doctor_id)
        self.fill_table([[a.appointment_id, a.patient.name, f"Dr. {a.doctor.name}",
                          a.appointment_date, a.status]
                         for a in self.manager.appointments.values()])

    def on_select(self):
        if self.table.currentRow() >= 0:
            self.set_value("date", self.cell(3))
            self.set_value("status", self.cell(4))

    def add(self):
        pid, did = self.inputs["patient"].currentData(), self.inputs["doctor"].currentData()
        if pid is None or did is None:
            QMessageBox.information(self, "Missing data", "Add a patient and a doctor first.")
            return
        self.run(lambda: self.manager.add_appointment(
            pid, did, self.value("date"), self.value("status")))
        self.clear_form()

    def update(self):  # updates the status
        aid = self.need_selection()
        if aid is not None:
            self.run(lambda: self.manager.update_appointment_status(aid, self.value("status")))

    def delete(self):
        aid = self.need_selection()
        if aid is not None:
            self.run(lambda: self.manager.delete_appointment(aid))


class RecordTab(CrudTab):
    form_title = "Medical Record Details"
    list_name = "Medical Records"
    headers = ["ID", "Patient", "Date", "Diagnosis", "Treatment"]

    def build_form(self, form):
        self.add_field(form, "patient", "Patient", QComboBox())
        self.add_field(form, "diagnosis", "Diagnosis")
        self.add_field(form, "treatment", "Treatment")

    def refresh(self):
        self.inputs["patient"].clear()
        for p in self.manager.patients.values():
            self.inputs["patient"].addItem(p.name, p.patient_id)
        self.fill_table([[r.record_id, r.patient.name, r.date_created, r.diagnosis,
                          r.treatment] for r in self.manager.records.values()])

    def on_select(self):
        if self.table.currentRow() >= 0:
            self.set_value("diagnosis", self.cell(3))
            self.set_value("treatment", self.cell(4))

    def add(self):
        pid = self.inputs["patient"].currentData()
        if pid is None:
            QMessageBox.information(self, "Missing data", "Add a patient first.")
            return
        self.run(lambda: self.manager.add_record(
            pid, self.value("diagnosis"), self.value("treatment")))
        self.clear_form()

    def update(self):
        rid = self.need_selection()
        if rid is not None:
            self.run(lambda: self.manager.update_record(
                rid, self.value("diagnosis"), self.value("treatment")))

    def delete(self):
        rid = self.need_selection()
        if rid is not None:
            self.run(lambda: self.manager.delete_record(rid))
            self.clear_form()


class MainWindow(QMainWindow):
    def __init__(self, manager):
        super().__init__()
        self.setWindowTitle("Patient Record System")
        self.resize(1100, 760)
        self.tabs = [PatientTab(manager), DoctorTab(manager),
                     AppointmentTab(manager), RecordTab(manager)]
        tab_widget = QTabWidget()
        for tab, title in zip(self.tabs, ("Patients", "Doctors", "Appointments", "Medical Records")):
            tab_widget.addTab(tab, title)

        # header banner
        header = QWidget()
        header.setObjectName("Header")
        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(24, 16, 24, 14)
        header_layout.setSpacing(2)
        title = QLabel("Patient Record System")
        title.setObjectName("Title")
        subtitle = QLabel("Manage patients, doctors, appointments and medical records")
        subtitle.setObjectName("Subtitle")
        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)

        body = QWidget()
        body_layout = QVBoxLayout(body)
        body_layout.setContentsMargins(16, 12, 16, 16)
        body_layout.addWidget(tab_widget)

        central = QWidget()
        central_layout = QVBoxLayout(central)
        central_layout.setContentsMargins(0, 0, 0, 0)
        central_layout.setSpacing(0)
        central_layout.addWidget(header)
        central_layout.addWidget(body)
        self.setCentralWidget(central)

    def refresh_all(self):
        for tab in self.tabs:
            tab.refresh()
