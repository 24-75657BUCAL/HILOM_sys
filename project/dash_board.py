# hi loom_pyqt5_integrated_full.py
# Full HiLOOM PyQt5 demo with all pages (Profile, Appointment, History, etc.)
# NOTE: Requires PyQt5 and PyQtWebEngine.
# pip install PyQt5 PyQtWebEngine

# --- IMPORTS ---
import sys, random, os, webbrowser
from urllib.parse import quote_plus
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QPushButton, QLabel, QTextEdit, QLineEdit,
    QVBoxLayout, QHBoxLayout, QFrame, QStackedWidget, QGraphicsDropShadowEffect,
    QTabWidget, QGridLayout, QListWidget, QListWidgetItem, QMessageBox, QToolBar, QAction,
    QComboBox, QCalendarWidget, QStackedLayout, QSizePolicy
)
from PyQt5.QtGui import QFont, QPixmap, QPainter, QBrush, QColor
from PyQt5.QtCore import Qt, QDate, QTimer, QPointF, QUrl
from PyQt5.QtWebEngineWidgets import QWebEngineView



# ---------------- MOCK DATABASE & UTILITY ----------------
# NOTE: These mocks replace the actual MySQL connection code to allow the app to run standalone.
def save_appointment(info):
    """MOCK: Simulates saving a new appointment record."""
    QMessageBox.information(None, "MOCK Success!",
                            f"Appointment (MOCK) submitted successfully!\nSchedule: {info.get('schedule', 'N/A')} at {info.get('time_slot', 'N/A')}")


# --- Sample Data (For Appointment Flow) ---
HOSPITALS = [
    {"id": 1, "name": "South Haven Mental Wellness Center", "address": "Nasugbu, Batangas, Brgy Uno", "rating": 4.5,
     "distance": "1.8 km"},
    {"id": 2, "name": "We Care Hospital", "address": "Nasugbu, Batangas, Brgy Dos", "rating": 4.1,
     "distance": "2.3 km"},
    {"id": 3, "name": "Find Hope Clinic", "address": "Nasugbu, Batangas, Brgy Cinco", "rating": 4.3,
     "distance": "3.5 km"},
]
DOCTORS = [
    {"id": 1, "name": "Dr Miguel Santos", "years": 6, "rating": 4.7,
     "specialty": "CBT, personality disorders, trauma-focused"},
    {"id": 2, "name": "Ms Larah Velasco", "years": 4, "rating": 4.4, "specialty": "Works with young adults"},
    {"id": 3, "name": "Dr Arianne Dela Cruz", "years": 8, "rating": 4.5, "specialty": "CBT, personality & trauma"},
]

# ---------------- DATA: PLAYLISTS, BOOKS, HISTORY (From User's Base) ----------------
# (All playlists, books, favorite_music, favorite_journal, history_music_video, history_journal, history_appointment data is retained here)

playlists = {
    "Happy": [
        "Bruno Mars – 24K Magic", "Bruno Mars – Treasure", "Katy Perry – California Gurls",
        "Taylor Swift – Shake It Off", "BTS – Dynamite", "NewJeans – Super Shy",
        "BINI – Pantropiko", "SB19 – Gento"
    ],
    "Sad": [
        "Coldplay – Fix You", "Eraserheads – Alapaap", "Adie – You’ll be safe here",
        "Ben&Ben – Leaves", "Wave to Earth – Seasons", "Taylor Swift – My tears ricochet"
    ],
    "Anger": [
        "Olivia Rodrigo – good 4 u", "Taylor Swift – Bad Blood", "Dua Lipa – IDGAF",
        "Billie Eilish – Happier Than Ever", "SZA – Kill Bill", "Imagine Dragons - Enemy"
    ],
    "Fear": [
        "Taylor Swift – Snow On The Beach", "SB19 – Karera", "Katy Perry – Wide Awake",
        "Miley Cyrus – The Climb", "John Mayer – You’re Gonna Live Forever in Me",
        "Laufey – Letter To My 13 Years Old Self"
    ],
    "Stress": [
        "Sugarfree – Burnout", "Harry Styles – As It Was", "The Goo Goo Dolls – Iris",
        "Phoebe Bridgers – Scott Street", "Adele – Easy On Me", "Djo – End of Beginning"
    ],
    "Love": [
        "LeeHi – ONLY", "Taylor Swift – Lover", "IV OF SPADES – Come Inside Of My Heart",
        "Bruno Mars – Just the Way You Are", "Daniel Caesar – Best Part", "Keshi – UNDERSTAND"
    ],
    "Calm": [
        "Novo Amor – Anchor", "Bon Iver – Holocene", "Sufjan Stevens – Mystery of Love",
        "Laufey – Falling Behind", "Sleeping At Last – Saturn", "Cigarettes After Sex - Apocalypse"
    ],
    "Hope": [
        "Katy Perry – Roar", "Andra Day – Rise Up", "Miley Cyrus – The Climb",
        "Coldplay – Fix You", "Ben&Ben – Di ka Sayang", "SZA – Saturn"
    ]
}
books = {
    "Happy": ["The Art of Happiness", "The Happiness Hypothesis", "Authentic Happiness"],
    "Sad": ["The Comfort Book – Matt Haig", "Reasons to Stay Alive – Matt Haig", "The Courage to Be Disliked"],
    "Anger": ["The Dance of Anger", "Anger Management for Everyone", "Emotional Intelligence 2.0"],
    "Fear": ["Feel the Fear and Do It Anyway", "Daring Greatly – Brené Brown", "The War of Art"],
    "Stress": ["Atomic Habits – James Clear", "Burnout – Emily & Amelia Nagoski", "Essentialism"],
    "Love": ["The Five Love Languages", "Attached – Amir Levine & Rachel Heller", "Hold Me Tight"],
    "Calm": ["The Power of Now – Eckhart Tolle", "Wherever You Go, There Are", "The Miracle Morning"],
    "Hope": ["Man’s Search for Meaning", "Grit – Angela Duckworth", "The Alchemist – Paulo Coelho"]
}
favorite_music = [
    "Bruno Mars – 24K Magic",
    "Coldplay – Fix You",
    "Taylor Swift – Lover",
    "Wave to Earth – Seasons",
    "SZA – Kill Bill"
]
favorite_journal = [
    "05/10/2025: Feeling Hopeful",
    "05/08/2025: Stressful Day Reflection",
    "04/29/2025: New Goals & Plans",
    "04/15/2025: Thoughts on Friendship"
]
history_music_video = [
    "05/29/2025: Played 'Taylor Swift – Shake It Off' (Happy Mood)",
    "05/28/2025: Played 'Coldplay – Fix You' (Sad Mood)",
    "05/27/2025: Played 'Olivia Rodrigo – good 4 u' (Anger Mood)",
    "05/25/2025: Played 'LeeHi – ONLY' (Love Mood)",
]
history_journal = [
    "05/30/2025: Journal Entry - Feeling GRATEFUL",
    "05/26/2025: Journal Entry - Title: Stressful Day Reflection",
    "05/22/2025: Journal Entry - Recorded after using CALM recommendation",
]
history_appointment = [
    "05/15/2025: Therapist Session - Dr. Ramirez (Completed)",
    "05/01/2025: Wellness Coach - Sarah (Completed)",
    "04/18/2025: Reminder: Appointment scheduled (Cancelled)",
]


