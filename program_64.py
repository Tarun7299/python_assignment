
class Printer:
    def __init__(self, capacity, color, printer_type):
        self.capacity = capacity
        self.color = color
        self.printer_type = printer_type

    def display(self):
        print("Print Capacity:", self.capacity)
        print("Color:", self.color)
        print("Printer Type:", self.printer_type)
        print("Object Identity:", id(self))
        print()


printer1 = Printer(20, "Color", "Inkjet")
printer2 = Printer(30, "Mono", "Laser")
printer3 = Printer(25, "Color", "Laser")

print("Printer 1")
printer1.display()

print("Printer 2")
printer2.display()

print("Printer 3")
printer3.display()
