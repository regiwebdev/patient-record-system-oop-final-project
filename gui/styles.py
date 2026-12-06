# Dark navy theme: calm, low-glare, professional
STYLE = """
QWidget { background-color: #1B2230; color: #E2E8F0;
          font-family: 'Segoe UI'; font-size: 13px; }

QTabWidget::pane { border: none; background: #1B2230; top: -1px; }
QTabWidget::tab-bar { left: 16px; }
QTabBar::tab { background: #1B2230; color: #8E9BB0; padding: 10px 26px;
               margin-right: 2px; border: none;
               border-bottom: 3px solid transparent; }
QTabBar::tab:selected { color: #FFFFFF; background: #1B2230;
                        border-bottom: 3px solid #4A90D9; font-weight: 600; }
QTabBar::tab:hover:!selected { color: #E2E8F0; background: #222B3A; }

QLineEdit, QComboBox { background: #2A3446; color: #E2E8F0;
                       border: 1px solid #3A4659; border-radius: 4px;
                       padding: 7px 10px;
                       selection-background-color: #3D6EA8; }
QLineEdit:focus, QComboBox:focus { border: 1px solid #4A90D9; }
QComboBox QAbstractItemView { background: #2A3446; color: #E2E8F0;
    border: 1px solid #3A4659;
    selection-background-color: #3D6EA8; selection-color: #FFFFFF; }

QPushButton { background: #3D6EA8; color: #FFFFFF; border: none;
              border-radius: 4px; padding: 9px 20px; font-weight: 600; }
QPushButton:hover { background: #4A7FBF; }
QPushButton:pressed { background: #335B8C; }
QPushButton#Delete { background: #A94442; }
QPushButton#Delete:hover { background: #BE5250; }
QPushButton#Clear { background: #3A4659; color: #D5DCE7; }
QPushButton#Clear:hover { background: #475469; }

QTableWidget { background: #222B3A; alternate-background-color: #1F2735;
               color: #E2E8F0; border: 1px solid #2F3A4D;
               gridline-color: #2F3A4D;
               selection-background-color: #2F4A6B; selection-color: #FFFFFF; }
QHeaderView::section { background: #151B27; color: #B6C2D4; padding: 9px;
                       border: none; border-bottom: 2px solid #4A90D9;
                       font-weight: 600; }
QTableCornerButton::section { background: #151B27; border: none; }

QScrollBar:vertical { background: #1B2230; width: 12px; margin: 0; }
QScrollBar::handle:vertical { background: #3A4659; border-radius: 5px;
                              min-height: 30px; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
QScrollBar:horizontal { background: #1B2230; height: 12px; margin: 0; }
QScrollBar::handle:horizontal { background: #3A4659; border-radius: 5px;
                                min-width: 30px; }
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal { width: 0; }


QLabel { background: transparent; }
QLabel#FieldLabel { color: #9FB0C6; font-size: 12px; font-weight: 600; }
QLabel#Title { color: #FFFFFF; font-size: 20px; font-weight: 700; }
QLabel#ListTitle { color: #E2E8F0; font-size: 14px; font-weight: 600; }
QLabel#Subtitle { color: #8E9BB0; font-size: 12px; }
QWidget#Header { background: #151B27; border-bottom: 2px solid #4A90D9; }

QGroupBox { background: #222B3A; border: 1px solid #2F3A4D; border-radius: 6px;
            margin-top: 14px; padding: 18px 14px 10px 14px;
            font-weight: 600; color: #B6C2D4; }
QGroupBox::title { subcontrol-origin: margin; subcontrol-position: top left;
                   left: 14px; padding: 0 6px; background: transparent; }

QMessageBox, QDialog { background: #222B3A; }

QLabel { background: transparent; }
QLabel#FieldLabel { color: #8E9BB0; font-size: 12px; font-weight: 600; }
QLabel#CardTitle { color: #FFFFFF; font-size: 15px; font-weight: 600; }
QLabel#AppTitle { color: #FFFFFF; font-size: 20px; font-weight: 700; }
QLabel#AppSubtitle { color: #8E9BB0; font-size: 12px; }
QFrame#Card { background: #222B3A; border: 1px solid #2F3A4D; border-radius: 8px; }
QFrame#Header { background: #151B27; border-bottom: 1px solid #2F3A4D; }
QStatusBar { background: #151B27; color: #8E9BB0; }
QPushButton#Update { background: #2F4A6B; }
QPushButton#Update:hover { background: #3B5B82; }

"""
