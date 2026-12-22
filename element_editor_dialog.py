from PySide6.QtWidgets import QDialog, QFrame, QPushButton, QLabel, QDoubleSpinBox, QSpinBox, QCheckBox, QComboBox
from PySide6.QtWidgets import QVBoxLayout, QHBoxLayout
from PySide6.QtCore import Slot, Signal
from Database import TYPES, PARAMETRS

PARAMETER_WIDGETS = {
    float: QDoubleSpinBox,
    bool: QCheckBox,
}

class Content(QFrame):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(self.tr("Element editor"))

        lay = QVBoxLayout(self)

        line = QHBoxLayout()
        self.__elm_lable = lbl = QLabel(self.tr("Element type:"))
        self.__element_type_select = ets = QComboBox(self)
        for element_type in TYPES:
            ets.addItem(self.tr(element_type), element_type)
        line.addWidget(lbl)
        line.addWidget(ets)
        lay.addLayout(line)

        # cell = QVBoxLayout()
        # #cell.setSpacing(0)
        # line.addLayout(cell)
        # self.__elem_label = lbl = QLabel(self.tr("Element label"), self)
        # self.__elem_name_edit = ene = QLineEdit(self)
        # cell.addWidget(lbl)
        # cell.addWidget(ene)

        # cell = QVBoxLayout()
        # #cell.setSpacing(0)
        # line.addLayout(cell)
        # self.__elem_type_label = lbl = QLabel(self.tr("Element type"), self)
        # self.__elem_type_combo = etc = QComboBox(self)
        # cell.addWidget(lbl)
        # cell.addWidget(etc)


class Buttons(QFrame):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.__ok = QPushButton(self.tr("OK"), self)
        self.__cancel = QPushButton(self.tr("Cancel"), self)

        lay = QHBoxLayout(self)
        lay.addStretch()
        lay.addWidget(self.__ok)
        lay.addWidget(self.__cancel)

        # self.__ok.clicked.connect(self.accepted)
        # self.__cancel.clicked.connect(self.rejected)

class Dialog(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.__content = Content(parent=self)
        self.__buttons = Buttons(parent=self)

        lay = QVBoxLayout(self)
        lay.addWidget(self.__content)
        lay.addWidget(self.__buttons)

        # self.__buttons.rejected