from PySide6.QtWidgets import QMainWindow, QDialog
from MainMenu import MainMenu
from PySide6.QtCore import Slot, Signal

import element_editor_dialog

class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("SmthApp")

        self.__menu_bar = mnu = MainMenu(self)
        self.setMenuBar(mnu)

        mnu.add_requested.connect(self.add_element)

    @Slot()
    def add_element(self):
        dialog = element_editor_dialog.Dialog(self)
        if dialog.exec() != QDialog.Accepted:
            return