from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
)

from app.ui.pages.dashboard_page import DashboardPage
from app.ui.widgets.sidebar import Sidebar


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("BudgetAI")
        self.resize(1300, 750)

        # Estilo de la aplicación
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1E1E2E;
            }

            QFrame {
                background-color: #2A2D3A;
            }

            QPushButton {
                background-color: #2A2D3A;
                color: white;
                border: none;
                padding: 12px;
                text-align: left;
                font-size: 15px;
                border-radius: 8px;
            }

            QPushButton:hover {
                background-color: #3D4358;
            }

            QLabel {
                color: white;
            }
        """)

        # Widget central
        central = QWidget()
        self.setCentralWidget(central)

        # Layout principal
        layout = QHBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        central.setLayout(layout)

        # Menú lateral
        menu = Sidebar()

        # Contenido principal
        contenido = DashboardPage()

        # Agregar widgets al layout
        layout.addWidget(menu)
        layout.addWidget(contenido)