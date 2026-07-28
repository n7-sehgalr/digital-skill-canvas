import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtGui import QIcon

# Tutorial 1 in OOP
class Window(QMainWindow):
    def __init__(self):
        super(Window, self).__init__()

        screen = QApplication.primaryScreen().availableGeometry()
        self.w = 500
        self.h = 300
        self.win_y = 0
        self.win_x = screen.width() - self.w

        self.setGeometry(self.win_x, self.win_y, self.w, self.h)
        self.setWindowTitle("PyQT Tutorials")
        self.setWindowIcon(QIcon("./sentdex/Office.ico"))
        self.show()

app = QApplication(sys.argv)
window = Window()
app.exec()