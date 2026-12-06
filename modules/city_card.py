from PyQt6.QtWidgets import QPushButton, QLabel

from .styles import CARD_STYLE, LABEL_STYLE, TEMPERATURE_STYLE


class CityCard(QPushButton):
    def __init__(self, city, temperature, time, weather, maximum, minimum):
        super().__init__()

        self.setFixedSize(235, 140)
        self.setCheckable(True)
        self.setStyleSheet(CARD_STYLE)

        self.city_label = QLabel(city, self)
        self.city_label.setGeometry(12, 12, 145, 35)
        self.city_label.setStyleSheet(LABEL_STYLE)

        temperature_label = QLabel(temperature, self)
        temperature_label.setGeometry(165, 5, 65, 45)
        temperature_label.setStyleSheet(TEMPERATURE_STYLE)

        time_label = QLabel(time, self)
        time_label.setGeometry(12, 48, 100, 25)
        time_label.setStyleSheet(LABEL_STYLE)

        weather_label = QLabel(weather, self)
        weather_label.setGeometry(12, 82, 215, 25)
        weather_label.setStyleSheet(LABEL_STYLE)

        max_label = QLabel(
            "Макс.:" + maximum + "   Мін.:" + minimum, self
        )
        max_label.setGeometry(12, 110, 215, 25)
        max_label.setStyleSheet(LABEL_STYLE)