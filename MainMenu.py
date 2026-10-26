from PySide6.QtWidgets import QMenuBar

class MainMenu(QMenuBar):
    def __init__(self, parent=None):
        super().__init__(parent)
        file_menu = self.addMenu("File")


        file_menu.addSeparator()
        quit_action = file_menu.addAction("Quit")


        about_menu = self.addMenu(self.tr("About"))
        AboutApp = about_menu.addAction(self.tr("About..."))
        AboutQt = about_menu.addAction(self.tr("About Qt..."))