import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QMessageBox, QCheckBox
from PyQt6.QtGui import QIcon, QAction
from PyQt6.QtCore import Qt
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
        self.setWindowIcon(QIcon("Office.ico"))

        # QAction is used for user commands, can be used in menus,
        # toolbars, right click context menu, etc.
        rewardAction = QAction("The Cake is a Lie!", self)
        rewardAction.setShortcut("Ctrl+Q")
        rewardAction.setStatusTip("Leave the App")
        rewardAction.triggered.connect(self.close_application)
        



        # Calls the status bar
        self.statusBar()

        #Creating the main menu
        mainMenu = self.menuBar()
        fileMenu = mainMenu.addMenu('&File')
        editMenu = mainMenu.addMenu('&Edit')
        fileMenu.addAction(rewardAction)

        self.home()

    def home(self):
        # self - create button with this Window() object as parent
        # Qt parent-child relationship implicitly grants several features
        # to the child widget like displaying button inside parent

        btn = QPushButton("Quit", self)
        btn.clicked.connect(self.close_application)

        # sizeHint(), minimumSizeHint() Qt suggestion on what size we should use
        btn.resize(btn.minimumSizeHint())
        btn.move(220,125)

        # Toolbars are specific to the page you are on,
        # so add to the relevant methods, not init

        # Add Toolbar choice
        rewardAction = QAction(QIcon("cake.png"), 'Aperture Science', self)
        rewardAction.triggered.connect(self.close_application)

        # Add the actual toolbar
        self.toolBar = self.addToolBar("Aperture Tools")
        self.toolBar.addAction(rewardAction)

        checkBox = QCheckBox('Enlarge Window', self)
        checkBox.resize(checkBox.sizeHint())
        checkBox.move(100,35)
        # Boolean state, on or off
        checkBox.stateChanged.connect(self.enlarge_window)

        self.show()
 

    def enlarge_window(self, state):
         # PyQt4 used Qt constants where,
         # Qt.Unchecked = 0 
         # 2 Qt.PartiallyChecked = 1
         # 3 Qt.Checked = 2
         # So, widgets come from QtWidgets, but state constants come from Qt under QtCore
         # Alternatively, use self.checkbox.isChecked():
         # PyQt 6 moved the states into enums
        if state == Qt.CheckState.Checked.value:
            self.setGeometry(50, 50, 1000, 600)
        else:
            self.setGeometry(self.win_x, self.win_y, self.w, self.h)
         

              

    # Since close_application does not work for the main window X button,
    # need to override the Qt closeEvent method
    def closeEvent(self, event):
        
        choice = QMessageBox.question(self, 'Portal Out', 
                                      "Are you sure you want to quit?",
                                      QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
        if choice == QMessageBox.StandardButton.Yes:
            print("Portaling Out")
            event.accept()
        else:
            event.ignore()

    # Custom method for event handling
    def close_application(self):
            return self.close()

        

def run():
    app = QApplication(sys.argv)
    window = Window()
    app.exec()

run()