# ---------------- UTILITIES ----------------
def youtube_search_url(query_text: str) -> str:
    return "https://www.youtube.com/results?search_query=" + quote_plus(query_text)


def spotify_search_url(query_text: str) -> str:
    return "https://open.spotify.com/search/" + quote_plus(query_text)


def spotify_uri_search(query_text: str) -> str:
    return "spotify:search:" + query_text


def book_search_url(query_text: str) -> str:
    return "https://www.google.com/search?tbm=bks&q=" + quote_plus(query_text)


# ---------------- PETAL ANIMATION ----------------
class Petal:
    def __init__(self, x, y, size, speed):
        self.pos = QPointF(x, y)
        self.size = size
        self.speed = speed
        self.angle = random.uniform(0, 360)

    def fall(self, max_width, max_height):
        self.pos.setY(self.pos.y() + self.speed)
        self.pos.setX(self.pos.x() + 0.5 * random.choice([-1, 1]))
        self.angle += 2
        if self.pos.y() > max_height:
            self.pos.setY(-10)
            self.pos.setX(random.randint(0, max_width))


# ---------------- DASHBOARD PAGE ----------------
class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()
        # NOTE: If "cherry-blossom-tree-thumb.jpg" is missing, the background will be blank white.
        self.background = QPixmap("cherry-blossom-tree-thumb.jpg")
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)
        welcome = QLabel("WELCOME BACK!")
        welcome.setFont(QFont("Arial", 31, QFont.Bold))
        welcome.setStyleSheet("color: white;")
        layout.addWidget(welcome)
        sub = QLabel("How do you feel today?")
        sub.setFont(QFont("Arial", 17))
        sub.setStyleSheet("color: white;")
        layout.addWidget(sub)
        # Mood buttons
        moods = ["CALM", "TIRED", "OVERWHELMED", "HOPEFUL", "GRATEFUL", "DRAINED"]
        mood_layout = QHBoxLayout()
        for mood in moods:
            btn = QPushButton(mood)
            btn.setFixedSize(130, 42)
            btn.setStyleSheet("""
                QPushButton {background-color:#BEE7E0;border-radius:20px;font-size:14px;}
                QPushButton:hover {background-color:#A9D8D1;}
            """)
            mood_layout.addWidget(btn)
        layout.addLayout(mood_layout)
        # Quote Card
        quote_card = QFrame()
        quote_card.setStyleSheet("background-color: rgba(255,255,255,0.85); border-radius:20px;")
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(25)
        shadow.setColor(QColor(0, 0, 0, 80))
        quote_card.setGraphicsEffect(shadow)
        q_layout = QVBoxLayout(quote_card)
        q_layout.setContentsMargins(20, 20, 20, 20)
        verse = QLabel("\"Love is patient, love is kind...\"")
        verse.setWordWrap(True)
        verse.setFont(QFont("Arial", 15))
        q_layout.addWidget(verse)
        citation = QLabel("1 Corinthians 13:4–5")
        citation.setFont(QFont("Arial", 12))
        citation.setAlignment(Qt.AlignRight)
        q_layout.addWidget(citation)
        layout.addWidget(quote_card)
        layout.addStretch()

    def paintEvent(self, event):
        painter = QPainter(self)
        if not self.background.isNull():
            scaled_bg = self.background.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
            painter.drawPixmap(self.rect(), scaled_bg)
        super().paintEvent(event)


# ---------------- JOURNAL PAGE ----------------
class JournalPage(QWidget):
    def __init__(self):
        super().__init__()
        # NOTE: If "cherry-blossom-tree-thumb.jpg" is missing, the background will be blank white.
        self.background = QPixmap("cherry-blossom-tree-thumb.jpg")
        self.petals = [
            Petal(random.randint(0, 1200), random.randint(0, 700), random.randint(10, 20), random.uniform(1, 3)) for _
            in range(15)]
        self.timer = QTimer()
        self.timer.timeout.connect(self.update)
        self.timer.start(50)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)
        header = QLabel("JOURNAL")
        header.setFont(QFont("Arial", 30, QFont.Bold))
        header.setStyleSheet("color: white;")
        layout.addWidget(header)
        journal_card = QFrame()
        journal_card.setStyleSheet("background-color: rgba(255,255,255,0.35); border-radius: 20px;")
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(25)
        shadow.setColor(QColor(0, 0, 0, 70))
        journal_card.setGraphicsEffect(shadow)
        j_layout = QVBoxLayout(journal_card)
        j_layout.setContentsMargins(25, 25, 25, 25)
        j_layout.setSpacing(15)
        today = QDate.currentDate().toString("MM/dd/yyyy")
        self.date_field = QLineEdit(today)
        self.date_field.setReadOnly(True)
        self.date_field.setFont(QFont("Arial", 12))
        j_layout.addWidget(QLabel("DATE"))
        j_layout.addWidget(self.date_field)
        self.title_field = QLineEdit()
        self.title_field.setPlaceholderText("Title....")
        self.title_field.setFont(QFont("Arial", 12))
        j_layout.addWidget(QLabel("Title (Optional)"))
        j_layout.addWidget(self.title_field)
        self.feel_field = QLineEdit()
        self.feel_field.setPlaceholderText("Feel....")
        self.feel_field.setFont(QFont("Arial", 12))
        j_layout.addWidget(QLabel("Feel (Optional)"))
        j_layout.addWidget(self.feel_field)
        emoji_layout = QHBoxLayout()
        emoji_map = {"🙂": "Happy", "😢": "Sad", "😭": "Crying", "😐": "Neutral", "😔": "Disappointed"}
        for emoji, feel in emoji_map.items():
            btn = QPushButton(emoji)
            btn.setFont(QFont("Arial", 22))
            btn.setFixedSize(55, 55)
            btn.setStyleSheet("border:none;")
            btn.clicked.connect(lambda checked, f=feel: self.feel_field.setText(f))
            emoji_layout.addWidget(btn)
        j_layout.addLayout(emoji_layout)
        j_layout.addWidget(QLabel("What's on your mind?"))
        self.main_text = QTextEdit()
        self.main_text.setPlaceholderText("Write here....")
        self.main_text.setFont(QFont("Arial", 12))
        j_layout.addWidget(self.main_text)
        action_layout = QHBoxLayout()
        save_btn = QPushButton("SAVE AS 💾")
        save_btn.setStyleSheet("background-color:#a0d5c5;border-radius:12px;padding:6px 18px;")
        save_btn.clicked.connect(self.save_journal)
        delete_btn = QPushButton("DELETE 🗑️")
        delete_btn.setStyleSheet("background-color:#f48a8a;border-radius:12px;padding:6px 18px;")
        delete_btn.clicked.connect(self.clear_journal)
        action_layout.addWidget(save_btn)
        action_layout.addWidget(delete_btn)
        j_layout.addLayout(action_layout)
        layout.addWidget(journal_card)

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

    def paintEvent(self, event):
        painter = QPainter(self)
        if not self.background.isNull():
            scaled_bg = self.background.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
            painter.drawPixmap(self.rect(), scaled_bg)
        brush = QBrush(QColor(255, 192, 203, 180))  # Pink color for petals
        painter.setBrush(brush)
        painter.setPen(Qt.NoPen)
        for petal in self.petals:
            painter.save()
            painter.translate(petal.pos)
            painter.rotate(petal.angle)
            w = int(petal.size)
            h = int(petal.size / 2)
            x = int(-w / 2)
            y = int(-h / 2)
            painter.drawEllipse(x, y, w, h)
            painter.restore()
            petal.fall(self.width(), self.height())
        super().paintEvent(event)


