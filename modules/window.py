from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QWidget, QFrame, QLabel, QScrollArea, QVBoxLayout, QPushButton


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Weather app")
        self.setFixedSize(900, 620)
        self.setStyleSheet("background-color: black;")

        self.left_panel = QFrame(self)
        self.left_panel.setGeometry(10, 10, 275, 600)
        self.left_panel.setStyleSheet("""
            background-color: #79B9D2;
            border-radius: 12px;
        """)

        self.scroll_area = QScrollArea(self.left_panel)
        self.scroll_area.setGeometry(10, 10, 255, 580)
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll_area.setStyleSheet("""
            border: none;
            background: transparent;
        """)

        self.scroll_content = QWidget()
        self.scroll_content.setStyleSheet("background: transparent;")

        self.cards_layout = QVBoxLayout(self.scroll_content)
        self.cards_layout.setContentsMargins(5, 5, 5, 5)
        self.cards_layout.setSpacing(10)

        cities = [
            ("Дніпро", "11°C", "15:24", "Переважно хмарно", "11°", "0°"),
            ("Київ", "14°C", "15:24", "Сонячно", "15°", "0°"),
            ("Братислава", "9°C", "14:24", "Хмарно", "12°", "3°"),
            ("Варшава", "15°C", "14:24", "Переважно сонячно", "17°", "8°"),
            ("Рим", "24°C", "14:24", "Ясно", "26°", "18°"),
            ("Лондон", "12°C", "13:24", "Хмарно", "14°", "7°"),
            ("Париж", "18°C", "14:24", "Сонячно", "20°", "12°")
        ]

        self.city_buttons = []
        self.city_labels = []

        for i, (city, temperature, time, weather, maximum, minimum) in enumerate(cities):
            card = QPushButton()
            card.setFixedSize(235, 140)
            card.setCheckable(True)

            card.setStyleSheet("""
                QPushButton {
                    background-color: #55A5C8;
                    border: 1px solid white;
                    border-radius: 12px;
                    text-align: left;
                }

                QPushButton:checked {
                    background-color: #347F9F;
                    border: 1px solid white;
                    border-radius: 12px;
                }
            """)

            city_label = QLabel(city, card)
            city_label.setGeometry(12, 12, 145, 35)
            city_label.setStyleSheet("""
                color: white;
                font-size: 18px;
                background: transparent;
                border: none;
            """)

            temperature_label = QLabel(temperature, card)
            temperature_label.setGeometry(165, 5, 65, 45)
            temperature_label.setStyleSheet("""
                color: white;
                font-size: 24px;
                background: transparent;
                border: none;
            """)

            time_label = QLabel(time, card)
            time_label.setGeometry(12, 48, 100, 25)
            time_label.setStyleSheet("""
                color: white;
                font-size: 18px;
                background: transparent;
                border: none;
            """)

            weather_label = QLabel(weather, card)
            weather_label.setGeometry(12, 82, 215, 25)
            weather_label.setStyleSheet("""
                color: white;
                font-size: 18px;
                background: transparent;
                border: none;
            """)

            max_label = QLabel("Макс.:" + maximum + "   Мін.:" + minimum, card)
            max_label.setGeometry(12, 110, 215, 25)
            max_label.setStyleSheet("""
                color: white;
                font-size: 18px;
                background: transparent;
                border: none;
            """)

            self.city_buttons.append(card)
            self.city_labels.append(city_label)

            card.clicked.connect(
                lambda checked, index=i: self.select_city(index)
            )

            self.cards_layout.addWidget(card)

        self.cards_layout.addStretch()
        self.scroll_area.setWidget(self.scroll_content)

        self.select_city(0)

        panel_style = """
            background-color: salmon;
            border: 5px solid salmon;
        """

        self.top_panel = QFrame(self)
        self.top_panel.setGeometry(295, 10, 595, 28)
        self.top_panel.setStyleSheet(panel_style)

        self.middle_panel = QFrame(self)
        self.middle_panel.setGeometry(295, 60, 595, 235)
        self.middle_panel.setStyleSheet(panel_style)

        self.bottom_panel = QFrame(self)
        self.bottom_panel.setGeometry(295, 305, 595, 290)
        self.bottom_panel.setStyleSheet(panel_style)

    def select_city(self, index):
        for i in range(len(self.city_buttons)):
            self.city_buttons[i].setChecked(i == index)

            if i == index:
                self.city_labels[i].setText(
                    "➤  " + self.city_labels[i].text().replace("➤  ", "")
                )
            else:
                self.city_labels[i].setText(
                    self.city_labels[i].text().replace("➤  ", "")
                )


app = QApplication([])
window = WeatherApp()
window.show()