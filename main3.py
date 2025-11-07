# main.py
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel
from t4_searchinput import SearchInput
import sys

app = QApplication(sys.argv)

# Ventana principal
w = QWidget()
w.setWindowTitle("Buscador con contador")

layout = QVBoxLayout(w)

# Instanciar el buscador
s = SearchInput()

# Etiqueta de contador
lbl = QLabel("0 caracteres")

# Conectar señal de texto cambiado al contador
s.text.textChanged.connect(lambda t: lbl.setText(f"{len(t)} caracteres"))

# Añadir al layout
layout.addWidget(s)
layout.addWidget(lbl)

# Mostrar ventana
w.show()
app.exec()
