# hiloom_pyqt5_mysql.py
# Single-file HiLOOM PyQt5 demo with MySQL integration
# Requires: PyQt5, mysql-connector-python
# pip install PyQt5 mysql-connector-python

import sys, random
from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout, QLabel, QPushButton,
    QListWidget, QListWidgetItem, QStackedWidget, QLineEdit, QTextEdit,
    QComboBox, QCalendarWidget, QGridLayout, QFrame, QScrollArea
)
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt, QDate
import mysql.connector

# ---------- MySQL Helper ----------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",        # <-- your MySQL username
        password="",        # <-- your MySQL password
        database="hiloom"   # <-- make sure this database exists
    )

def save_appointment(info):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO appointments(patient_name, age, contact, gender, address, concern, doctor_id, hospital_id, schedule, time_slot)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, (
        info['name'], info['age'], info['contact'], info['gender'], info['address'],
        info['concern'], info['doctor_id'], info['hospital_id'], info['schedule'], info['time_slot']
    ))
    conn.commit()
    cursor.close()
    conn.close()

# ---------- Styles ----------
APP_STYLE = """
QWidget { background-color: #f6f9f8; }
#sidebar { background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #b6e5d1, stop:1 #9dd8c2); border-right:2px solid #8ccbb1; }
QLabel#title { font-size:24px; font-weight:bold; color:#004c3f; }
QPushButton.primary { background-color:#55c79a; color:white; border-radius:14px; padding:10px 16px; }
QPushButton.black { background-color:#1d5c4d; color:white; border-radius:14px; padding:10px 16px; }
QFrame#card { background:white; border-radius:20px; padding:18px; border:1px solid #dce7e1; }
QLineEdit, QTextEdit, QComboBox { background:#ffffff; border:2px solid #cfe7dd; border-radius:12px; padding:8px; }
QLineEdit:focus, QTextEdit:focus, QComboBox:focus { border:2px solid #81c4aa; }
QListWidget::item { padding:10px; border-radius:10px; color:#004c3f; }
QListWidget::item:selected { background:rgba(255,255,255,0.6); font-weight:bold; }
"""

# ---------- Sample Data ----------
HOSPITALS = [
    {"id":1,"name":"South Haven Mental Wellness Center", "address":"Nasugbu, Batangas, Brgy Uno", "rating":4.5, "distance":"1.8 km"},
    {"id":2,"name":"We Care Hospital", "address":"Nasugbu, Batangas, Brgy Dos", "rating":4.1, "distance":"2.3 km"},
    {"id":3,"name":"Find Hope Clinic", "address":"Nasugbu, Batangas, Brgy Cinco", "rating":4.3, "distance":"3.5 km"},
]

DOCTORS = [
    {"id":1,"name":"Dr Miguel Santos", "years":6, "rating":4.7, "specialty":"CBT, personality disorders, trauma-focused"},
    {"id":2,"name":"Ms Larah Velasco", "years":4, "rating":4.4, "specialty":"Works with young adults"},
    {"id":3,"name":"Dr Arianne Dela Cruz", "years":8, "rating":4.5, "specialty":"CBT, personality & trauma"},
]

# ---------- Screens ----------
class LocationEntry(QWidget):
    def __init__(self, goto_list_cb):
        super().__init__()
        self.goto_list_cb = goto_list_cb
        self._build()
    def _build(self):
        layout = QVBoxLayout()
        title = QLabel("ENTER LOCATION"); title.setObjectName('title')
        subtitle = QLabel("Find nearby hospitals and clinics"); subtitle.setStyleSheet('color:#666')
        form = QVBoxLayout()
        self.city = QLineEdit(); self.city.setPlaceholderText('City *')
        self.province = QLineEdit(); self.province.setPlaceholderText('Province *')
        self.zipcode = QLineEdit(); self.zipcode.setPlaceholderText('Zip Code *')
        form.addWidget(self.city); form.addWidget(self.province); form.addWidget(self.zipcode)
        btn = QPushButton('Find nearby hospitals'); btn.setProperty('class','primary'); btn.clicked.connect(self.on_find)
        layout.addWidget(title); layout.addWidget(subtitle); layout.addLayout(form); layout.addStretch(); layout.addWidget(btn, alignment=Qt.AlignRight)
        self.setLayout(layout)
    def on_find(self): self.goto_list_cb()

