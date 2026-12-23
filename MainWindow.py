from PySide6.QtWidgets import QMainWindow, QDialog, QMessageBox
from MainMenu import MainMenu
from PySide6.QtCore import Slot, Signal

import Database
import Dialog

class MainWindow(QMainWindow):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.smth = Database.Element()

        self.setWindowTitle("SmthApp")

        self.__menu_bar = mnu = MainMenu(self)
        self.setMenuBar(mnu)

        mnu.add_requested.connect(self._add_element)
        mnu.edit_requested.connect(self._edit_element)

    def current(self):
        return self.smth

    @Slot()
    def _add_element(self):
        dialog = Dialog.Dialog(self)
        if dialog.exec() != QDialog.Accepted:
            return
        self.smth = dialog.get_element()
    
    @Slot()
    def _edit_element(self):
        element = self.current()
        if element is None:
                QMessageBox.information(
                    self,
                    self.tr('Редактирование'),
                    self.tr('Выберите изделие в списке.')
                )
                return
        dialog = Dialog.Dialog(self, element)
        if dialog.exec() != QDialog.Accepted:
            return
        self.smth = dialog.get_element()