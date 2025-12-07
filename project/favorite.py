import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout,
    QFrame, QListWidget, QListWidgetItem, QStackedLayout
)
from PyQt5.QtGui import QFont, QColor, QPalette
from PyQt5.QtCore import Qt

class FavoriteScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HiLOOM - Favorite Section")
        self.setGeometry(100, 100, 1000, 600)
        self.setStyleSheet("background-color: #f5d0e0;")  # soft pink background

        self.main_layout = QHBoxLayout(self)

        # Sidebar
        self.sidebar = QFrame(self)
        self.sidebar.setFixedWidth(200)
        self.sidebar.setStyleSheet("background-color: #e0a0c0;")  # slightly darker pink
        self.sidebar_layout = QVBoxLayout(self.sidebar)
        self.sidebar_layout.setAlignment(Qt.AlignTop)

        menu_items = ["Home", "Journal", "Recommend", "Appointment", "Favorite", "History", "Profile"]
        for item in menu_items:
            button = QPushButton(item)
            button.setFont(QFont("Arial", 12))
            button.setFixedHeight(40)
            if item == "Favorite":
                button.setStyleSheet("background-color: black; color: white; font-weight: bold;")
            else:
                button.setStyleSheet("background-color: transparent; color: white;")
            self.sidebar_layout.addWidget(button)

        self.sidebar_layout.addStretch()
        brand_label = QLabel("HiLOOM")
        brand_label.setFont(QFont("Arial", 14, QFont.Bold))
        brand_label.setStyleSheet("color: white;")
        brand_label.setAlignment(Qt.AlignCenter)
        self.sidebar_layout.addWidget(brand_label)

        self.main_layout.addWidget(self.sidebar)

        # Main Content
        self.content_area = QFrame(self)
        self.content_area.setStyleSheet(
            "background-color: white; border-radius: 20px;")
        self.content_layout = QVBoxLayout(self.content_area)
        self.content_layout.setContentsMargins(20, 20, 20, 20)
        self.content_layout.setSpacing(20)

        # Screen title
        title = QLabel("Favorite")
        title.setFont(QFont("Arial", 20, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: white;")
        self.content_layout.addWidget(title)

        # Tabs
        self.tab_layout = QHBoxLayout()
        self.tabs = {}
        tab_names = ["Music", "Video", "Journal"]
        for tab in tab_names:
            btn = QPushButton(tab)
            btn.setFont(QFont("Arial", 12))
            btn.setCheckable(True)
            if tab == "Music":  # Default active tab
                btn.setChecked(True)
                btn.setStyleSheet("background-color: black; color: white; border-radius: 5px;")
            else:
                btn.setStyleSheet("background-color: lightgray; color: black; border-radius: 5px;")
            btn.clicked.connect(lambda checked, t=tab: self.select_tab(t))
            self.tabs[tab] = btn
            self.tab_layout.addWidget(btn)
        self.content_layout.addLayout(self.tab_layout)

        # Placeholder content
        self.placeholder = QLabel("No content loaded yet")
        self.placeholder.setFont(QFont("Arial", 14))
        self.placeholder.setAlignment(Qt.AlignCenter)
        self.placeholder.setStyleSheet("color: gray;")
        self.content_layout.addWidget(self.placeholder, 1)  # expand vertically

        self.main_layout.addWidget(self.content_area)

    def select_tab(self, tab_name):
        for name, btn in self.tabs.items():
            if name == tab_name:
                btn.setStyleSheet("background-color: black; color: white; border-radius: 5px;")
                btn.setChecked(True)
            else:
                btn.setStyleSheet("background-color: lightgray; color: black; border-radius: 5px;")
                btn.setChecked(False)
        self.placeholder.setText(f"No content loaded yet for {tab_name}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FavoriteScreen()
    window.show()
    sys.exit(app.exec_())