class HospitalList(QWidget):
    def __init__(self, goto_detail_cb):
        super().__init__()
        self.goto_detail_cb = goto_detail_cb
        self._build()
    def _build(self):
        layout = QVBoxLayout()
        title = QLabel('Nearby Hospitals & Clinics'); title.setObjectName('title')
        scroll = QScrollArea(); scroll.setWidgetResizable(True)
        content = QWidget(); v = QVBoxLayout()
        for h in HOSPITALS:
            card = QFrame(); card.setObjectName('card'); card.setFrameShape(QFrame.StyledPanel)
            card_layout = QHBoxLayout()
            photo = QLabel(); photo.setFixedSize(96,64); pix = QPixmap(96,64); pix.fill(Qt.lightGray); photo.setPixmap(pix)
            meta = QVBoxLayout(); name = QLabel(h['name']); addr = QLabel(f"{h['address']} — {h['distance']}"); addr.setStyleSheet('color:#666')
            view_btn = QPushButton('View'); view_btn.setProperty('class','black'); view_btn.clicked.connect(lambda _,x=h: self.goto_detail_cb(x))
            meta.addWidget(name); meta.addWidget(addr)
            card_layout.addWidget(photo); card_layout.addLayout(meta); card_layout.addStretch(); card_layout.addWidget(view_btn)
            card.setLayout(card_layout); v.addWidget(card)
        content.setLayout(v); scroll.setWidget(content)
        back = QPushButton('Back'); back.setProperty('class','black'); back.clicked.connect(lambda: print('back pressed'))
        layout.addWidget(title); layout.addWidget(scroll); layout.addWidget(back, alignment=Qt.AlignRight)
        self.setLayout(layout)

class HospitalDetail(QWidget):
    def __init__(self, hospital, goto_doctors_cb):
        super().__init__()
        self.hospital = hospital
        self.goto_doctors_cb = goto_doctors_cb
        self._build()
    def _build(self):
        layout = QVBoxLayout()
        name = QLabel(self.hospital['name']); name.setObjectName('title')
        addr = QLabel(self.hospital['address']); addr.setStyleSheet('color:#666')
        top_row = QHBoxLayout(); top_row.addWidget(name); top_row.addStretch()
        rating_value = round(self.hospital['rating'] + random.uniform(-0.2,0.2),1)
        rating = QLabel(f"★ {rating_value}"); rating.setStyleSheet('font-size:18px; color:#c79f10'); top_row.addWidget(rating)
        graph = QLabel(); graph.setFixedHeight(120); gpix = QPixmap(400,120); gpix.fill(Qt.white); graph.setPixmap(gpix); graph.setStyleSheet('border:1px solid #eee')
        comments = QVBoxLayout(); comments.addWidget(QLabel('"Warm, attentive staff." — Ana')); comments.addWidget(QLabel('"Helped me a lot in my CBT sessions." — Mark'))
        details_btn = QPushButton('View doctor details'); details_btn.setProperty('class','primary'); details_btn.clicked.connect(self.goto_doctors_cb)
        back = QPushButton('Back'); back.setProperty('class','black'); back.clicked.connect(lambda: print('back'))
        layout.addLayout(top_row); layout.addWidget(addr); layout.addWidget(graph); layout.addLayout(comments)
        layout.addStretch(); layout.addWidget(details_btn, alignment=Qt.AlignRight); layout.addWidget(back, alignment=Qt.AlignRight)
        self.setLayout(layout)

