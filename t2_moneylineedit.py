# t2_moneylineedit.py
from PySide6.QtWidgets import QLineEdit
from PySide6.QtCore import Signal

class MoneyLineEdit(QLineEdit):
    # señal personalizada que emite un float
    valueChanged = Signal(float)

    def __init__(self, parent=None):
        super().__init__(parent)
        # conecta la señal del texto a nuestro método
        self.textChanged.connect(self.on_text_changed)

    def on_text_changed(self, txt):
        """Convierte el texto a número y emite valueChanged"""
        try:
            val = float(txt.replace(",", "."))  # permite 1,23 o 1.23
            self.valueChanged.emit(val)
        except:
            # si no es número, ignoramos el error
            pass
