from PySide6.QtWidgets import QMainWindow
from MainMenu import MainMenu

class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("SmthApp")
        self.menu_bar = MainMenu(self)
        self.setMenuBar(self.menu_bar)