from PySide6.QtWidgets import QMainWindow
from MainMenu import MainMenu
from PySide6.QtCore import Slot, Signal

import element_editor_dialog

class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("SmthApp")

        self.__menu_bar = mnu = MainMenu(self)
        self.setMenuBar(mnu)

        self.__dialog_test = act = mnu.addAction(self.tr('dialog'))
        act.triggered.connect(self.dialog_test)


    def dialog_test(self):
        dia = element_editor_dialog.Dialog(self)