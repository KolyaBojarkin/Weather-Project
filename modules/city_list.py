from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QFrame, QWidget, QScrollArea, QVBoxLayout, QPushButton

from .city_card import CityCard
from .cities import cities


class CityList(QFrame):
    city_selected = pyqtSignal(tuple)
    theme_changed = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)

        self.dark_theme = False

        self.setGeometry(10, 10, 275, 600)

        self.theme_button = QPushButton("☾", self)
        self.theme_button.setGeometry(225, 12, 30, 20)
        self.theme_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.theme_button.clicked.connect(self.toggle_theme)

        self.scroll_area = QScrollArea(self)
        self.scroll_area.setGeometry(10, 35, 255, 555)
        self.scroll_area.setWidgetResizable(True)

        self.scroll_area.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        self.scroll_area.setStyleSheet("""
            border: none;
            background: transparent;
        """)

        self.scroll_content = QWidget()
        self.scroll_content.setStyleSheet("background: transparent;")

        self.cards_layout = QVBoxLayout(self.scroll_content)
        self.cards_layout.setContentsMargins(5, 5, 5, 5)
        self.cards_layout.setSpacing(5)

        self.city_cards = []

        for i, city_data in enumerate(cities):
            card = CityCard(*city_data)

            card.clicked.connect(
                lambda checked, index=i: self.select_city(index)
            )

            self.city_cards.append(card)
            self.cards_layout.addWidget(card)

        self.cards_layout.addStretch()
        self.scroll_area.setWidget(self.scroll_content)

        self.apply_theme(False)
        self.select_city(0)

    def toggle_theme(self):
        self.dark_theme = not self.dark_theme
        self.apply_theme(self.dark_theme)
        self.theme_changed.emit()

    def apply_theme(self, dark_theme):
        self.dark_theme = dark_theme

        if dark_theme:
            self.setStyleSheet("""
                QFrame {
                    background-color: #394751;
                    border-radius: 12px;
                }
            """)

            self.theme_button.setText("☼")
            self.theme_button.setStyleSheet("""
                QPushButton {
                    background-color: #26343D;
                    color: white;
                    border: none;
                    border-radius: 10px;
                    font-size: 13px;
                }
            """)

        else:
            self.setStyleSheet("""
                QFrame {
                    background: qlineargradient(
                        x1: 0, y1: 0, x2: 1, y2: 1,
                        stop: 0 #89936C,
                        stop: 0.5 #718D83,
                        stop: 1 #6CA8A8
                    );
                    border-radius: 12px;
                }
            """)

            self.theme_button.setText("☾")
            self.theme_button.setStyleSheet("""
                QPushButton {
                    background-color: rgba(240, 241, 190, 0.75);
                    color: #3C4522;
                    border: none;
                    border-radius: 10px;
                    font-size: 13px;
                }
            """)

        for card in self.city_cards:
            card.apply_theme(dark_theme)

    def select_city(self, index):
        for i in range(len(self.city_cards)):
            self.city_cards[i].setChecked(i == index)

            if i == index:
                self.city_cards[i].city_label.setText(
                    "➤  " + cities[i][0]
                )
            else:
                self.city_cards[i].city_label.setText(cities[i][0])

        self.city_selected.emit(cities[index])
