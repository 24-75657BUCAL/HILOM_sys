# hilom_player_complete.py
# Requirements: PyQt5, PyQtWebEngine
# pip install PyQt5 PyQtWebEngine

import sys
import random
import webbrowser
from urllib.parse import quote_plus
from PyQt5.QtCore import Qt, QUrl
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QPushButton, QLabel, QTabWidget, QFrame, QListWidget, QMessageBox,
    QToolBar, QAction
)
from PyQt5.QtWebEngineWidgets import QWebEngineView

# ---------- Full playlists ----------
playlists = {
    "Happy": [
        "Bruno Mars – 24K Magic", "Bruno Mars – Treasure", "Katy Perry – Last Friday Night (T.G.I.F.)",
        "Katy Perry – California Gurls", "Taylor Swift – 22", "Taylor Swift – Shake It Off"
    ],
    "Sad": [
        "Angela Ken – Ako Naman Muna", "Coldplay – Fix You", "Eraserheads – With a Smile"
    ],
    "Anger": [
        "Dua Lipa – IDGAF", "Olivia Rodrigo – good 4 u", "Taylor Swift – Bad Blood"
    ],
    "Fear": [
        "Taylor Swift – Snow On The Beach", "Brent Morgan – What Dreams Are Made Of"
    ],
    "Stress": [
        "Sugarfree – Burnout", "Taylor Swift – The Archer"
    ],
    "Love": [
        "LeeHi – ONLY", "Clairo – Sofia", "Taylor Swift – Lover"
    ],
    "Calm": [
        "Novo Amor – Anchor", "SYML – Where’s My Love"
    ],
    "Hope": [
        "Katy Perry – Roar", "Andra Day – Rise Up"
    ]
}

# ---------- Book recommendations ----------
books = {
    "Happy": [
        "The Art of Happiness – Dalai Lama & Howard Cutler",
        "The Happiness Hypothesis – Jonathan Haidt"
    ],
    "Sad": [
        "The Comfort Book – Matt Haig",
        "The Mountain Is You – Brianna Wiest"
    ],
    "Anger": [
        "The Dance of Anger – Harriet Lerner",
        "Anger Management for Everyone – Raymond Chip Tafrate"
    ],
    "Fear": [
        "Feel the Fear and Do It Anyway – Susan Jeffers",
        "The Confidence Gap – Russ Harris"
    ],
    "Stress": [
        "Atomic Habits – James Clear",
        "Burnout – Emily & Amelia Nagoski"
    ],
    "Love": [
        "The Five Love Languages – Gary Chapman",
        "Attached – Amir Levine & Rachel Heller"
    ],
    "Calm": [
        "The Power of Now – Eckhart Tolle",
        "Wherever You Go, There You Are – Jon Kabat-Zinn"
    ],
    "Hope": [
        "Man’s Search for Meaning – Viktor Frankl",
        "Grit – Angela Duckworth"
    ]
}

# ---------- Helper functions ----------
def youtube_search_url(query_text: str) -> str:
    return "https://www.youtube.com/results?search_query=" + quote_plus(query_text)

def spotify_search_url(query_text: str) -> str:
    return "https://open.spotify.com/search/" + quote_plus(query_text)

def spotify_uri_search(query_text: str) -> str:
    return "spotify:search:" + query_text

def book_search_url(query_text: str) -> str:
    return "https://www.google.com/search?tbm=bks&q=" + quote_plus(query_text)

# ---------- Embedded Player ----------
class EmbeddedPlayer(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0,0,0,0)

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

    def load_youtube_search_and_autoplay(self, query: str):
        self.current_title = query
        search = youtube_search_url(query)
        self.web.load(QUrl(search))

    def load_spotify_web_search(self, query: str):
        self.current_title = query
        self.web.load(QUrl(spotify_search_url(query)))

    def open_in_spotify_app(self, query: str):
        uri = spotify_uri_search(query)
        try:
            webbrowser.open(uri)
        except Exception:
            webbrowser.open(spotify_search_url(query))

# ---------- Card ----------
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
        while w and not isinstance(w, RecommendationApp):
            w = w.parent()
        if isinstance(w, RecommendationApp):
            w.show_playlist(self.mood)

