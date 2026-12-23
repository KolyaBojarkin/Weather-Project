
from PyQt6.QtWidgets import QPushButton, QLabel
from PyQt6.QtCore import Qt


class CityCard(QPushButton):
    def __init__(
        self,
        city,
        temperature,
        time,
        weather,
        maximum,
        minimum,
    ):
        super().__init__()

        self.setFixedSize(255, 78)
        self.setCheckable(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        self.city_label = QLabel(city, self)
        self.city_label.setGeometry(8, 5, 160, 25)

        self.temperature_label = QLabel(temperature, self)
        self.temperature_label.setGeometry(185, 0, 62, 38)
        self.temperature_label.setAlignment(
            Qt.AlignmentFlag.AlignRight |
            Qt.AlignmentFlag.AlignVCenter
        )

        self.time_label = QLabel(time, self)
        self.time_label.setGeometry(8, 30, 100, 16)

        self.weather_label = QLabel(weather, self)
        self.weather_label.setGeometry(8, 54, 145, 18)

        self.max_label = QLabel(
            f"Макс.:{maximum}   Мін.:{minimum}",
            self,
        )
        self.max_label.setGeometry(145, 54, 102, 18)
        self.max_label.setAlignment(
            Qt.AlignmentFlag.AlignRight |
            Qt.AlignmentFlag.AlignVCenter
        )

        self.apply_theme(False)

    def apply_theme(self, dark_theme):
        if dark_theme:
            background = "transparent"
            selected = "rgba(0, 0, 0, 0.18)"
            border = "rgba(255, 255, 255, 0.16)"
            text = "#FFFFFF"
            muted = "#D5DDE0"

        else:
            background = "transparent"
            selected = "rgba(0, 0, 0, 0.16)"
            border = "rgba(232, 238, 192, 0.25)"
            text = "#F7F9EC"
            muted = "#E3E9C6"

        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {background};
                border: none;
                border-bottom: 1px solid {border};
                border-radius: 0px;
                text-align: left;
            }}

            QPushButton:checked {{
                background-color: {selected};
                border: none;
                border-bottom: 1px solid {border};
                border-radius: 0px;
            }}
        """)

        self.city_label.setStyleSheet(f"""
            color: {text};
            background: transparent;
            font-size: 17px;
        """)

        self.temperature_label.setStyleSheet(f"""
            color: {text};
            background: transparent;
            font-size: 32px;
        """)

        self.time_label.setStyleSheet(f"""
            color: {muted};
            background: transparent;
            font-size: 10px;
        """)

        self.weather_label.setStyleSheet(f"""
            color: {text};
            background: transparent;
            font-size: 10px;
        """)

        self.max_label.setStyleSheet(f"""
            color: {muted};
            background: transparent;
            font-size: 9px;
        """)
