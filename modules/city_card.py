from PyQt6.QtWidgets import QPushButton, QLabel


class CityCard(QPushButton):
    def __init__(self, city, temperature, time, weather, maximum, minimum):
        super().__init__()

        self.setFixedSize(235, 140)
        self.setCheckable(True)

        self.city_label = QLabel(city, self)
        self.city_label.setGeometry(12, 12, 145, 35)

        self.temperature_label = QLabel(temperature, self)
        self.temperature_label.setGeometry(165, 5, 65, 45)

        self.time_label = QLabel(time, self)
        self.time_label.setGeometry(12, 48, 100, 25)

        self.weather_label = QLabel(weather, self)
        self.weather_label.setGeometry(12, 82, 215, 25)

        self.max_label = QLabel(
            "Макс.:" + maximum + "   Мін.:" + minimum, self
        )
        self.max_label.setGeometry(12, 110, 215, 25)

        self.labels = [
            self.city_label,
            self.temperature_label,
            self.time_label,
            self.weather_label,
            self.max_label
        ]

        self.apply_theme(True)

    def apply_theme(self, dark_theme):
        if dark_theme:
            background = "#394751"
            selected = "#263E4A"
            border = "#60727C"
            text = "#FFFFFF"
            muted = "#FFFFFF"

        else:
            background = "rgba(104, 116, 72, 0.45)"
            selected = "#95A262"
            border = "rgba(232, 238, 192, 0.45)"
            text = "#F7F9EC"
            muted = "#DCE3BE"

        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {background};
                border: 1px solid {border};
                border-radius: 13px;
            }}

            QPushButton:checked {{
                background-color: {selected};
                border: 1.5px solid #E5ECC2;
            }}
        """)

        for label in [self.city_label, self.weather_label]:
            label.setStyleSheet(
                f"color: {text}; background: transparent; font-size: 15px;"
            )

        for label in [self.time_label, self.max_label]:
            label.setStyleSheet(
                f"color: {muted}; background: transparent; font-size: 13px;"
            )

        self.temperature_label.setStyleSheet(
            f"color: {text}; background: transparent; font-size: 25px;"
        )