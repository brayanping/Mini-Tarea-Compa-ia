# t4_searchinput.py
from PySide6.QtWidgets import QWidget, QHBoxLayout, QLineEdit, QToolButton

class SearchInput(QWidget):
    def __init__(self):
        super().__init__()

        # Layout horizontal
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)  # sin márgenes

        # Campo de texto
        self.text = QLineEdit(placeholderText="Buscar…")

        # Botón para limpiar texto
        self.btn = QToolButton(text="✖")
        self.btn.setToolTip("Limpiar texto")
        self.btn.clicked.connect(self.text.clear)

        # Añadir al layout
        layout.addWidget(self.text)
        layout.addWidget(self.btn)
