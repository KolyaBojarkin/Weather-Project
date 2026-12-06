from PyQt6.QtWidgets import QFrame

from .styles import PANEL_STYLE


class WeatherPanels:
    def __init__(self, parent):

        self.top_panel = QFrame(parent)
        self.top_panel.setGeometry(295, 10, 595, 28)
        self.top_panel.setStyleSheet(PANEL_STYLE)

        self.middle_panel = QFrame(parent)
        self.middle_panel.setGeometry(295, 60, 595, 235)
        self.middle_panel.setStyleSheet(PANEL_STYLE)

        self.bottom_panel = QFrame(parent)
        self.bottom_panel.setGeometry(295, 305, 595, 290)
        self.bottom_panel.setStyleSheet(PANEL_STYLE)