# ---------- Main App ----------
class RecommendationApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HILOM — Recommendation (YouTube + Spotify + Books)")
        self.setGeometry(60, 30, 1200, 760)

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(8,8,8,8)

        # Left sidebar
        sidebar = QVBoxLayout()
        menu_items = ["HOME","JOURNAL","RECOMMEND","APPOINTMENT","FAVORITE","HISTORY","PROFILE"]
        for name in menu_items:
            btn = QPushButton(name)
            btn.setFixedSize(160,40)
            btn.setStyleSheet("background:#D6F3ED;border-radius:10px;font-weight:bold")
            sidebar.addWidget(btn)
        try:
            sidebar.itemAt(2).widget().setStyleSheet("background:#FFA6C9;border-radius:10px;font-weight:bold")
        except Exception:
            pass
        sidebar.addStretch()
        main_layout.addLayout(sidebar)

        # Center layout
        center_layout = QVBoxLayout()
        header = QLabel("RECOMMENDATION")
        header.setFont(QFont("Arial", 28, QFont.Bold))
        header.setAlignment(Qt.AlignCenter)
        center_layout.addWidget(header)

        # Tabs
        self.tabs = QTabWidget()
        center_layout.addWidget(self.tabs)

        # ----- MUSIC TAB -----
        music_tab = QWidget()
        music_v = QVBoxLayout()
        grid = QGridLayout()
        moods = list(playlists.keys())
        for i, m in enumerate(moods):
            c = Card(m, m, parent=self)
            wrapper = QWidget()
            wl = QVBoxLayout(wrapper)
            wl.setContentsMargins(0,0,0,0)
            wl.addWidget(c, alignment=Qt.AlignCenter)
            grid.addWidget(wrapper, i//4, i%4)
        music_v.addLayout(grid)

        # Music controls
        ctrl = QHBoxLayout()
        self.random_btn = QPushButton("Random")
        self.random_btn.setStyleSheet("background:#FFA6C9;border-radius:10px;font-weight:bold")
        self.random_btn.setFixedSize(120, 40)
        self.random_btn.clicked.connect(self.random_song)
        ctrl.addWidget(self.random_btn)
        ctrl.addStretch()
        music_v.addLayout(ctrl)

        # Song list
        self.song_list = QListWidget()
        self.song_list.itemDoubleClicked.connect(self.song_double_clicked)
        self.song_list.itemClicked.connect(self.song_clicked)
        music_v.addWidget(self.song_list)
        music_tab.setLayout(music_v)
        self.tabs.addTab(music_tab,"MUSIC")

        # ----- BOOKS TAB -----
        books_tab = QWidget()
        books_v = QVBoxLayout()
        self.book_list = QListWidget()
        self.book_list.itemDoubleClicked.connect(self.book_double_clicked)
        books_v.addWidget(self.book_list)

        book_ctrl = QHBoxLayout()
        self.random_book_btn = QPushButton("Random Book")
        self.random_book_btn.setStyleSheet("background:#FFA6C9;border-radius:10px;font-weight:bold")
        self.random_book_btn.setFixedSize(140,40)
        self.random_book_btn.clicked.connect(self.random_book)
        book_ctrl.addWidget(self.random_book_btn)
        book_ctrl.addStretch()
        books_v.addLayout(book_ctrl)

        books_tab.setLayout(books_v)
        self.tabs.addTab(books_tab,"BOOKS")

        # Embedded Player
        self.player = EmbeddedPlayer()
        center_layout.addWidget(self.player, 1)
        main_layout.addLayout(center_layout, 1)

    # ---------- Functions ----------
    def show_playlist(self, mood):
        self.current_mood = mood
        self.song_list.clear()
        self.book_list.clear()
        for s in playlists.get(mood, []):
            self.song_list.addItem(s)
        for b in books.get(mood, []):
            self.book_list.addItem(b)

    def song_double_clicked(self, item):
        self.player.load_youtube_search_and_autoplay(item.text())

    def song_clicked(self, item):
        title = item.text()
        msg = QMessageBox(self)
        msg.setWindowTitle("Play Options")
        msg.setText(f"Play '{title}' on:")
        msg.addButton("YouTube", QMessageBox.AcceptRole)
        msg.addButton("Spotify (Web)", QMessageBox.AcceptRole)
        msg.addButton("Spotify App", QMessageBox.AcceptRole)
        ret = msg.exec()
        if ret == 0:
            self.player.load_youtube_search_and_autoplay(title)
        elif ret == 1:
            self.player.load_spotify_web_search(title)
        else:
            self.player.open_in_spotify_app(title)

    def random_song(self):
        if hasattr(self,'current_mood') and self.current_mood:
            choices = playlists[self.current_mood]
        else:
            mood = random.choice(list(playlists.keys()))
            choices = playlists[mood]
        if choices:
            song = random.choice(choices)
            self.player.load_youtube_search_and_autoplay(song)

    def book_double_clicked(self, item):
        webbrowser.open(book_search_url(item.text()))

    def random_book(self):
        if hasattr(self,'current_mood') and self.current_mood:
            choices = books.get(self.current_mood, [])
        else:
            mood = random.choice(list(books.keys()))
            choices = books[mood]
        if choices:
            book = random.choice(choices)
            webbrowser.open(book_search_url(book))

# ---------- Run ----------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = RecommendationApp()
    win.show()
    sys.exit(app.exec())
