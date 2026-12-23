from PySide6.QtWidgets import QMenuBar, QMessageBox, QApplication
from PySide6.QtCore import Signal, Slot

class MainMenu(QMenuBar):
    add_requested = Signal()
    edit_requested = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.__file_menu = file_menu = self.addMenu("File")

        
        file_menu.addSeparator()
        self.__quit_action = act = file_menu.addAction("Quit")
        act.triggered.connect(self._show_quit_dialog)

        self.__about_menu = am = self.addMenu(self.tr("About"))
        self.__about_action = act = am.addAction(self.tr("About..."))
        act.triggered.connect(self._show_about_app)
        self.__aboutQt_action = act = am.addAction(self.tr("About Qt..."))
        act.triggered.connect(self._show_aboutQt)

        self.__elements = am = self.addMenu(self.tr("Elements"))
        self.__element_add = act = am.addAction(self.tr("Add"))
        act.triggered.connect(self._show_element_adder)
        self.__element_edit = act = am.addAction(self.tr("Edit chosen"))
        act.triggered.connect(self._show_element_editor)
        self.__element_delete = act = am.addAction(self.tr("Delete chosen"))
        act.triggered.connect(self._show_element_deleter)

    @Slot()
    def _show_element_adder(self):
        self.add_requested.emit()

    @Slot()
    def _show_element_editor(self):
        self.edit_requested.emit()

    @Slot()
    def _show_element_deleter(self):
        pass
       
    @Slot()
    def _show_about_app(self):
        QMessageBox.about(self, self.tr("About SmthApp"), self.tr("S.E.W.H. with Pyside6"))

    @Slot()
    def _show_aboutQt(self):
        QApplication.aboutQt()

    @Slot()
    def _show_quit_dialog(self):
        reply = QMessageBox.question(self, self.tr("Quit"), self.tr("Are you sure you want to quit?"),
                                     QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply == QMessageBox.Yes:
            QApplication.quit()