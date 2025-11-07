# main.py
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel
from t2_moneylineedit import MoneyLineEdit
import sys

app = QApplication(sys.argv)

# Ventana principal
w = QWidget()
w.setWindowTitle("Prueba MoneyLineEdit")
layout = QVBoxLayout(w)

# Crear los widgets
txt = MoneyLineEdit()
lbl = QLabel("Valor:")

# Conectar señal -> actualizar etiqueta
txt.valueChanged.connect(lambda v: lbl.setText(f"Valor: {v:.2f} €"))

# Agregar al layout
layout.addWidget(txt)
layout.addWidget(lbl)

# Mostrar ventana
w.show()
app.exec()
