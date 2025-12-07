import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout,
    QFrame, QLineEdit, QStackedLayout
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

class ProfileSection(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HiLOOM - Profile Section")
        self.setGeometry(100, 100, 1000, 600)
        self.setStyleSheet("background-color: #f5d0e0;")  # cherry-blossom background

        self.main_layout = QHBoxLayout(self)

        # Sidebar
        self.sidebar = QFrame(self)
        self.sidebar.setFixedWidth(200)
        self.sidebar.setStyleSheet("background-color: #a0e0c0;")  # mint-green sidebar
        self.sidebar_layout = QVBoxLayout(self.sidebar)
        self.sidebar_layout.setAlignment(Qt.AlignTop)

        menu_items = ["Home", "Journal", "Recommend", "Appointment", "Favorite", "History", "Profile"]
        for item in menu_items:
            button = QPushButton(item)
            button.setFont(QFont("Arial", 12))
            button.setFixedHeight(40)
            if item == "Profile":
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

        # Main content area
        self.content_area = QFrame(self)
        self.content_area.setStyleSheet("background-color: white; border-radius: 20px;")
        self.content_layout = QVBoxLayout(self.content_area)
        self.content_layout.setContentsMargins(20, 20, 20, 20)

        # Screen title
        self.title_label = QLabel("Profile")
        self.title_label.setFont(QFont("Arial", 20, QFont.Bold))
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setStyleSheet("color: white;")
        self.content_layout.addWidget(self.title_label)

        # Stacked layout to switch between sub-screens
        self.stacked_layout = QStackedLayout()
        self.content_layout.addLayout(self.stacked_layout)

        # ---------------- Sub-screens first ---------------- #
        self.login_screen = self.create_login_screen()
        self.account_update_screen = self.create_account_update_screen()
        self.profile_info_screen = self.create_profile_info_screen()
        self.notification_screen = self.create_notification_screen()
        self.settings_menu = self.create_settings_menu()  # now safe to reference other screens

        # ---------------- Add screens to stacked layout ---------------- #
        self.stacked_layout.addWidget(self.login_screen)
        self.stacked_layout.addWidget(self.settings_menu)
        self.stacked_layout.addWidget(self.account_update_screen)
        self.stacked_layout.addWidget(self.profile_info_screen)
        self.stacked_layout.addWidget(self.notification_screen)

        # Start with login screen
        self.stacked_layout.setCurrentWidget(self.login_screen)

        self.main_layout.addWidget(self.content_area)

    # ---------------- Sub-screen creators ---------------- #

    def create_login_screen(self):
        screen = QFrame()
        layout = QVBoxLayout(screen)
        layout.setSpacing(15)

        logo = QLabel("HiLOOM 🍃")
        logo.setFont(QFont("Arial", 24, QFont.Bold))
        logo.setAlignment(Qt.AlignCenter)
        layout.addWidget(logo)

        name_input = QLineEdit()
        name_input.setPlaceholderText("Name")
        name_input.setStyleSheet("background-color: #eee; padding: 8px; border-radius: 8px;")
        layout.addWidget(name_input)

        password_input = QLineEdit()
        password_input.setPlaceholderText("Password")
        password_input.setEchoMode(QLineEdit.Password)
        password_input.setStyleSheet("background-color: #eee; padding: 8px; border-radius: 8px;")
        layout.addWidget(password_input)

        login_btn = QPushButton("Login")
        login_btn.setStyleSheet("background-color: black; color: white; padding: 10px; border-radius: 10px;")
        login_btn.clicked.connect(lambda: self.stacked_layout.setCurrentWidget(self.settings_menu))
        layout.addWidget(login_btn)

        layout.addStretch()
        return screen

    def create_settings_menu(self):
        screen = QFrame()
        layout = QVBoxLayout(screen)
        layout.setSpacing(15)

        title = QLabel("Settings")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Buttons for settings
        buttons_info = [("Account Login", self.account_update_screen),
                        ("Profile Info", self.profile_info_screen),
                        ("Notification", self.notification_screen)]
        for text, target_screen in buttons_info:
            btn = QPushButton(text)
            btn.setStyleSheet("background-color: #ccc; padding: 10px; border-radius: 10px;")
            btn.clicked.connect(lambda checked, screen=target_screen: self.stacked_layout.setCurrentWidget(screen))
            layout.addWidget(btn)

        next_btn = QPushButton("Next")
        next_btn.setStyleSheet("background-color: black; color: white; padding: 10px; border-radius: 10px;")
        layout.addWidget(next_btn)
        layout.addStretch()
        return screen

    def create_account_update_screen(self):
        screen = QFrame()
        layout = QVBoxLayout(screen)
        layout.setSpacing(10)

        title = QLabel("Account Login")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        layout.addWidget(title)

        fields = ["Change Name", "Change Password", "Verify Password"]
        for f in fields:
            line = QLineEdit()
            line.setPlaceholderText(f)
            line.setStyleSheet("background-color: #eee; padding: 8px; border-radius: 8px;")
            layout.addWidget(line)

        btn = QPushButton("Update Login")
        btn.setStyleSheet("background-color: black; color: white; padding: 8px; border-radius: 8px;")
        layout.addWidget(btn)
        layout.addStretch()
        return screen

    def create_profile_info_screen(self):
        screen = QFrame()
        layout = QVBoxLayout(screen)
        layout.setSpacing(10)

        title = QLabel("Profile Info")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        layout.addWidget(title)

        avatar = QLabel("👤 Default Avatar")
        avatar.setAlignment(Qt.AlignCenter)
        layout.addWidget(avatar)
        change_avatar_btn = QPushButton("Change Profile Pic")
        change_avatar_btn.setStyleSheet("background-color: #ccc; padding: 8px; border-radius: 8px;")
        layout.addWidget(change_avatar_btn)

        fields = ["Change Name", "Email", "Phone Number", "Birth", "Gender"]
        for f in fields:
            line = QLineEdit()
            line.setPlaceholderText(f)
            line.setStyleSheet("background-color: #eee; padding: 8px; border-radius: 8px;")
            layout.addWidget(line)

        update_btn = QPushButton("Update")
        update_btn.setStyleSheet("background-color: black; color: white; padding: 8px; border-radius: 8px;")
        layout.addWidget(update_btn)
        layout.addStretch()
        return screen

    def create_notification_screen(self):
        screen = QFrame()
        layout = QVBoxLayout(screen)
        layout.setSpacing(10)

        title = QLabel("Notification")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        layout.addWidget(title)

        placeholder = QLabel("No notification settings yet")
        placeholder.setAlignment(Qt.AlignCenter)
        placeholder.setStyleSheet("color: gray;")
        layout.addWidget(placeholder)
        layout.addStretch()
        return screen


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ProfileSection()
    window.show()
    sys.exit(app.exec_())