# ---------------- EMBEDDED PLAYER ----------------
class EmbeddedPlayer(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self.toolbar = QToolBar()
        self.btn_youtube = QAction("YouTube", self)
        self.btn_spotify_web = QAction("Spotify (Web)", self)
        self.btn_spotify_app = QAction("Open in Spotify App", self)
        self.toolbar.addAction(self.btn_youtube)
        self.toolbar.addAction(self.btn_spotify_web)
        self.toolbar.addAction(self.btn_spotify_app)
        layout.addWidget(self.toolbar)
        self.web = QWebEngineView()
        layout.addWidget(self.web, 1)
        self.current_title = None

        self.btn_youtube.triggered.connect(lambda: self.load_youtube_search_and_autoplay(self.current_title))
        self.btn_spotify_web.triggered.connect(lambda: self.load_spotify_web_search(self.current_title))
        self.btn_spotify_app.triggered.connect(lambda: self.open_in_spotify_app(self.current_title))

    def load_youtube_search_and_autoplay(self, query):
        if not query: return
        self.current_title = query
        self.web.load(QUrl(youtube_search_url(query)))

    def load_spotify_web_search(self, query):
        if not query: return
        self.current_title = query
        self.web.load(QUrl(spotify_search_url(query)))

    def open_in_spotify_app(self, query):
        if not query: return
        uri = spotify_uri_search(query)   
        try:
            webbrowser.open(uri)
        except Exception:
            webbrowser.open(spotify_search_url(query))


# ---------------- CARD ----------------
class Card(QFrame):
    def __init__(self, title, mood=None, parent=None):
        super().__init__(parent)
        self.mood = mood
        self.setFixedSize(180, 120)
        self.setStyleSheet("QFrame{background:white;border-radius:12px;}QFrame:hover{background:#fff0f6}")
        l = QVBoxLayout(self)
        lbl = QLabel(title)
        lbl.setFont(QFont("Arial", 12, QFont.Bold))
        lbl.setAlignment(Qt.AlignCenter)
        l.addWidget(lbl)

    def mousePressEvent(self, event):
        w = self
        while w and not isinstance(w, RecommendationPage): w = w.parent()
        if isinstance(w, RecommendationPage): w.show_recommendations(self.mood)


# ---------------- RECOMMENDATION PAGE ----------------
class RecommendationPage(QWidget):
    def __init__(self):
        super().__init__()
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(8, 8, 8, 8)
        center_layout = QVBoxLayout()
        header = QLabel("RECOMMENDATION")
        header.setFont(QFont("Arial", 28, QFont.Bold))
        header.setAlignment(Qt.AlignCenter)
        center_layout.addWidget(header)
        self.cards_layout = QGridLayout()
        self.cards_layout.setSpacing(10)
        moods = list(playlists.keys())
        for i, m in enumerate(moods):
            c = Card(m, m, parent=self)
            wrapper = QWidget()
            wl = QVBoxLayout(wrapper)
            wl.setContentsMargins(0, 0, 0, 0)
            wl.addWidget(c, alignment=Qt.AlignCenter)
            self.cards_layout.addWidget(wrapper, i // 4, i % 4)
        center_layout.addLayout(self.cards_layout)
        self.tabs = QTabWidget()
        center_layout.addWidget(self.tabs)
        music_tab = QWidget()
        music_v = QVBoxLayout(music_tab)
        self.song_list = QListWidget()
        self.song_list.setMinimumHeight(150)
        self.song_list.itemClicked.connect(self.media_item_single_click)
        self.song_list.itemDoubleClicked.connect(self.media_item_double_click)
        music_v.addWidget(self.song_list)
        music_ctrl = QHBoxLayout()
        self.random_song_btn = QPushButton("Random Song 🎶")
        self.random_song_btn.clicked.connect(self.random_media_pick)
        music_ctrl.addWidget(self.random_song_btn)
        music_ctrl.addStretch()
        music_v.addLayout(music_ctrl)
        self.tabs.addTab(music_tab, "🎧 MUSIC & VIDEOS")
        books_tab = QWidget()
        books_v = QVBoxLayout(books_tab)
        self.book_list = QListWidget()
        self.book_list.setMinimumHeight(150)
        self.book_list.itemDoubleClicked.connect(self.book_item_double_click)
        books_v.addWidget(self.book_list)
        book_ctrl = QHBoxLayout()
        self.random_book_btn = QPushButton("Random Book 📚")
        self.random_book_btn.clicked.connect(self.random_book_pick)
        book_ctrl.addWidget(self.random_book_btn)
        book_ctrl.addStretch()
        books_v.addLayout(book_ctrl)
        self.tabs.addTab(books_tab, "📖 BOOKS")
        center_container = QWidget()
        center_container.setLayout(center_layout)
        center_container.setMinimumWidth(520)
        main_layout.addWidget(center_container)
        self.player = EmbeddedPlayer()
        self.player.setStyleSheet("border: 1px solid lightgray; border-radius: 10px;")
        main_layout.addWidget(self.player, 1)
        self.current_mood = None

    def show_recommendations(self, mood):
        self.current_mood = mood
        self.song_list.clear()
        self.book_list.clear()
        for t in playlists.get(mood, []): self.song_list.addItem(QListWidgetItem(t))
        for b in books.get(mood, []): self.book_list.addItem(QListWidgetItem(b))
        if playlists.get(mood): self.player.load_youtube_search_and_autoplay(playlists[mood][0])

    def media_item_single_click(self, item):
        title = item.text()
        if not title: return
        dlg = QMessageBox(self)
        dlg.setWindowTitle(f"Play {title}")
        dlg.setText("Choose platform to play on:")
        yt = dlg.addButton("YouTube (embedded)", QMessageBox.AcceptRole)
        spw = dlg.addButton("Spotify (web)", QMessageBox.ActionRole)
        spa = dlg.addButton("Open in Spotify App", QMessageBox.ActionRole)
        dlg.addButton("Cancel", QMessageBox.RejectRole)
        dlg.exec_()
        clicked = dlg.clickedButton()
        if clicked == yt:
            self.player.load_youtube_search_and_autoplay(title)
        elif clicked == spw:
            self.player.load_spotify_web_search(title)
        elif clicked == spa:
            self.player.open_in_spotify_app(title)

    def media_item_double_click(self, item):
        title = item.text()
        if not title: return
        self.player.load_youtube_search_and_autoplay(title)

    def book_item_double_click(self, item):
        title = item.text()
        if not title: return
        webbrowser.open(book_search_url(title))

    def random_media_pick(self):
        mood = self.current_mood if self.current_mood else random.choice(list(playlists.keys()))
        pick = random.choice(playlists[mood])
        if not self.current_mood: self.show_recommendations(mood)
        self.player.load_youtube_search_and_autoplay(pick)
        matches = self.song_list.findItems(pick, Qt.MatchExactly)
        if matches: self.song_list.setCurrentItem(matches[0])

    def random_book_pick(self):
        mood = self.current_mood if self.current_mood else random.choice(list(books.keys()))
        pick = random.choice(books[mood])
        if not self.current_mood: self.show_recommendations(mood)
        webbrowser.open(book_search_url(pick))
        matches = self.book_list.findItems(pick, Qt.MatchExactly)
        if matches: self.book_list.setCurrentItem(matches[0])


# ---------------- FAVORITE PAGE ----------------
class FavoriteScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 30, 30, 30)
        self.main_layout.setSpacing(20)
        title = QLabel("Favorite")
        title.setFont(QFont("Arial", 26, QFont.Bold))
        title.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        title.setStyleSheet("color: #333333;")
        self.main_layout.addWidget(title)
        self.tab_layout = QHBoxLayout()
        self.tabs = {}
        tab_names = {"Music": 0, "Video": 0, "Journal": 1}
        for tab in tab_names.keys():
            btn = QPushButton(tab)
            btn.setFont(QFont("Arial", 12, QFont.Bold))
            btn.setCheckable(True)
            btn.setFixedSize(120, 35)
            btn.clicked.connect(lambda checked, t=tab: self.select_tab(t))
            self.tabs[tab] = btn
            self.tab_layout.addWidget(btn)
        self.tab_layout.addStretch()
        self.main_layout.addLayout(self.tab_layout)
        self.stacked_widget = QStackedWidget()
        self.main_layout.addWidget(self.stacked_widget, 1)
        self.music_list = QListWidget()
        self.music_list.itemDoubleClicked.connect(self.play_favorite_media)
        self.stacked_widget.addWidget(self.music_list)
        self.journal_list = QListWidget()
        self.journal_list.itemDoubleClicked.connect(self.view_favorite_journal)
        self.stacked_widget.addWidget(self.journal_list)
        self.populate_lists()
        self.select_tab("Music")

    def populate_lists(self):
        self.music_list.clear()
        for item in favorite_music: self.music_list.addItem(QListWidgetItem("🎶 " + item))
        self.journal_list.clear()
        for item in favorite_journal: self.journal_list.addItem(QListWidgetItem("📝 " + item))

    def select_tab(self, tab_name):
        tab_names_map = {"Music": 0, "Video": 0, "Journal": 1}
        target_index = tab_names_map[tab_name]
        for name, btn in self.tabs.items():
            if name == tab_name:
                btn.setStyleSheet("background-color: #e0a0c0; color: white; border-radius: 5px;")
            elif (tab_name == "Music" or tab_name == "Video") and (name == "Music" or name == "Video"):
                btn.setStyleSheet("background-color: #e0a0c0; color: white; border-radius: 5px;")
            else:
                btn.setStyleSheet("background-color: #f0f0f0; color: black; border-radius: 5px;")
        self.stacked_widget.setCurrentIndex(target_index)

    def play_favorite_media(self, item):
        title = item.text().replace("🎶 ", "")
        QMessageBox.information(self, "Playback Simulated",
                                f"Simulating playback for: **{title}**\n(In a full app, this would open the media player.)")

    def view_favorite_journal(self, item):
        title = item.text().replace("📝 ", "")
        QMessageBox.information(self, "View Journal",
                                f"Opening favorite journal entry for: **{title}**\n(In a full app, this would load the full journal text.)")


# ---------------- HISTORY PAGE ----------------
class HistoryScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 30, 30, 30)
        self.main_layout.setSpacing(20)
        title = QLabel("History 📜")
        title.setFont(QFont("Arial", 26, QFont.Bold))
        title.setStyleSheet("color: #333333;")
        self.main_layout.addWidget(title)
        self.tab_layout = QHBoxLayout()
        self.tabs = {}
        tab_names = {"Music/Video": 0, "Journal": 1, "Appointment": 2}
        for tab, index in tab_names.items():
            btn = QPushButton(tab)
            btn.setFont(QFont("Arial", 12, QFont.Bold))
            btn.setCheckable(True)
            btn.setFixedSize(120, 35)
            btn.clicked.connect(lambda checked, i=index, t=tab: self.select_tab(t, i))
            self.tabs[tab] = btn
            self.tab_layout.addWidget(btn)
        self.tab_layout.addStretch()
        self.main_layout.addLayout(self.tab_layout)
        self.stacked_widget = QStackedWidget()
        self.main_layout.addWidget(self.stacked_widget, 1)
        self.music_list = self._create_list_widget()
        self.music_list.itemDoubleClicked.connect(self.view_media_history)
        self.stacked_widget.addWidget(self.music_list)
        self.journal_list = self._create_list_widget()
        self.journal_list.itemDoubleClicked.connect(self.view_journal_history)
        self.stacked_widget.addWidget(self.journal_list)
        self.appointment_list = self._create_list_widget()
        self.appointment_list.itemDoubleClicked.connect(self.view_appointment_history)
        self.stacked_widget.addWidget(self.appointment_list)
        self.populate_lists()
        self.select_tab("Music/Video", 0)

    def _create_list_widget(self):
        list_widget = QListWidget()
        list_widget.setStyleSheet(
            "QListWidget {border: 1px solid #ccc; border-radius: 8px; padding: 5px;}"
            "QListWidget::item {padding: 8px;}"
            "QListWidget::item:hover {background: #f0f0f0;}"
        )
        return list_widget

    def populate_lists(self):
        self.music_list.clear()
        for item in history_music_video: self.music_list.addItem(QListWidgetItem("▶️ " + item))
        self.journal_list.clear()
        for item in history_journal: self.journal_list.addItem(QListWidgetItem("✍️ " + item))
        self.appointment_list.clear()
        for item in history_appointment: self.appointment_list.addItem(QListWidgetItem("📅 " + item))

    def select_tab(self, tab_name, index):
        for name, btn in self.tabs.items():
            if name == tab_name:
                btn.setStyleSheet("background-color: #e0a0c0; color: white; border-radius: 5px;")
                btn.setChecked(True)
            else:
                btn.setStyleSheet("background-color: #f0f0f0; color: black; border-radius: 5px;")
                btn.setChecked(False)
        self.stacked_widget.setCurrentIndex(index)

    def view_media_history(self, item):
        title = item.text().replace("▶️ ", "")
        QMessageBox.information(self, "Media History",
                                f"Revisiting: **{title}**\n(In a full app, this would open the media details or replay the song/video.)")

    def view_journal_history(self, item):
        title = item.text().replace("✍️ ", "")
        QMessageBox.information(self, "Journal History",
                                f"Opening past entry: **{title}**\n(In a full app, this would load the full text written that day.)")

    def view_appointment_history(self, item):
        title = item.text().replace("📅 ", "")
        QMessageBox.information(self, "Appointment History",
                                f"Checking details for: **{title}**\n(In a full app, this would show contact info, notes, and outcome.)")


