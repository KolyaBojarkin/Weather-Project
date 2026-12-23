from pathlib import Path

from PyQt6.QtCore import QDate, QLocale, Qt, QTime, QTimer
from PyQt6.QtGui import QColor, QFont, QPainter, QPen, QPixmap
from PyQt6.QtWidgets import QFrame, QLabel, QLineEdit


ASSETS = Path(__file__).resolve().parent.parent / "assets"


class Clock(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.time = QTime.currentTime()
        self.text_color = QColor("#F8FAEE")
        self.tick_color = QColor(248, 250, 238, 100)

    def set_time(self, time: QTime):
        self.time = time
        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        center_x = self.width() / 2
        center_y = self.height() / 2

        painter.setPen(
            QPen(
                self.tick_color,
                2,
                Qt.PenStyle.SolidLine,
                Qt.PenCapStyle.RoundCap,
            )
        )

        for i in range(12):
            painter.save()
            painter.translate(center_x, center_y)
            painter.rotate(i * 30)
            painter.drawLine(0, -48, 0, -54)
            painter.restore()

        painter.setPen(self.text_color)

        font = QFont("Arial", 16)
        painter.setFont(font)

        painter.drawText(
            self.rect(),
            Qt.AlignmentFlag.AlignCenter,
            self.time.toString("HH:mm"),
        )

        painter.end()


class Panels:
    def __init__(self, parent):
        self.current_city_time_str = None

        self.top_panel = QFrame(parent)
        self.top_panel.setGeometry(295, 10, 595, 40)

        self.settings = QLabel(" Налаштування", self.top_panel)
        self.settings.setGeometry(15, 5, 200, 30)

        self.search = QLineEdit(self.top_panel)
        self.search.setGeometry(365, 5, 215, 30)
        self.search.setPlaceholderText("⌕  Пошук")

        self.middle_left_panel = QFrame(parent)
        self.middle_left_panel.setGeometry(295, 60, 292, 235)

        self.location = QLabel(
            "➤  Поточна позиція",
            self.middle_left_panel,
        )
        self.location.setGeometry(15, 10, 260, 25)

        self.city = QLabel("Дніпро", self.middle_left_panel)
        self.city.setGeometry(0, 48, 292, 45)
        self.city.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.weather_icon = QLabel(self.middle_left_panel)
        self.weather_icon.setGeometry(55, 90, 90, 90)
        self.weather_icon.setStyleSheet(
            "background: transparent; border: none;"
        )

        pixmap = QPixmap(str(ASSETS / "02d.png"))

        if not pixmap.isNull():
            self.weather_icon.setPixmap(
                pixmap.scaled(
                    85,
                    85,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )

        self.temperature = QLabel("11°", self.middle_left_panel)
        self.temperature.setGeometry(135, 90, 120, 70)

        self.description = QLabel(
            "Хмарно",
            self.middle_left_panel,
        )
        self.description.setGeometry(0, 165, 292, 25)
        self.description.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.min_max = QLabel(
            "Макс.: 11°   Мін.: 0°",
            self.middle_left_panel,
        )
        self.min_max.setGeometry(0, 195, 292, 25)
        self.min_max.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.middle_right_panel = QFrame(parent)
        self.middle_right_panel.setGeometry(598, 60, 292, 235)

        self.today = QLabel("Сьогодні", self.middle_right_panel)
        self.today.setGeometry(15, 10, 260, 25)

        self.locale = QLocale(QLocale.Language.Ukrainian)

        self.day = QLabel(
            self.locale.toString(
                QDate.currentDate(),
                "dddd",
            ).capitalize(),
            self.middle_right_panel,
        )
        self.day.setGeometry(15, 65, 130, 30)

        self.date = QLabel(
            QDate.currentDate().toString("dd.MM.yyyy"),
            self.middle_right_panel,
        )
        self.date.setGeometry(145, 65, 135, 30)
        self.date.setAlignment(Qt.AlignmentFlag.AlignRight)

        self.clock = Clock(self.middle_right_panel)
        self.clock.setGeometry(85, 100, 122, 122)

        self.timer = QTimer(parent)
        self.timer.timeout.connect(self.update_clock)
        self.timer.start(1000)

        # Почасовой прогноз
        self.forecast_panel = QFrame(parent)
        self.forecast_panel.setGeometry(295, 305, 595, 130)

        self.forecast_title = QLabel(
            "Хмарна погода до кінця дня",
            self.forecast_panel,
        )
        self.forecast_title.setGeometry(15, 8, 565, 25)

        self.forecast_line = QFrame(self.forecast_panel)
        self.forecast_line.setGeometry(15, 35, 565, 1)

        self.forecast_left_arrow = QLabel(
            "‹",
            self.forecast_panel,
        )
        self.forecast_left_arrow.setGeometry(5, 65, 20, 25)
        self.forecast_left_arrow.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.forecast_right_arrow = QLabel(
            "›",
            self.forecast_panel,
        )
        self.forecast_right_arrow.setGeometry(570, 65, 20, 25)
        self.forecast_right_arrow.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        forecast_data = [
            ("Зараз", "02d.png", "11°"),
            ("16", "02d.png", "10°"),
            ("17", "03d.png", "8°"),
            ("17:40", "01d.png", "Захід сонця"),
            ("18", "03d.png", "5°"),
            ("19", "04d.png", "4°"),
            ("20", "04d.png", "3°"),
            ("21", "04d.png", "3°"),
            ("22", "03n.png", "0°"),
            ("23", "03n.png", "0°"),
        ]

        self.forecast_times = []
        self.forecast_icons = []
        self.forecast_temperatures = []

        for i, (hour, icon, temperature) in enumerate(forecast_data):
            x = 25 + i * 55

            time_label = QLabel(
                hour,
                self.forecast_panel,
            )
            time_label.setGeometry(x, 43, 55, 22)
            time_label.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            icon_label = QLabel(self.forecast_panel)
            icon_label.setGeometry(x + 10, 66, 35, 30)
            icon_label.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            pixmap = QPixmap(str(ASSETS / icon))

            if not pixmap.isNull():
                icon_label.setPixmap(
                    pixmap.scaled(
                        32,
                        32,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation,
                    )
                )

            temperature_label = QLabel(
                temperature,
                self.forecast_panel,
            )
            temperature_label.setGeometry(x - 5, 99, 65, 22)
            temperature_label.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            self.forecast_times.append(time_label)
            self.forecast_icons.append(icon_label)
            self.forecast_temperatures.append(temperature_label)

        self.apply_theme(True)

    @staticmethod
    def parse_qtime(time_value) -> QTime:
        if isinstance(time_value, QTime):
            return time_value

        if isinstance(time_value, str):
            parsed = QTime.fromString(
                time_value.strip(),
                "HH:mm",
            )

            if parsed.isValid():
                return parsed

            parsed_h = QTime.fromString(
                time_value.strip(),
                "H:mm",
            )

            if parsed_h.isValid():
                return parsed_h

        return QTime.currentTime()

    def update_clock(self):
        if self.current_city_time_str:
            self.clock.set_time(
                self.parse_qtime(self.current_city_time_str)
            )
        else:
            self.clock.set_time(QTime.currentTime())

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

        if dark_theme:
            self.top_panel.setStyleSheet(
                f"""
                background: {top};
                border-radius: 12px;
                """
            )
        else:
            self.top_panel.setStyleSheet(
                """
                background: qlineargradient(
                    x1: 0, y1: 0, x2: 1, y2: 0,
                    stop: 0 rgba(192, 187, 91, 0.35),
                    stop: 1 rgba(239, 222, 89, 0.65)
                );
                border-radius: 12px;
                """
            )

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

        self.forecast_panel.setStyleSheet(
            f"""
            background-color: {bottom};
            border-radius: 12px;
            """
        )

        self.forecast_title.setStyleSheet(
            f"""
            color: {text};
            background: transparent;
            font-size: 14px;
            """
        )

        self.forecast_line.setStyleSheet(
            f"""
            background-color: {muted_text};
            border: none;
            """
        )

        for label in self.forecast_times + self.forecast_temperatures:
            label.setStyleSheet(
                f"""
                color: {text};
                background: transparent;
                font-size: 13px;
                """
            )

        for label in self.forecast_icons:
            label.setStyleSheet(
                "background: transparent; border: none;"
            )

        self.forecast_left_arrow.setStyleSheet(
            f"""
            color: {text};
            background: transparent;
            font-size: 20px;
            """
        )

        self.forecast_right_arrow.setStyleSheet(
            f"""
            color: {text};
            background: transparent;
            font-size: 20px;
            """
        )

        self.clock.setStyleSheet(
            f"""
            background-color: {clock};
            border-radius: 61px;
            """
        )

        self.clock.text_color = QColor(text)
        self.clock.tick_color = QColor(248, 250, 238, 100)
        self.clock.update()

        self.search.setStyleSheet(
            f"""
            background-color: {search};
            color: {search_text};
            border: none;
            border-radius: 6px;
            padding-left: 8px;
            """
        )

        for widget in [
            self.settings,
            self.location,
            self.city,
            self.temperature,
            self.description,
            self.today,
            self.day,
            self.date,
        ]:
            widget.setStyleSheet(
                f"""
                color: {text};
                background: transparent;
                font-size: 15px;
                """
            )

        self.min_max.setStyleSheet(
            f"""
            color: {muted_text};
            background: transparent;
            font-size: 13px;
            """
        )

        self.city.setStyleSheet(
            f"""
            color: {text};
            background: transparent;
            font-size: 30px;
            """
        )

        self.temperature.setStyleSheet(
            f"""
            color: {text};
            background: transparent;
            font-size: 55px;
            """
        )

    def update_city(self, city_data):
        city, temperature, time, weather, maximum, minimum = city_data

        self.current_city_time_str = time
        self.clock.set_time(self.parse_qtime(time))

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
            "Ясно": "01d",
        }

        icon = icons.get(weather, "03d")
        pixmap = QPixmap(str(ASSETS / f"{icon}.png"))

        if not pixmap.isNull():
            self.weather_icon.setPixmap(
                pixmap.scaled(
                    85,
                    85,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )
