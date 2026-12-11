from pathlib import Path

from PyQt6.QtWidgets import QFrame, QLabel, QLineEdit
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt, QDate, QTime

ASSETS = Path(__file__).resolve().parent.parent / "assets"


class Panels:
    def __init__(self, parent):

        # Верхняя панель
        self.top_panel = QFrame(parent)
        self.top_panel.setGeometry(295, 10, 595, 40)
        self.top_panel.setStyleSheet(
            "background-color: #78BBD0; border-radius: 12px;"
        )

        self.settings = QLabel("⚙  Налаштування", self.top_panel)
        self.settings.setGeometry(15, 5, 200, 30)

        self.search = QLineEdit(self.top_panel)
        self.search.setGeometry(365, 5, 215, 30)
        self.search.setPlaceholderText("Пошук")
        self.search.setStyleSheet(
            "background-color: #559DBA; color: white;"
            "border: none; border-radius: 6px; padding-left: 8px;"
        )

        # Левая панель
        self.middle_left_panel = QFrame(parent)
        self.middle_left_panel.setGeometry(295, 60, 292, 235)
        self.middle_left_panel.setStyleSheet(
            "background-color: #A2CFDE; border-radius: 12px;"
        )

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

        # Правая панель
        self.middle_right_panel = QFrame(parent)
        self.middle_right_panel.setGeometry(598, 60, 292, 235)
        self.middle_right_panel.setStyleSheet(
            "background-color: #559DBA; border-radius: 12px;"
        )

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
        self.clock.setStyleSheet(
            "background-color: #387F9D; border-radius: 55px;"
        )

        self.clock_label = QLabel(
            QTime.currentTime().toString("HH:mm"), self.clock
        )
        self.clock_label.setGeometry(0, 32, 122, 40)
        self.clock_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Нижняя панель
        self.bottom_panel = QFrame(parent)
        self.bottom_panel.setGeometry(295, 305, 595, 290)
        self.bottom_panel.setStyleSheet(
            "background-color: #A2CFDE; border-radius: 12px;"
        )

        self.forecast_title = QLabel(
            "Хмарна погода до кінця дня", self.bottom_panel
        )
        self.forecast_title.setGeometry(15, 10, 560, 25)

        times = ["Зараз", "16", "17", "18", "19", "20"]
        icons = ["02d", "02d", "03d", "04d", "05d", "01n"]

        for i in range(6):
            x = 12 + i * 96

            time = QLabel(times[i], self.bottom_panel)
            time.setGeometry(x, 65, 75, 25)
            time.setAlignment(Qt.AlignmentFlag.AlignCenter)

            icon = QLabel(self.bottom_panel)
            icon.setGeometry(x + 5, 110, 65, 65)

            pixmap = QPixmap(str(ASSETS / f"{icons[i]}.png"))
            if not pixmap.isNull():
                icon.setPixmap(
                    pixmap.scaled(55, 55, Qt.AspectRatioMode.KeepAspectRatio)
                )

        # Общий стиль текста
        for widget in [
            self.settings, self.location, self.city,
            self.temperature, self.description, self.min_max,
            self.today, self.day, self.date,
            self.clock_label, self.forecast_title
        ]:
            widget.setStyleSheet(
                "color: white; background: transparent; font-size: 15px;"
            )

        self.city.setStyleSheet(
            "color: white; background: transparent; font-size: 30px;"
        )

        self.temperature.setStyleSheet(
            "color: white; background: transparent; font-size: 55px;"
        )

        self.clock_label.setStyleSheet(
            "color: white; background: transparent; font-size: 24px;"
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

