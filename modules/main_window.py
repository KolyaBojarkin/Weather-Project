from PyQt6.QtWidgets import QWidget

from .city_list import CityList
from .panels import Panels


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Weather app")
        self.setFixedSize(900, 620)

        self.city_list = CityList(self)
        self.panels = Panels(self)

        self.city_list.city_selected.connect(
            self.panels.update_city
        )

        self.city_list.theme_changed.connect(
            self.apply_theme
        )

        self.apply_theme()

    def apply_theme(self):
        self.dark_theme = self.city_list.dark_theme

        if self.dark_theme:
            self.setStyleSheet("background-color: #15191D;")
        else:
            self.setStyleSheet("""
                QWidget {
                    background-color: qlineargradient(
                        x1: 0, y1: 0, x2: 1, y2: 1,
                        stop: 0 #6A7C76,
                        stop: 0.45 #A7B473,
                        stop: 1 #E2DF82
                    );
                }
            """)

        self.panels.apply_theme(self.dark_theme)


window = WeatherApp()