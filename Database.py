

TYPES = ("Source", "Resistor", "Key")
PARAMETRS = {
    "Source":{
        "U": float
    },
    "Resistor":{
        "R": float
    },
    "Key":{
        "state": bool
    }
}

class Element:
    def __init__(self, x_start = 0, y_start = 0, x_end = 0, y_end = 0, element_type = TYPES[0], characteristics = "U=0.0;", note = "", id = None):
        self.x_start = int(x_start)
        self.y_start = int(y_start)
        self.x_end = int(x_end)
        self.y_end = int(y_end)
        self.element_type = element_type
        self.characteristics = characteristics
        self.note = note
        self.id = id

    def value(self):
        return(self.x_start, self.y_start, self.x_end, self.y_end, self.element_type, self.characteristics, self.note)