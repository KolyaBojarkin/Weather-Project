
from pathlib import Path

from PyQt6.QtWidgets import QFrame, QLabel, QLineEdit
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt, QDate, QTime

ASSETS = Path(__file__).resolve().parent.parent / "assets"


class Panels:
    def __init__(self, parent):

        self.top_panel = QFrame(parent)
        self.top_panel.setGeometry(295, 10, 595, 40)

        self.settings = QLabel(" Налаштування", self.top_panel)
        self.settings.setGeometry(15, 5, 200, 30)

        self.search = QLineEdit(self.top_panel)
        self.search.setGeometry(365, 5, 215, 30)
        self.search.setPlaceholderText("⌕  Пошук")

        self.middle_left_panel = QFrame(parent)
        self.middle_left_panel.setGeometry(295, 60, 292, 235)

        self.location = QLabel("➤  Поточна позиція", self.middle_left_panel)
        self.location.setGeometry(15, 10, 260, 25)

        self.city = QLabel("Дніпро", self.middle_left_panel)
        self.city.setGeometry(0, 48, 292, 45)
        self.city.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.weather_icon = QLabel(self.middle_left_panel)
        self.weather_icon.setGeometry(65, 95, 65, 65)

        pixmap = QPixmap(str(ASSETS / "02d.png"))
        if not pixmap.isNull():
            self.weather_icon.setPixmap(
                pixmap.scaled(60, 60, Qt.AspectRatioMode.KeepAspectRatio)
            )

        self.temperature = QLabel("11°", self.middle_left_panel)
        self.temperature.setGeometry(135, 90, 120, 70)

        self.description = QLabel("Хмарно", self.middle_left_panel)
        self.description.setGeometry(0, 165, 292, 25)
        self.description.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.min_max = QLabel("Макс.: 11°   Мін.: 0°", self.middle_left_panel)
        self.min_max.setGeometry(0, 195, 292, 25)
        self.min_max.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.middle_right_panel = QFrame(parent)
        self.middle_right_panel.setGeometry(598, 60, 292, 235)

        self.today = QLabel("Сьогодні", self.middle_right_panel)
        self.today.setGeometry(15, 10, 260, 25)

        self.day = QLabel(
            QDate.currentDate().toString("dddd"),
            self.middle_right_panel
        )
        self.day.setGeometry(15, 65, 130, 30)

        self.date = QLabel(
            QDate.currentDate().toString("dd.MM.yyyy"),
            self.middle_right_panel
        )
        self.date.setGeometry(145, 65, 135, 30)
        self.date.setAlignment(Qt.AlignmentFlag.AlignRight)

        self.clock = QFrame(self.middle_right_panel)
        self.clock.setGeometry(85, 110, 122, 110)

        self.clock_label = QLabel(
            QTime.currentTime().toString("HH:mm"), self.clock
        )
        self.clock_label.setGeometry(0, 32, 122, 40)
        self.clock_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.bottom_panel = QFrame(parent)
        self.bottom_panel.setGeometry(295, 305, 595, 290)

        self.apply_theme(True)

    def apply_theme(self, dark_theme):

        if dark_theme:
            top = "#343D45"
            left = "#394751"
            right = "#293740"
            bottom = "#343D45"
            clock = "#202A32"
            text = "white"
            muted_text = "white"
            search = "#465661"
            search_text = "white"

        else:
            top = "rgba(220, 211, 104, 0.45)"
            left = "rgba(150, 159, 98, 0.65)"
            right = "rgba(190, 183, 93, 0.48)"
            bottom = "#A6B165"
            clock = "rgba(105, 112, 65, 0.55)"
            text = "#F8FAEE"
            muted_text = "#E3E9C6"
            search = "rgba(133, 132, 55, 0.35)"
            search_text = "#F8FAEE"

        self.top_panel.setStyleSheet(
            f"""
            background: {top};
            border-radius: 12px;
            """
        )

        if not dark_theme:
            self.top_panel.setStyleSheet("""
                background: qlineargradient(
                    x1: 0, y1: 0, x2: 1, y2: 0,
                    stop: 0 rgba(192, 187, 91, 0.35),
                    stop: 1 rgba(239, 222, 89, 0.65)
                );
                border-radius: 12px;
            """)

        self.middle_left_panel.setStyleSheet(
            f"""
            background-color: {left};
            border-radius: 12px;
            """
        )

        self.middle_right_panel.setStyleSheet(
            f"""
            background-color: {right};
            border-radius: 12px;
            """
        )

        self.bottom_panel.setStyleSheet(
            f"background-color: {bottom}; border-radius: 12px;"
        )

        self.clock.setStyleSheet(
            f"background-color: {clock}; border-radius: 55px;"
        )

        self.search.setStyleSheet(
            f"background-color: {search}; color: {search_text};"
            "border: none; border-radius: 6px; padding-left: 8px;"
        )

        for widget in [
            self.settings, self.location, self.city,
            self.temperature, self.description,
            self.today, self.day, self.date, self.clock_label
        ]:
            widget.setStyleSheet(
                f"color: {text}; background: transparent; font-size: 15px;"
            )

        self.min_max.setStyleSheet(
            f"color: {muted_text}; background: transparent; font-size: 13px;"
        )

        self.city.setStyleSheet(
            f"color: {text}; background: transparent; font-size: 30px;"
        )

        self.temperature.setStyleSheet(
            f"color: {text}; background: transparent; font-size: 55px;"
        )

        self.clock_label.setStyleSheet(
            f"color: {text}; background: transparent; font-size: 24px;"
        )

    def update_city(self, city_data):
        city, temperature, time, weather, maximum, minimum = city_data

        self.city.setText(city)
        self.temperature.setText(temperature.replace("C", ""))
        self.description.setText(weather)

        self.min_max.setText(
            f"Макс.: {maximum}   Мін.: {minimum}"
        )

        icons = {
            "Переважно хмарно": "02d",
            "Сонячно": "01d",
            "Хмарно": "03d",
            "Переважно сонячно": "02d",
            "Ясно": "01d"
        }

        icon = icons.get(weather, "03d")
        pixmap = QPixmap(str(ASSETS / f"{icon}.png"))

        if not pixmap.isNull():
            self.weather_icon.setPixmap(
                pixmap.scaled(
                    60, 60,
                    Qt.AspectRatioMode.KeepAspectRatio
                )
            )
