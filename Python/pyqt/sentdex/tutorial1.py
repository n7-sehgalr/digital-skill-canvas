import sys
# QtGui and QtCore main components. For anything GUI, need QtGui
# from PyQt4 import QtGui
# PyQt5+ -> QtGui split into multiple modules, widget classes moved to QtWidgets
from PyQt6 import QtWidgets

#App definition. sys.argv to allow arguments from CLI
app = QtWidgets.QApplication(sys.argv)  

#Defining the window
window = QtWidgets.QWidget()

# To make screen size/scale agnostic. 
# Also refers primary screen for screen number agnostic
# E.g. 125% scaling on desktop display settings
screen = app.primaryScreen().availableGeometry() 

w = 500
h = 300
x = screen.width() - w
y = 0
window.setGeometry(x, y, w, h) # (x,y, w, h). 0,0 is top-left 
window.setWindowTitle("PyQT Tutorials")

# show the gui, graphics take memory, best to build in 
# background and then show it up. That's what is happening here
window.show()

# Event loop, keeps the window running
app.exec()
