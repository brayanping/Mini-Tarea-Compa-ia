# main.py
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QSlider
from PySide6.QtCore import Qt
from t3_batterywidget import BatteryWidget
import sys

app = QApplication(sys.argv)

# Ventana principal
w = QWidget()
w.setWindowTitle("Battery Widget Demo")
layout = QVBoxLayout(w)

# Crear batería y slider
battery = BatteryWidget()
slider = QSlider(Qt.Horizontal)
slider.setRange(0, 100)
slider.setValue(50)

# Conectar slider con el widget
slider.valueChanged.connect(battery.setLevel)

# Añadir al layout
layout.addWidget(battery)
layout.addWidget(slider)

# Mostrar
w.show()
app.exec()
