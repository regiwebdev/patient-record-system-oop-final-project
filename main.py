import sys

from PyQt6.QtWidgets import QApplication, QDialog

from gui.connection_dialog import ConnectionDialog
from gui.main_window import MainWindow
from gui.styles import STYLE
from models.manager import RecordManager


def main():
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLE)

    dialog = ConnectionDialog()
    if dialog.exec() != QDialog.DialogCode.Accepted:
        return  # user cancelled

    manager = RecordManager(dialog.db)
    manager.load_from_db()

    window = MainWindow(manager)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