# ---------------- APPOINTMENT FLOW WIDGETS (INTEGRATED) ----------------
class HospitalSelectionWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_flow = parent
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("<h2>1. Select Hospital/Clinic</h2>"))
        self.list_widget = QListWidget()
        for h in HOSPITALS:
            item_text = f"⭐ {h['rating']} | {h['name']} ({h['distance']})\n   {h['address']}"
            item = QListWidgetItem(item_text)
            item.setData(Qt.UserRole, h)
            self.list_widget.addItem(item)
        self.list_widget.setMinimumHeight(200)
        layout.addWidget(self.list_widget)
        btn_next = QPushButton("Next: Select Doctor ➡️")
        btn_next.setStyleSheet("background-color: #a0d5c5; color: black; padding: 10px; border-radius: 5px;")
        btn_next.clicked.connect(self.select_hospital)
        layout.addWidget(btn_next, alignment=Qt.AlignRight)

    def select_hospital(self):
        selected_item = self.list_widget.currentItem()
        if not selected_item:
            QMessageBox.warning(self, "Warning", "Please select a hospital.")
            return
        hospital_data = selected_item.data(Qt.UserRole)
        self.parent_flow.appointment_info['hospital_id'] = hospital_data['id']
        self.parent_flow.appointment_info['hospital_name'] = hospital_data['name']
        self.parent_flow.setCurrentIndex(1)


class DoctorSelectionWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_flow = parent
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("<h2>2. Select Doctor/Therapist</h2>"))
        self.list_widget = QListWidget()
        for d in DOCTORS:
            item_text = f"👩‍⚕️ Dr. {d['name']} | {d['years']} yrs exp | {d['rating']}⭐\n   Specialty: {d['specialty']}"
            item = QListWidgetItem(item_text)
            item.setData(Qt.UserRole, d)
            self.list_widget.addItem(item)
        self.list_widget.setMinimumHeight(200)
        layout.addWidget(self.list_widget)
        ctrl_layout = QHBoxLayout()
        btn_back = QPushButton("⬅️ Back")
        btn_back.clicked.connect(lambda: self.parent_flow.setCurrentIndex(0))
        btn_back.setStyleSheet("background-color: #f0f0f0; padding: 10px; border-radius: 5px;")
        ctrl_layout.addWidget(btn_back)
        btn_next = QPushButton("Next: Select Schedule ➡️")
        btn_next.setStyleSheet("background-color: #a0d5c5; color: black; padding: 10px; border-radius: 5px;")
        btn_next.clicked.connect(self.select_doctor)
        ctrl_layout.addWidget(btn_next)
        layout.addLayout(ctrl_layout)

    def select_doctor(self):
        selected_item = self.list_widget.currentItem()
        if not selected_item:
            QMessageBox.warning(self, "Warning", "Please select a doctor.")
            return
        doctor_data = selected_item.data(Qt.UserRole)
        self.parent_flow.appointment_info['doctor_id'] = doctor_data['id']
        self.parent_flow.appointment_info['doctor_name'] = doctor_data['name']
        self.parent_flow.setCurrentIndex(2)


class ScheduleSelectionWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_flow = parent
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("<h2>3. Select Date and Time</h2>"))
        h_layout = QHBoxLayout()
        self.calendar = QCalendarWidget()
        self.calendar.setMinimumDate(QDate.currentDate())
        self.calendar.clicked.connect(self.update_date_preview)
        h_layout.addWidget(self.calendar)
        time_layout = QVBoxLayout()
        time_layout.addWidget(QLabel("<b>Available Time Slots:</b>"))
        self.time_combo = QComboBox()
        self.time_combo.addItems(["9:00 AM", "10:30 AM", "1:00 PM", "2:30 PM", "4:00 PM"])
        self.time_combo.currentTextChanged.connect(self.update_date_preview)
        time_layout.addWidget(self.time_combo)
        time_layout.addStretch()
        h_layout.addLayout(time_layout)
        layout.addLayout(h_layout)
        self.date_preview = QLabel(f"Selected: {QDate.currentDate().toString('yyyy-MM-dd')} at 9:00 AM")
        layout.addWidget(self.date_preview)
        ctrl_layout = QHBoxLayout()
        btn_back = QPushButton("⬅️ Back")
        btn_back.clicked.connect(lambda: self.parent_flow.setCurrentIndex(1))
        btn_back.setStyleSheet("background-color: #f0f0f0; padding: 10px; border-radius: 5px;")
        ctrl_layout.addWidget(btn_back)
        btn_next = QPushButton("Next: Patient Info ➡️")
        btn_next.setStyleSheet("background-color: #a0d5c5; color: black; padding: 10px; border-radius: 5px;")
        btn_next.clicked.connect(self.select_schedule)
        ctrl_layout.addWidget(btn_next)
        layout.addLayout(ctrl_layout)
        self.update_date_preview()

    def update_date_preview(self):
        date_str = self.calendar.selectedDate().toString('yyyy-MM-dd')
        time_str = self.time_combo.currentText()
        self.date_preview.setText(f"Selected: **{date_str}** at **{time_str}**")

    def select_schedule(self):
        self.parent_flow.appointment_info['schedule'] = self.calendar.selectedDate().toString('yyyy-MM-dd')
        self.parent_flow.appointment_info['time_slot'] = self.time_combo.currentText()
        self.parent_flow.setCurrentIndex(3)


