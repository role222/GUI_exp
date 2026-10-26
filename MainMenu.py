from PySide6.QtWidgets import QMenuBar, QMessageBox, QApplication
from PySide6.QtGui import QAction

class MainMenu(QMenuBar):
    def __init__(self, parent=None):
        super().__init__(parent)
        file_menu = self.addMenu("File")


        file_menu.addSeparator()
        quit_action = file_menu.addAction("Quit")
        quit_action.triggered.connect(self._show_quit_dialog)

        about_menu = self.addMenu(self.tr("About"))
        AboutApp = about_menu.addAction(self.tr("About..."))
        AboutApp.triggered.connect(self._show_about_app)

        AboutQt = about_menu.addAction(self.tr("About Qt..."))
        AboutQt.triggered.connect(QApplication.instance().aboutQt)


    def _show_about_app(self):
        QMessageBox.about(self, self.tr("About SmthApp"), self.tr("S.E.W.H. with Pyside6"))

    def _show_quit_dialog(self):
        reply = QMessageBox.question(self, self.tr("Quit"), self.tr("Are you sure you want to quit?"),
                                     QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply == QMessageBox.Yes:
            QApplication.instance().quit()