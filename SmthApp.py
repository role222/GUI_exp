import sys

from Application import Application
from MainWindow import MainWindow

#import sqlite3 as sql



if __name__ == "__main__":
    app = Application(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())