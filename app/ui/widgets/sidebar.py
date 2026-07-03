from PySide6.QtWidgets import (
    QFrame,
    QPushButton,
    QVBoxLayout,
)


class Sidebar(QFrame):
    def __init__(self):
        super().__init__()

        self.setFixedWidth(220)

        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(8)

        botones = [
            "🏠 Dashboard",
            "💰 Ingresos",
            "💸 Gastos",
            "💳 Tarjetas",
            "🎯 Metas",
            "📊 Estadísticas",
            "⚙ Configuración"
        ]

        for texto in botones:
            boton = QPushButton(texto)
            boton.setMinimumHeight(45)
            layout.addWidget(boton)

        layout.addStretch()

        self.setLayout(layout)