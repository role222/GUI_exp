from PySide6.QtWidgets import QMainWindow, QDialog
from MainMenu import MainMenu
from PySide6.QtCore import Slot, Signal

import Dialog

class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("SmthApp")

        self.__menu_bar = mnu = MainMenu(self)
        self.setMenuBar(mnu)

        mnu.add_requested.connect(self.add_element)

    @Slot()
    def add_element(self):
        dialog = Dialog.Dialog(self)
        if dialog.exec() != QDialog.Accepted:
            return
        element = dialog.get_element()
        print(element.element_type)