class DoctorSelection(QWidget):
    def __init__(self, goto_book_cb):
        super().__init__()
        self.goto_book_cb = goto_book_cb
        self._build()
    def _build(self):
        layout = QVBoxLayout(); title = QLabel('Select Doctor'); title.setObjectName('title'); layout.addWidget(title)
        shuffled_doctors = random.sample(DOCTORS, len(DOCTORS))
        for d in shuffled_doctors:
            card = QFrame(); card.setObjectName('card'); h = QHBoxLayout()
            photo = QLabel(); photo.setFixedSize(64,64); pix = QPixmap(64,64); pix.fill(Qt.gray); photo.setPixmap(pix)
            meta = QVBoxLayout()
            rating_value = round(d['rating'] + random.uniform(-0.2,0.2),1)
            meta.addWidget(QLabel(f"{d['name']} — {rating_value} ★"))
            meta.addWidget(QLabel(f"{d['years']} years — {d['specialty']}"))
            book = QPushButton('Book Appointment'); book.setProperty('class','black'); book.clicked.connect(self.goto_book_cb)
            h.addWidget(photo); h.addLayout(meta); h.addStretch(); h.addWidget(book)
            card.setLayout(h); layout.addWidget(card)
        layout.addStretch(); self.setLayout(layout)

class PersonalInfoForm(QWidget):
    def __init__(self, goto_schedule_cb):
        super().__init__()
        self.goto_schedule_cb = goto_schedule_cb
        self._build()
    def _build(self):
        layout = QVBoxLayout(); title = QLabel('Book Appointment — Personal Information'); title.setObjectName('title')
        form = QGridLayout()
        self.name = QLineEdit(); self.name.setPlaceholderText('Full name')
        self.age = QLineEdit(); self.age.setPlaceholderText('Age')
        self.contact = QLineEdit(); self.contact.setPlaceholderText('Contact number')
        self.gender = QComboBox(); self.gender.addItems(['Prefer not to say','Male','Female','Other'])
        self.address = QLineEdit(); self.address.setPlaceholderText('Address')
        self.concern = QTextEdit(); self.concern.setPlaceholderText('Reason to visit / concern')
        form.addWidget(QLabel('Name'),0,0); form.addWidget(self.name,0,1)
        form.addWidget(QLabel('Age'),0,2); form.addWidget(self.age,0,3)
        form.addWidget(QLabel('Contact'),1,0); form.addWidget(self.contact,1,1)
        form.addWidget(QLabel('Gender'),1,2); form.addWidget(self.gender,1,3)
        form.addWidget(QLabel('Address'),2,0); form.addWidget(self.address,2,1,1,3)
        form.addWidget(QLabel('Concern'),3,0); form.addWidget(self.concern,3,1,1,3)
        next_btn = QPushButton('Next'); next_btn.setProperty('class','black'); next_btn.clicked.connect(self.goto_schedule_cb)
        layout.addWidget(title); layout.addLayout(form); layout.addStretch(); layout.addWidget(next_btn, alignment=Qt.AlignRight)
        self.setLayout(layout)

class ScheduleSelection(QWidget):
    def __init__(self, personal_form):
        super().__init__()
        self.personal_form = personal_form
        self._build()
    def _build(self):
        layout = QVBoxLayout(); title = QLabel('Select Schedule'); title.setObjectName('title'); layout.addWidget(title)
        self.cal = QCalendarWidget(); self.cal.setGridVisible(True); self.cal.setMinimumDate(QDate.currentDate()); layout.addWidget(self.cal)
        self.all_times = ['9AM','10AM','11AM','12PM','1PM','2PM','3PM','4PM','5PM','6PM']
        self.time_buttons = QHBoxLayout(); self.selected_time = None
        for t in random.sample(self.all_times, 6):
            btn = QPushButton(t); btn.clicked.connect(lambda _, x=t: self.select_time(x)); self.time_buttons.addWidget(btn)
        layout.addLayout(self.time_buttons)
        submit = QPushButton('Submit'); submit.setProperty('class','black'); submit.clicked.connect(self.on_submit)
        layout.addStretch(); layout.addWidget(submit, alignment=Qt.AlignRight)
        self.setLayout(layout)
    def select_time(self, t): self.selected_time = t
    def on_submit(self):
        info = {
            'name': self.personal_form.name.text(),
            'age': self.personal_form.age.text(),
            'contact': self.personal_form.contact.text(),
            'gender': self.personal_form.gender.currentText(),
            'address': self.personal_form.address.text(),
            'concern': self.personal_form.concern.toPlainText(),
            'doctor_id': 1,
            'hospital_id': 1,
            'schedule': self.cal.selectedDate().toString("yyyy-MM-dd"),
            'time_slot': self.selected_time or '9AM'
        }
        save_appointment(info)
        print("Appointment saved to MySQL!")

