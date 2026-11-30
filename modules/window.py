from PyQt6.QtWidgets import QApplication, QWidget, QFrame, QLabel, QScrollArea, QVBoxLayout

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Weather app")
        self.setFixedSize(900, 620)
        self.setStyleSheet("background-color: black;")
        self.left_panel = QFrame(self)
        self.left_panel.setGeometry(10, 10, 275, 600)
        self.left_panel.setStyleSheet("background-color: slategray;")
        self.scroll_area = QScrollArea(self.left_panel)
        self.scroll_area.setGeometry(10, 10, 255, 580)
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setStyleSheet("border: none;")
        self.scroll_content = QWidget()
        self.cards_layout = QVBoxLayout(self.scroll_content)
        self.cards_layout.setContentsMargins(5, 5, 5, 5)
        self.cards_layout.setSpacing(10)
        cities = [
            ("Дніпро", "11°C"),
            ("Київ", "14°C"),
            ("Братислава", "9°C"),
            ("Варшава", "15°C"),
            ("Рим", "24°C"),
            ("Лондон", "12°C"),
            ("Париж", "18°C")
        ]
        for city, temperature in cities:
            card = QFrame()
            card.setFixedSize(235, 55)
            card.setStyleSheet("""
                background-color: #536f68;
                border-radius: 8px;
            """)
            city_label = QLabel(city, card)
            city_label.setGeometry(10, 10, 140, 35)
            city_label.setStyleSheet("""
                color: white;
                font-size: 18px;
                background: transparent;
            """)
            temperature_label = QLabel(temperature, card)
            temperature_label.setGeometry(175, 5, 50, 40)
            temperature_label.setStyleSheet("""
                color: white;
                font-size: 24px;
                background: transparent;
            """)
            self.cards_layout.addWidget(card)
        self.cards_layout.addStretch()
        self.scroll_area.setWidget(self.scroll_content)
        self.top_panel = QFrame(self)
        self.top_panel.setGeometry(295, 10, 595, 28)
        self.top_panel.setStyleSheet("border: 5px solid salmon;")
        self.middle_panel = QFrame(self)
        self.middle_panel.setGeometry(295, 60, 595, 235)
        self.middle_panel.setStyleSheet("border: 5px solid salmon;")
        self.bottom_panel = QFrame(self)
        self.bottom_panel.setGeometry(295, 305, 595, 290)
        self.bottom_panel.setStyleSheet("border: 5px solid salmon;")


app = QApplication([])
window = WeatherApp()
window.show()