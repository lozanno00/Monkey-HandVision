from PyQt5 import QtWidgets
from gui import HandApp
import sys

def main():
    app_qt = QtWidgets.QApplication(sys.argv)
    window = HandApp()
    window.show()
    window.start()
    sys.exit(app_qt.exec_())

if __name__ == "__main__":
    main()
