
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QFrame, QWidget, QScrollArea, QVBoxLayout

from .city_card import CityCard
from .cities import cities


class CityList(QFrame):
    city_selected = pyqtSignal(tuple)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setGeometry(10, 10, 275, 600)
        self.setStyleSheet("""
            background-color: #79B9D2;
            border-radius: 12px;
        """)

        self.scroll_area = QScrollArea(self)
        self.scroll_area.setGeometry(10, 10, 255, 580)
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
        self.cards_layout.setSpacing(10)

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

        self.select_city(0)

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
