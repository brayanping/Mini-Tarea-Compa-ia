# t3_batterywidget.py
from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QColor, QBrush, QPen
from PySide6.QtCore import Qt

class BatteryWidget(QWidget):
    def __init__(self):
        super().__init__()
        self._level = 50  # nivel inicial
        self.setMinimumSize(150, 50)

    def setLevel(self, val):
        # limita entre 0 y 100, luego repinta
        self._level = max(0, min(100, val))
        self.update()

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.setPen(QPen(Qt.black, 2))

        # Dibuja el cuerpo de la batería
        p.drawRect(10, 10, 120, 30)

        # Determina color según nivel
        color = QColor("red") if self._level < 20 else QColor("green")
        p.setBrush(QBrush(color))

        # Dibuja el nivel (barra interna)
        p.drawRect(12, 12, int(1.16 * self._level), 26)

        # Dibuja el terminal de la batería
        p.setBrush(QBrush(Qt.black))
        p.drawRect(132, 18, 6, 14)
