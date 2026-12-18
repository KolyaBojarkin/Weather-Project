
from PyQt6.QtWidgets import QPushButton, QLabel
from PyQt6.QtCore import Qt


class CityCard(QPushButton):
    def __init__(self, city, temperature, time, weather, maximum, minimum):
        super().__init__()

        self.setFixedSize(235, 70)
        self.setCheckable(True)

        self.city_label = QLabel(city, self)
        self.city_label.setGeometry(8, 3, 145, 22)

        self.temperature_label = QLabel(temperature, self)
        self.temperature_label.setGeometry(165, 0, 65, 30)
        self.temperature_label.setAlignment(
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )

        self.time_label = QLabel(time, self)
        self.time_label.setGeometry(8, 23, 100, 17)

        self.weather_label = QLabel(weather, self)
        self.weather_label.setGeometry(8, 43, 125, 20)

        self.max_label = QLabel(
            "Макс.:" + maximum + "   Мін.:" + minimum, self
        )
        self.max_label.setGeometry(125, 43, 105, 20)
        self.max_label.setAlignment(Qt.AlignmentFlag.AlignRight)

        self.apply_theme(True)

    def apply_theme(self, dark_theme):
        if dark_theme:
            background = "#394751"
            selected = "#263E4A"
            border = "#60727C"
            text = "#FFFFFF"
            muted = "#FFFFFF"

        else:
            background = "rgba(104, 116, 72, 0.30)"
            selected = "rgba(145, 157, 99, 0.65)"
            border = "rgba(232, 238, 192, 0.20)"
            text = "#F7F9EC"
            muted = "#E3E9C6"

        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {background};
                border: 1px solid {border};
                border-radius: 9px;
                text-align: left;
            }}

            QPushButton:checked {{
                background-color: {selected};
                border: 1.5px solid #E5ECC2;
            }}
        """)

        for label in [self.city_label, self.weather_label]:
            label.setStyleSheet(
                f"color: {text}; background: transparent; font-size: 13px;"
            )

        for label in [self.time_label, self.max_label]:
            label.setStyleSheet(
                f"color: {muted}; background: transparent; font-size: 9px;"
            )

        self.temperature_label.setStyleSheet(
            f"color: {text}; background: transparent; font-size: 23px;"
        )
