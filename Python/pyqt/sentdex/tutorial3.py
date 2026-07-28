import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton
from PyQt6.QtGui import QIcon
# PyQt5+ -> QtCore not needed for simple button clicks (signals),
# but useful when handling low level events like mouse press

class Window(QMainWindow):
    def __init__(self):
        super(Window, self).__init__()

        screen = QApplication.primaryScreen().availableGeometry()
        self.w = 500
        self.h = 300

        # Centering the window
        self.win_y = (screen.height() - self.h)//2
        self.win_x = (screen.width() - self.w)//2

        self.setGeometry(self.win_x, self.win_y, self.w, self.h)
        self.setWindowTitle("PyQT Tutorials")
        self.setWindowIcon(QIcon("./sentdex/Office.ico"))
        self.home()

    def home(self):
        # self - create button with this Window() object as parent
        # Qt parent-child relationship implicitly grants several features
        # to the child widget like displaying button inside parent

        btn = QPushButton("Quit", self)
        btn.clicked.connect(QApplication.quit)

        btn.resize(50,50)
        btn.move(220,125)

        self.show()

def run():
    app = QApplication(sys.argv)
    window = Window()
    app.exec()

run()