# ---------- Main Window ----------
class MainWindow(QWidget):
    def __init__(self):
        super().__init__(); self.setWindowTitle('HiLOOM - Demo'); self.resize(1000,680); self._build()
    def _build(self):
        main = QHBoxLayout()
        sidebar = QFrame(); sidebar.setObjectName('sidebar'); sidebar.setFixedWidth(220)
        sb_layout = QVBoxLayout(); brand = QLabel('hiloom'); brand.setAlignment(Qt.AlignLeft); brand.setStyleSheet('font-size:18px; font-weight:bold; margin:8px')
        nav = QListWidget(); nav.setSpacing(6)
        for i, t in enumerate(['Home','Journal','Recommend','Appointment','Favorite','History','Profile']): nav.addItem(QListWidgetItem(t))
        nav.setCurrentRow(3); nav.currentRowChanged.connect(self.on_nav_changed)
        sb_layout.addWidget(brand); sb_layout.addWidget(nav); sb_layout.addStretch(); sidebar.setLayout(sb_layout)
        self.stack = QStackedWidget()
        self.page_location = LocationEntry(self.show_hospitals)
        self.page_hospitals = HospitalList(self.show_hospital_detail)
        self.page_detail = HospitalDetail(HOSPITALS[0], self.show_doctors)
        self.page_doctors = DoctorSelection(self.show_personal_info)
        self.page_personal = PersonalInfoForm(self.show_schedule)
        self.page_schedule = ScheduleSelection(self.page_personal)
        def _wrap(page): wrapper = QFrame(); wrapper_layout = QVBoxLayout(); wrapper_layout.addWidget(page); wrapper.setLayout(wrapper_layout); return wrapper
        for w in [self.page_location,self.page_hospitals,self.page_detail,self.page_doctors,self.page_personal,self.page_schedule]:
            self.stack.addWidget(_wrap(w))
        main.addWidget(sidebar); main.addWidget(self.stack, stretch=1); self.setLayout(main)
        self.stack.setCurrentIndex(0)
    def on_nav_changed(self, index): mapping = {0:0,1:0,2:0,3:1,4:0,5:0,6:0}; self.stack.setCurrentIndex(mapping.get(index,0))
    def _find_page_index(self, page_widget):
        for i in range(self.stack.count()):
            w = self.stack.widget(i)
            if w.layout() and w.layout().count()>0:
                if w.layout().itemAt(0).widget() is page_widget: return i
        return -1
    def show_hospitals(self): self.stack.setCurrentIndex(self._find_page_index(self.page_hospitals))
    def show_hospital_detail(self, hospital):
        idx = self._find_page_index(self.page_detail)
        if idx!=-1: old=self.stack.widget(idx); self.stack.removeWidget(old); old.deleteLater()
        self.page_detail = HospitalDetail(hospital,self.show_doctors)
        wrapper = QFrame(); l=QVBoxLayout(); l.addWidget(self.page_detail); wrapper.setLayout(l)
        self.stack.insertWidget(idx if idx!=-1 else self.stack.count(), wrapper)
        self.stack.setCurrentIndex(idx if idx!=-1 else self.stack.count()-1)
    def show_doctors(self): idx=self._find_page_index(self.page_doctors); self.stack.setCurrentIndex(idx if idx!=-1 else 3)
    def show_personal_info(self): idx=self._find_page_index(self.page_personal); self.stack.setCurrentIndex(idx if idx!=-1 else 4)
    def show_schedule(self): idx=self._find_page_index(self.page_schedule); self.stack.setCurrentIndex(idx if idx!=-1 else 5)

# ---------- Run ----------
if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setStyleSheet(APP_STYLE)
    w = MainWindow(); w.show()
    sys.exit(app.exec_())
