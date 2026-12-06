from PyQt6.QtWidgets import (QDialog, QDialogButtonBox, QFormLayout, QLineEdit,
                             QMessageBox)

from database.db import Database


class ConnectionDialog(QDialog):
    """Login window like pgAdmin / DBeaver. Keeps the open connection in self.db."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Connect to PostgreSQL")
        self.setMinimumWidth(350)
        self.db = None

        self.host = QLineEdit("localhost")
        self.port = QLineEdit("5432")
        self.dbname = QLineEdit("patient_records")
        self.user = QLineEdit("postgres")
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.EchoMode.Password)

        form = QFormLayout(self)
        form.addRow("Host", self.host)
        form.addRow("Port", self.port)
        form.addRow("Database", self.dbname)
        form.addRow("Username", self.user)
        form.addRow("Password", self.password)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok |
                                   QDialogButtonBox.StandardButton.Cancel)
        buttons.button(QDialogButtonBox.StandardButton.Ok).setText("Connect")
        buttons.accepted.connect(self.try_connect)
        buttons.rejected.connect(self.reject)
        form.addRow(buttons)
        self.password.setFocus()

    def try_connect(self):
        try:
            self.db = Database(self.host.text().strip(), self.port.text().strip(),
                               self.dbname.text().strip(), self.user.text().strip(),
                               self.password.text())
            self.db.init_schema()
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, "Connection failed", str(e))
