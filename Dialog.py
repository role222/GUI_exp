from PySide6.QtWidgets import QDialog, QFrame, QPushButton, QLabel, QDoubleSpinBox, QSpinBox, QCheckBox, QComboBox, QFormLayout, QLineEdit
from PySide6.QtWidgets import QVBoxLayout, QHBoxLayout
from PySide6.QtCore import Slot, Signal
from Database import TYPES, PARAMETRS, Element

PARAMETER_WIDGETS = {
    float: QDoubleSpinBox,
    bool: QCheckBox,
}

class Content(QFrame):

    def __init__(self, parent=None, element=None):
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

        self.__characteristics = QFormLayout()
        self.__characteristics_widget = {}
        ets.currentIndexChanged.connect(self._on_element_type_changed)
        self._on_element_type_changed(ets.currentIndex())
        lay.addLayout(self.__characteristics)

        line = QHBoxLayout()
        self.__start_point_lable = lbl = QLabel(self.tr("Start point:"))
        self.__start_x_spin_box = sxsb = QSpinBox(self)
        self.__start_y_spin_box = sysb = QSpinBox(self)
        line.addWidget(lbl)
        line.addWidget(sxsb)
        line.addWidget(sysb)
        lay.addLayout(line)

        line = QHBoxLayout()
        self.__end_point_lable = lbl = QLabel(self.tr("Start point:"))
        self.__end_x_spin_box = exsb = QSpinBox(self)
        self.__end_y_spin_box = eysb = QSpinBox(self)
        line.addWidget(lbl)
        line.addWidget(exsb)
        line.addWidget(eysb)
        lay.addLayout(line)

        line = QHBoxLayout()
        self.__note_lable = lbl = QLabel(self.tr("Note:"))
        self.__note_text  = txt = QLineEdit(self)
        line.addWidget(lbl)
        line.addWidget(txt)
        lay.addLayout(line)

        if element is not None:
            index = self.__element_type_select.findData(element.element_type)
            if index >= 0:
                self.__element_type_select.setCurrentIndex(index)

            self.__start_x_spin_box.setValue(element.x_start)
            self.__start_y_spin_box.setValue(element.y_start)
            self.__end_x_spin_box.setValue(element.x_end)
            self.__end_y_spin_box.setValue(element.y_end)
            self.__note_text.setText(element.note)

            characterestics = element.characteristics[:-1].split(";")
            for single_data_row in characterestics:
                single_data_parts = single_data_row.split("=")
                if PARAMETRS[element.element_type][single_data_parts[0]] == bool:
                    if single_data_parts[1] == "True":
                        self.__characteristics_widget[single_data_parts[0]].setChecked(True)
                else:
                    state = PARAMETRS[element.element_type][single_data_parts[0]](single_data_parts[1])
                    self.__characteristics_widget[single_data_parts[0]].setValue(state)

    @Slot(int)
    def _on_element_type_changed(self, index):
        element_type = self.__element_type_select.itemData(index)

        while self.__characteristics.rowCount():
            self.__characteristics.removeRow(0)
        self.__characteristics_widget.clear()

        for name, value_type in PARAMETRS[element_type].items():
            self.__characteristics_widget[name] = widget = PARAMETER_WIDGETS[value_type](self)
            self.__characteristics.addRow(name, widget)

    def get_element(self):
        characteristics = ""
        for name, widget in self.__characteristics_widget.items():
            if isinstance(widget, QCheckBox):
                value = widget.isChecked()
            else:
                value = widget.value()
            data = f"{name}={value};"
            characteristics = characteristics + data

        return Element(
            x_start = self.__start_x_spin_box.value(),
            y_start = self.__start_y_spin_box.value(),
            x_end = self.__end_x_spin_box.value(),
            y_end = self.__end_y_spin_box.value(),
            element_type = self.__element_type_select.currentData(),
            characteristics = characteristics,
            note = self.__note_text.text()
        )          

class Buttons(QFrame):
    accepted = Signal()
    rejected = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)

        self.__ok = QPushButton(self.tr("OK"), self)
        self.__cancel = QPushButton(self.tr("Cancel"), self)

        lay = QHBoxLayout(self)
        lay.addStretch()
        lay.addWidget(self.__ok)
        lay.addWidget(self.__cancel)

        self.__ok.clicked.connect(self.accepted.emit)
        self.__cancel.clicked.connect(self.rejected.emit)

class Dialog(QDialog):

    def __init__(self, parent=None, element=None):
        super().__init__(parent)

        self.__content = Content(self, element)
        self.__buttons = Buttons(self)

        lay = QVBoxLayout(self)
        lay.addWidget(self.__content)
        lay.addWidget(self.__buttons)

        self.__buttons.accepted.connect(self.accept)
        self.__buttons.rejected.connect(self.reject)
        
    def get_element(self):
        return self.__content.get_element()