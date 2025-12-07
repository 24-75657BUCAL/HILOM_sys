import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QLabel,
    QCompleter,
    QHBoxLayout
)
from PyQt6.QtGui import (
    QFont, 
    QPixmap,
    QIcon)

from PyQt6.QtCore import QSize

class MainWindow(QWidget):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.setWindowTitle('HILOM')
        self.setGeometry(100, 100, 320, 210)

        choices = ['yes','no']
        click = [QPushButton(choice) for choice in choices]

        common = QCompleter(['admin','user1','user2'])
        fruit = QLineEdit(self)
        fruit.setCompleter(common)

        search_box = QLineEdit()
        search_box.setPlaceholderText('username...')
        pssowrd = QLineEdit(self,echoMode=QLineEdit.EchoMode.Password)

        label = QLabel('login')
        label.setFont(QFont('Arial', 16))
        label2 = QLabel()
        pixamp = QPixmap('logo.jpg')
        label2.setPixmap(pixamp)


        button = QPushButton('Click me')
        button2 = QPushButton('DELETE')
        button2.setIcon(QIcon('trash.jpg'))
        button2.setIconSize(QSize(32, 32))

        button.clicked.connect(self.button_clicked)

        layout = QHBoxLayout()
        set.setLayout(layout)
        for button in click:
            layout.addWidget(button)

        layout = QVBoxLayout()
        self.setLayout(layout)

        layout.addWidget(fruit)
        layout.addWidget(pssowrd)
        layout.addWidget(search_box)
        layout.addWidget(button2)
        layout.addWidget(label2)
        layout.addWidget(label)   
        layout.addWidget(button)

        self.show()

    def button_clicked(self):
        print('clicked')

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    sys.exit(app.exec())
