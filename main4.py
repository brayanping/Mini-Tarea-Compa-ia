# main.py
import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QTabWidget, QWidget,
    QVBoxLayout, QLabel, QStatusBar
)
from PySide6.QtGui import QIcon

from t2_moneylineedit import MoneyLineEdit
from t3_batterywidget import BatteryWidget
from t4_searchinput import SearchInput
from PySide6.QtWidgets import QCheckBox

# Cargamos recursos (icono)
import resources_rc


class CustomWidgetsCompany(QMainWindow):
    def __init__(self):
        super().__init__()

        # --- Ventana principal ---
        self.setWindowTitle("Custom Widgets Company")
        self.setWindowIcon(QIcon(":/icons/company.png"))
        self.resize(500, 400)

        # --- QTabWidget central ---
        tabs = QTabWidget()
        self.setCentralWidget(tabs)

        # ===== Pestaña 1: Switch =====
        tab1 = QWidget()
        v1 = QVBoxLayout(tab1)
        chk = QCheckBox("OFF")
        chk.setStyleSheet("""
        QCheckBox::indicator { width: 46px; height: 24px; }
        QCheckBox::indicator:unchecked { border-radius: 12px; background:#ccc; }
        QCheckBox::indicator:checked { border-radius: 12px; background:#2ecc71; }
        """)
        chk.toggled.connect(lambda s: chk.setText("ON" if s else "OFF"))
        v1.addWidget(QLabel("Interruptor personalizado:"))
        v1.addWidget(chk)
        tabs.addTab(tab1, "Switch")

        # ===== Pestaña 2: MoneyLineEdit =====
        tab2 = QWidget()
        v2 = QVBoxLayout(tab2)
        txt = MoneyLineEdit()
        lbl = QLabel("Valor: 0.00 €")
        txt.valueChanged.connect(lambda v: lbl.setText(f"Valor: {v:.2f} €"))
        v2.addWidget(QLabel("Entrada numérica personalizada:"))
        v2.addWidget(txt)
        v2.addWidget(lbl)
        tabs.addTab(tab2, "Money Input")

        # ===== Pestaña 3: BatteryWidget =====
        tab3 = QWidget()
        v3 = QVBoxLayout(tab3)
        from PySide6.QtWidgets import QSlider
        from PySide6.QtCore import Qt
        battery = BatteryWidget()
        slider = QSlider(Qt.Horizontal)
        slider.setRange(0, 100)
        slider.setValue(50)
        slider.valueChanged.connect(battery.setLevel)
        v3.addWidget(QLabel("Nivel de batería:"))
        v3.addWidget(battery)
        v3.addWidget(slider)
        tabs.addTab(tab3, "Batería")

        # ===== Pestaña 4: SearchInput =====
        tab4 = QWidget()
        v4 = QVBoxLayout(tab4)
        search = SearchInput()
        lbl2 = QLabel("0 caracteres")
        search.text.textChanged.connect(lambda t: lbl2.setText(f"{len(t)} caracteres"))
        v4.addWidget(QLabel("Buscador personalizado:"))
        v4.addWidget(search)
        v4.addWidget(lbl2)
        tabs.addTab(tab4, "Buscador")

        # ===== Barra de estado =====
        status = QStatusBar()
        status.showMessage("Listo")
        self.setStatusBar(status)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = CustomWidgetsCompany()
    win.show()
    sys.exit(app.exec())
