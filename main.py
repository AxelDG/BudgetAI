import sys

from PySide6.QtWidgets import QApplication

from app.ui.windows.main_window import MainWindow


app = QApplication(sys.argv)

window = MainWindow()
window.show()

sys.exit(app.exec())