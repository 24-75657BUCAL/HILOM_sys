import sys, random, os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QTextEdit, QLineEdit,
    QVBoxLayout, QHBoxLayout, QFrame, QMessageBox, QGraphicsDropShadowEffect
)
from PyQt5.QtGui import QFont, QPixmap, QColor, QPainter, QBrush
from PyQt5.QtCore import Qt, QDate, QTimer, QPointF

class Petal:
    """Floating petal for animation."""
    def __init__(self, x, y, size, speed):
        self.pos = QPointF(x, y)
        self.size = size
        self.speed = speed
        self.angle = random.uniform(0, 360)

    def fall(self, max_width, max_height):
        self.pos.setY(self.pos.y() + self.speed)
        self.pos.setX(self.pos.x() + 0.5 * random.choice([-1,1]))
        self.angle += 2
        if self.pos.y() > max_height:
            self.pos.setY(-10)
            self.pos.setX(random.randint(0, max_width))

class JournalScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HILOM Journal")
        self.setGeometry(100, 100, 1200, 700)

        # Load background safely
        image_path = os.path.join(os.getcwd(), "cherry-blossom-tree-thumb.jpg")
        self.background = QPixmap(image_path)
        if self.background.isNull():
            print("Background image failed to load!")

        # Petals
        self.petals = [Petal(random.randint(0, 1200), random.randint(0, 700), random.randint(10, 20), random.uniform(1, 3)) for _ in range(20)]
        self.timer = QTimer()
        self.timer.timeout.connect(self.update)
        self.timer.start(50)  # 20 FPS

        self.setup_ui()

    def setup_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # ---------------- Sidebar ----------------
        sidebar = QFrame()
        sidebar.setFixedWidth(230)
        sidebar.setStyleSheet("background-color: #D6F3ED; border-top-right-radius: 30px; border-bottom-right-radius: 30px;")
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(20, 30, 20, 30)
        sidebar_layout.setSpacing(18)

        buttons = ["Home", "Journal", "Recommend", "Appointment", "Favorite", "History", "Profile"]
        for btn_name in buttons:
            btn = QPushButton(btn_name)
            btn.setFixedHeight(48)
            btn.setStyleSheet(
                "QPushButton {border: none; text-align: left; padding-left: 12px; font-size: 17px; background: transparent;} "
                "QPushButton:hover {background-color: #BEE7E0; border-radius: 10px; font-weight: bold;}"
            )
            if btn_name == "Journal":
                btn.setStyleSheet(
                    "QPushButton {border: none; text-align: left; padding-left: 12px; font-size: 17px; "
                    "background-color: #BEE7E0; font-weight: bold; border-radius: 10px;}"
                )
            sidebar_layout.addWidget(btn)
        sidebar_layout.addStretch()

        logo = QLabel("🍃 HILOM")
        logo.setFont(QFont("Arial", 15, QFont.Bold))
        logo.setAlignment(Qt.AlignCenter)
        sidebar_layout.addWidget(logo)

        main_layout.addWidget(sidebar)

        # ---------------- Main Content ----------------
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(40, 40, 40, 40)
        content_layout.setSpacing(25)

        header = QLabel("JOURNAL")
        header.setFont(QFont("Arial", 30, QFont.Bold))
        header.setStyleSheet("color: white;")  # text-shadow not supported in PyQt
        content_layout.addWidget(header)

        # ---------------- Journal Card ----------------
        journal_card = QFrame()
        journal_card.setStyleSheet("background-color: rgba(255,255,255,0.35); border-radius: 20px;")
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(25)
        shadow.setXOffset(0)
        shadow.setYOffset(3)
        shadow.setColor(QColor(0,0,0,70))
        journal_card.setGraphicsEffect(shadow)

        journal_layout = QVBoxLayout(journal_card)
        journal_layout.setContentsMargins(25, 25, 25, 25)
        journal_layout.setSpacing(15)

        today = QDate.currentDate().toString("MM/dd/yyyy")
        self.date_field = QLineEdit(today)
        self.date_field.setReadOnly(True)
        self.date_field.setFont(QFont("Arial", 12))
        journal_layout.addWidget(QLabel("DATE"))
        journal_layout.addWidget(self.date_field)

        self.title_field = QLineEdit()
        self.title_field.setPlaceholderText("Title....")
        self.title_field.setFont(QFont("Arial", 12))
        journal_layout.addWidget(QLabel("Title (Optional)"))
        journal_layout.addWidget(self.title_field)

        self.feel_field = QLineEdit()
        self.feel_field.setPlaceholderText("Feel ....")
        self.feel_field.setFont(QFont("Arial", 12))
        journal_layout.addWidget(QLabel("Feel (Optional)"))
        journal_layout.addWidget(self.feel_field)

        # Emoji buttons
        emoji_layout = QHBoxLayout()
        emoji_map = {"🙂": "Happy", "😢": "Sad", "😭": "Crying", "😐": "Neutral", "😔": "Disappointed"}
        for emoji, feel in emoji_map.items():
            btn = QPushButton(emoji)
            btn.setFont(QFont("Arial", 22))
            btn.setFixedSize(55,55)
            btn.setStyleSheet("border:none;")
            btn.clicked.connect(lambda checked, f=feel: self.set_feel(f))
            emoji_layout.addWidget(btn)
        journal_layout.addLayout(emoji_layout)

        # Main text
        journal_layout.addWidget(QLabel("What's on your mind?"))
        self.main_text = QTextEdit()
        self.main_text.setPlaceholderText("Write here....")
        self.main_text.setFont(QFont("Arial", 12))
        journal_layout.addWidget(self.main_text)

        # Action buttons
        action_layout = QHBoxLayout()
        action_layout.addStretch()
        save_btn = QPushButton("SAVE AS 💾")
        save_btn.setStyleSheet("background-color:#a0d5c5; border-radius:12px; padding:6px 18px;")
        save_btn.clicked.connect(self.save_journal)
        delete_btn = QPushButton("DELETE 🗑️")
        delete_btn.setStyleSheet("background-color:#f48a8a; border-radius:12px; padding:6px 18px;")
        delete_btn.clicked.connect(self.clear_journal)
        action_layout.addWidget(save_btn)
        action_layout.addWidget(delete_btn)
        journal_layout.addLayout(action_layout)

        content_layout.addWidget(journal_card)
        main_layout.addLayout(content_layout)

    def set_feel(self, feel):
        self.feel_field.setText(feel)

    def save_journal(self):
        date = self.date_field.text()
        title = self.title_field.text()
        feel = self.feel_field.text()
        content = self.main_text.toPlainText()
        if not content.strip():
            QMessageBox.warning(self, "Warning", "You cannot save an empty journal!")
            return
        QMessageBox.information(self, "Saved!", f"Journal saved!\n\nDate: {date}\nFeel: {feel}\nTitle: {title}")

    def clear_journal(self):
        self.title_field.clear()
        self.feel_field.clear()
        self.main_text.clear()

    # -------------------- Paint background and petals ----------------
    def paintEvent(self, event):
        painter = QPainter(self)
        if not self.background.isNull():
            scaled_bg = self.background.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
            painter.drawPixmap(self.rect(), scaled_bg)

        brush = QBrush(QColor(255, 192, 203, 180))
        painter.setBrush(brush)
        painter.setPen(Qt.NoPen)

        for petal in self.petals:
            painter.save()
            painter.translate(petal.pos)
            painter.rotate(petal.angle)
            w = int(petal.size)
            h = int(petal.size / 2)
            x = int(-w/2)
            y = int(-h/2)
            painter.drawEllipse(x, y, w, h)
            painter.restore()
            petal.fall(self.width(), self.height())

        super().paintEvent(event)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = JournalScreen()
    window.show()
    sys.exit(app.exec_())