class PatientInfoForm(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_flow = parent
        layout = QVBoxLayout(self);
        layout.setSpacing(15)
        layout.addWidget(QLabel("<h2>4. Patient & Concern Details</h2>"))
        grid = QGridLayout()
        grid.addWidget(QLabel("Full Name:"), 0, 0);
        self.name_input = QLineEdit();
        grid.addWidget(self.name_input, 0, 1)
        grid.addWidget(QLabel("Age:"), 1, 0);
        self.age_input = QLineEdit();
        grid.addWidget(self.age_input, 1, 1)
        grid.addWidget(QLabel("Contact No.:"), 2, 0);
        self.contact_input = QLineEdit();
        grid.addWidget(self.contact_input, 2, 1)
        grid.addWidget(QLabel("Gender:"), 3, 0)
        self.gender_combo = QComboBox();
        self.gender_combo.addItems(["Prefer Not to Say", "Male", "Female", "Other"])
        grid.addWidget(self.gender_combo, 3, 1)
        grid.addWidget(QLabel("Address:"), 4, 0);
        self.address_input = QLineEdit();
        grid.addWidget(self.address_input, 4, 1)
        layout.addLayout(grid)
        layout.addWidget(QLabel("Main Concern/Reason for Visit:"))
        self.concern_input = QTextEdit();
        self.concern_input.setPlaceholderText("Briefly describe your concern...")
        self.concern_input.setMinimumHeight(100)
        layout.addWidget(self.concern_input)
        ctrl_layout = QHBoxLayout()
        btn_back = QPushButton("⬅️ Back")
        btn_back.clicked.connect(lambda: self.parent_flow.setCurrentIndex(2))
        btn_back.setStyleSheet("background-color: #f0f0f0; padding: 10px; border-radius: 5px;")
        ctrl_layout.addWidget(btn_back)
        btn_submit = QPushButton("SUBMIT Appointment 🚀")
        btn_submit.setStyleSheet(
            "background-color: #ff99aa; color: black; padding: 15px; border-radius: 8px; font-weight: bold;")
        btn_submit.clicked.connect(self.submit_appointment)
        ctrl_layout.addWidget(btn_submit)
        layout.addLayout(ctrl_layout)

    def submit_appointment(self):
        name = self.name_input.text()
        age_str = self.age_input.text()
        contact = self.contact_input.text()
        concern = self.concern_input.toPlainText()
        if not all([name, age_str, contact, concern]):
            QMessageBox.warning(self, "Validation Error",
                                "Please fill in all required fields (Name, Age, Contact, Concern).")
            return
        try:
            age = int(age_str)
        except ValueError:
            QMessageBox.warning(self, "Validation Error", "Age must be a valid number.")
            return
        info = self.parent_flow.appointment_info
        info.update({
            'name': name, 'age': age, 'contact': contact,
            'gender': self.gender_combo.currentText(), 'address': self.address_input.text(),
            'concern': concern,
        })
        save_appointment(info)
        self.parent_flow.setCurrentIndex(0)
        self.parent_flow.appointment_info = {}


# ---------------- APPOINTMENT FLOW PAGE + MOOD TREND LINE GRAPH (FIXED) ----------------
from PyQt5.QtGui import QPen, QPainterPath  # ← THIS LINE WAS MISSING!

class AppointmentFlowPage(QWidget):
    def __init__(self):
        super().__init__()
        self.appointment_info = {}
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        header = QLabel("BOOK APPOINTMENT")
        header.setFont(QFont("Arial", 26, QFont.Bold))
        layout.addWidget(header)

        # === MOOD TREND LINE GRAPH (Last 7 Days) ===
        graph_frame = QFrame()
        graph_frame.setStyleSheet("background: white; border-radius: 15px; border: 1px solid #ddd;")
        graph_frame.setFixedHeight(180)
        graph_layout = QVBoxLayout(graph_frame)

        graph_title = QLabel("Your Mood Trend (Past 7 Days)")
        graph_title.setFont(QFont("Arial", 14, QFont.Bold))
        graph_title.setAlignment(Qt.AlignCenter)
        graph_title.setStyleSheet("color: #555; padding: 8px;")
        graph_layout.addWidget(graph_title)

        self.graph_label = QLabel()
        self.graph_label.setAlignment(Qt.AlignCenter)
        graph_layout.addWidget(self.graph_label)

        self.draw_mood_graph()          # Draw once on startup
        layout.addWidget(graph_frame)

        # Step Progress Indicator
        self.progress_label = QLabel("Step 1 of 4 – Select Hospital/Clinic")
        self.progress_label.setFont(QFont("Arial", 14))
        self.progress_label.setAlignment(Qt.AlignCenter)
        self.progress_label.setStyleSheet("""
            QLabel {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #a0d5c5, stop:0.25 #a0d5c5,
                    stop:0.25 #ffffff, stop:1 #ffffff);
                color: black;
                padding: 12px;
                border-radius: 12px;
                font-weight: bold;
            }
        """)
        layout.addWidget(self.progress_label)

        # Stacked pages
        self.stacked_widget = QStackedWidget()
        self.stacked_widget.addWidget(HospitalSelectionWidget(self))
        self.stacked_widget.addWidget(DoctorSelectionWidget(self))
        self.stacked_widget.addWidget(ScheduleSelectionWidget(self))
        self.stacked_widget.addWidget(PatientInfoForm(self))
        layout.addWidget(self.stacked_widget)
        layout.addStretch()

        self.stacked_widget.currentChanged.connect(self.update_progress_graph)

    def draw_mood_graph(self):
        mood_data = [2.8, 3.1, 2.5, 3.7, 4.2, 3.9, 4.6]
        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Today"]

        width, height = 600, 100
        pixmap = QPixmap(width, height)
        pixmap.fill(Qt.white)

        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing)

        # Light grid
        painter.setPen(QColor(230, 230, 230))
        for i in range(1, 5):
            y = height - (i * height // 5)
            painter.drawLine(50, y, width - 30, y)

        # Smooth pink line
        painter.setPen(QPen(QColor("#ff99aa"), 4, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        points = []
        for i, mood in enumerate(mood_data):
            x = 70 + i * ((width - 100) // 6)
            y = height - 20 - (mood - 1) * (height - 40) // 4
            points.append(QPointF(x, y))

        if len(points) > 1:
            path = QPainterPath(points[0])
            for i in range(1, len(points)):
                prev, curr = points[i-1], points[i]
                ctrl1 = QPointF((prev.x() + curr.x()) / 2, prev.y())
                ctrl2 = QPointF((prev.x() + curr.x()) / 2, curr.y())
                path.cubicTo(ctrl1, ctrl2, curr)
            painter.drawPath(path)

        # Dots
        painter.setBrush(QColor("#ff99aa"))
        for p in points:
            painter.drawEllipse(p, 7, 7)

        # Day labels
        painter.setPen(QColor(100, 100, 100))
        painter.setFont(QFont("Arial", 10))
        for i, day in enumerate(days):
            x = 70 + i * ((width - 100) // 6)
            painter.drawText(x - 15, height - 5, day)

        painter.end()
        self.graph_label.setPixmap(pixmap)

    def setCurrentIndex(self, index):
        self.stacked_widget.setCurrentIndex(index)
        self.update_progress_graph(index)

    def update_progress_graph(self, index=None):
        if index is None:
            index = self.stacked_widget.currentIndex()
        steps = [
            "Step 1 of 4 – Select Hospital/Clinic",
            "Step 2 of 4 – Select Doctor/Therapist",
            "Step 3 of 4 – Select Date and Time",
            "Step 4 of 4 – Patient & Concern Details"
        ]
        self.progress_label.setText(steps[index])
        progress = (index + 1) / 4.0
        self.progress_label.setStyleSheet(f"""
            QLabel {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #a0d5c5, stop:{progress} #a0d5c5,
                    stop:{progress} #ffffff, stop:1 #ffffff);
                color: black;
                padding: 12px;
                border-radius: 12px;
                font-weight: bold;
            }}
        """)

    def setCurrentIndex(self, index):
        self.stacked_widget.setCurrentIndex(index)


# ---------------- PROFILE PAGE (INTEGRATED) ----------------
class ProfileSection(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)

        # Title
        title_frame = QFrame();
        title_frame.setStyleSheet("background-color: #a0e0c0; border-radius: 10px;")
        title_layout = QHBoxLayout(title_frame)
        self.title_label = QLabel("Profile Section ⚙️")
        self.title_label.setFont(QFont("Arial", 20, QFont.Bold));
        self.title_label.setStyleSheet("color: white; padding: 10px;")
        self.title_label.setAlignment(Qt.AlignCenter)
        title_layout.addWidget(self.title_label)
        layout.addWidget(title_frame)

        # Stacked layout to switch between sub-screens
        self.stacked_layout = QStackedLayout()
        layout.addLayout(self.stacked_layout)

        # Initialize screens
        self.login_screen = self.create_login_screen()
        self.account_update_screen = self.create_account_update_screen()
        self.profile_info_screen = self.create_profile_info_screen()
        self.notification_screen = self.create_notification_screen()
        self.settings_menu = self.create_settings_menu()

        # Add screens to stacked layout
        self.stacked_layout.addWidget(self.login_screen)  # Index 0
        self.stacked_layout.addWidget(self.settings_menu)  # Index 1
        self.stacked_layout.addWidget(self.account_update_screen)  # Index 2
        self.stacked_layout.addWidget(self.profile_info_screen)  # Index 3
        self.stacked_layout.addWidget(self.notification_screen)  # Index 4

        # Start with login screen
        self.stacked_layout.setCurrentWidget(self.login_screen)

        layout.addStretch()

    def create_login_screen(self):
        screen = QFrame()
        layout = QVBoxLayout(screen)
        layout.setSpacing(15);
        layout.setAlignment(Qt.AlignCenter)
        logo = QLabel("HiLOM 🌸 Login")
        logo.setFont(QFont("Arial", 24, QFont.Bold));
        logo.setAlignment(Qt.AlignCenter);
        layout.addWidget(logo)
        name_input = QLineEdit();
        name_input.setPlaceholderText("Name");
        name_input.setFixedSize(300, 40)
        name_input.setStyleSheet("background-color: #eee; padding: 8px; border-radius: 8px;");
        layout.addWidget(name_input, alignment=Qt.AlignCenter)
        password_input = QLineEdit();
        password_input.setPlaceholderText("Password");
        password_input.setEchoMode(QLineEdit.Password)
        password_input.setFixedSize(300, 40);
        password_input.setStyleSheet("background-color: #eee; padding: 8px; border-radius: 8px;");
        layout.addWidget(password_input, alignment=Qt.AlignCenter)
        login_btn = QPushButton("Login");
        login_btn.setFixedSize(300, 45)
        login_btn.setStyleSheet(
            "background-color: #a0e0c0; color: black; padding: 10px; border-radius: 10px; font-weight: bold;")
        login_btn.clicked.connect(lambda: self.stacked_layout.setCurrentWidget(self.settings_menu))
        layout.addWidget(login_btn, alignment=Qt.AlignCenter)
        return screen

    def create_settings_menu(self):
        screen = QFrame()
        layout = QVBoxLayout(screen);
        layout.setSpacing(15)
        title = QLabel("Settings Menu");
        title.setFont(QFont("Arial", 18, QFont.Bold));
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        buttons_info = [
            ("Account Login & Password", self.account_update_screen),
            ("Profile Personal Info", self.profile_info_screen),
            ("Notification Settings", self.notification_screen)
        ]
        btn_container = QWidget();
        btn_layout = QVBoxLayout(btn_container);
        btn_layout.setSpacing(10)
        for text, target_screen in buttons_info:
            btn = QPushButton(text);
            btn.setFixedHeight(50)
            btn.setStyleSheet(
                "background-color: #f0f0f0; padding: 10px; border-radius: 10px; text-align: left; font-size: 14px;")
            btn.clicked.connect(lambda checked, screen=target_screen: self.stacked_layout.setCurrentWidget(screen))
            btn_layout.addWidget(btn)
        layout.addWidget(btn_container)
        logout_btn = QPushButton("Logout 🚪");
        logout_btn.setFixedSize(150, 45)
        logout_btn.setStyleSheet(
            "background-color: #f48a8a; color: white; padding: 10px; border-radius: 10px; font-weight: bold;")
        logout_btn.clicked.connect(lambda: self.stacked_layout.setCurrentWidget(self.login_screen))
        layout.addWidget(logout_btn, alignment=Qt.AlignRight)
        layout.addStretch()
        return screen

    def create_account_update_screen(self):
        screen = QFrame()
        layout = QVBoxLayout(screen);
        layout.setSpacing(10)
        title = QLabel("Account Login Update");
        title.setFont(QFont("Arial", 16, QFont.Bold));
        layout.addWidget(title)
        fields = ["Change Username", "Enter Current Password", "Enter New Password", "Verify New Password"]
        for f in fields:
            line = QLineEdit();
            line.setPlaceholderText(f)
            line.setStyleSheet("background-color: #eee; padding: 8px; border-radius: 8px;")
            if "Password" in f: line.setEchoMode(QLineEdit.Password)
            layout.addWidget(line)
        btn = QPushButton("Update Login");
        btn.setStyleSheet(
            "background-color: #a0e0c0; color: black; padding: 10px; border-radius: 8px; font-weight: bold;")
        layout.addWidget(btn)
        layout.addStretch()
        back_btn = QPushButton("⬅️ Back to Settings");
        back_btn.setStyleSheet("background-color: #ccc; color: black; padding: 8px; border-radius: 8px;")
        back_btn.clicked.connect(lambda: self.stacked_layout.setCurrentWidget(self.settings_menu))
        layout.addWidget(back_btn, alignment=Qt.AlignLeft)
        return screen

    def create_profile_info_screen(self):
        screen = QFrame()
        layout = QVBoxLayout(screen);
        layout.setSpacing(10)
        title = QLabel("Profile Personal Info");
        title.setFont(QFont("Arial", 16, QFont.Bold));
        layout.addWidget(title)
        avatar_h_layout = QHBoxLayout()
        avatar = QLabel("👤 Default Avatar");
        avatar.setAlignment(Qt.AlignCenter);
        avatar.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        avatar_h_layout.addWidget(avatar)
        change_avatar_btn = QPushButton("Change Profile Pic");
        change_avatar_btn.setStyleSheet("background-color: #ccc; padding: 8px; border-radius: 8px;")
        avatar_h_layout.addWidget(change_avatar_btn)
        layout.addLayout(avatar_h_layout)
        fields = ["Full Name", "Email Address", "Phone Number", "Birth Date (MM/DD/YYYY)", "Gender"]
        for f in fields:
            line = QLineEdit();
            line.setPlaceholderText(f);
            line.setStyleSheet("background-color: #eee; padding: 8px; border-radius: 8px;")
            layout.addWidget(line)
        update_btn = QPushButton("Update Profile Info");
        update_btn.setStyleSheet(
            "background-color: #a0e0c0; color: black; padding: 10px; border-radius: 8px; font-weight: bold;")
        layout.addWidget(update_btn)
        layout.addStretch()
        back_btn = QPushButton("⬅️ Back to Settings");
        back_btn.setStyleSheet("background-color: #ccc; color: black; padding: 8px; border-radius: 8px;")
        back_btn.clicked.connect(lambda: self.stacked_layout.setCurrentWidget(self.settings_menu))
        layout.addWidget(back_btn, alignment=Qt.AlignLeft)
        return screen

    def create_notification_screen(self):
        screen = QFrame()
        layout = QVBoxLayout(screen);
        layout.setSpacing(10)
        title = QLabel("Notification Settings");
        title.setFont(QFont("Arial", 16, QFont.Bold));
        layout.addWidget(title)
        placeholder = QLabel(
            "Settings to manage Journal Reminders, Appointment Alerts, and Mood Check-ins will go here.")
        placeholder.setWordWrap(True);
        placeholder.setAlignment(Qt.AlignCenter)
        placeholder.setStyleSheet("color: gray; padding: 20px; border: 1px dashed #ccc; border-radius: 10px;")
        layout.addWidget(placeholder)
        layout.addStretch()
        back_btn = QPushButton("⬅️ Back to Settings");
        back_btn.setStyleSheet("background-color: #ccc; color: black; padding: 8px; border-radius: 8px;")
        back_btn.clicked.connect(lambda: self.stacked_layout.setCurrentWidget(self.settings_menu))
        layout.addWidget(back_btn, alignment=Qt.AlignLeft)
        return screen


# ---------------- MAIN WINDOW ----------------
class HiLOMMain(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HiLOM App (Full Integration Demo)")
        self.setGeometry(100, 100, 1200, 800)
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QHBoxLayout(main_widget)

        # Sidebar Setup
        sidebar = QFrame()
        sidebar.setFixedWidth(230)
        sidebar.setStyleSheet("background-color:#D6F3ED;border-top-right-radius:30px;border-bottom-right-radius:30px;")
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(20, 30, 20, 30)
        sidebar_layout.setSpacing(18)

        self.stack = QStackedWidget()

        # Initialize All Pages
        self.pages = {
            "Home": DashboardPage(),
            "Journal": JournalPage(),
            "Recommend": RecommendationPage(),
            "Book Appointment": AppointmentFlowPage(),  # <--- Integrated Appointment Flow
            "History": HistoryScreen(),
            "Favorite": FavoriteScreen(),
            "Profile": ProfileSection()  # <--- Integrated Profile Section
        }

        # Create Sidebar Buttons and connect navigation
        for name in self.pages.keys():
            btn = QPushButton(name)
            btn.setFixedHeight(48)
            btn.setStyleSheet("""
                QPushButton {border:none;text-align:left;padding-left:12px;font-size:17px;background:transparent;}
                QPushButton:hover {background-color:#BEE7E0;border-radius:10px;font-weight:bold;}
            """)
            btn.clicked.connect(lambda checked, n=name: self.switch_page(n))
            sidebar_layout.addWidget(btn)

        sidebar_layout.addStretch()
        main_layout.addWidget(sidebar)

        # Add pages to Stacked Widget
        for page in self.pages.values():
            self.stack.addWidget(page)
        main_layout.addWidget(self.stack)

        # Connect Dashboard Mood Buttons to Recommendation Page
        dash = self.pages["Home"]
        for i, mood in enumerate(["CALM", "TIRED", "OVERWHELMED", "HOPEFUL", "GRATEFUL", "DRAINED"]):
            # Map Dashboard mood to the keys used in the 'playlists' dictionary
            mood_map = {"CALM": "Calm", "TIRED": "Stress", "OVERWHELMED": "Stress", "HOPEFUL": "Hope",
                        "GRATEFUL": "Happy", "DRAINED": "Sad"}
            mood_to_pass = mood_map.get(mood, "Happy")  # Default to Happy if mood is uncategorized
            try:
                # Find the button via the dashboard's mood_layout (HBoxLayout)
                h_layout = dash.findChild(QVBoxLayout).itemAt(3).layout()
                if h_layout:
                    btn = h_layout.itemAt(i).widget()
                    if btn:
                        btn.clicked.connect(lambda checked, m=mood_to_pass: self.navigate_to_recommendation(m))
            except Exception as e:
                # print(f"Error connecting dashboard button {mood}: {e}")
                pass

    def switch_page(self, name):
        if name in self.pages:
            self.stack.setCurrentWidget(self.pages[name])

    def navigate_to_recommendation(self, mood):
        """Switches to Recommendation page and loads the appropriate mood."""
        self.switch_page("Recommend")
        # Ensure the RecommendationPage object is obtained correctly
        self.pages["Recommend"].show_recommendations(mood)


# ---------------- RUN ----------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HiLOMMain()
    window.show()
    sys.exit(app.exec_())