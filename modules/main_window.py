from PyQt6.QtWidgets import QWidget

from .city_list import CityList
from .panels import WeatherPanels


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Weather app")
        self.setFixedSize(900, 620)
        self.setStyleSheet("background-color: black;")

        self.city_list = CityList(self)
        self.panels = WeatherPanels(self)


window = WeatherApp()