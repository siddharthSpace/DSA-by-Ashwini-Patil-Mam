class Vehicle:
    def __init__(self, color):
        self.color = color
    
class Car(Vehicle):
    def __init__(self, color , doors):
        super().__init__(color) # let the parent set the color 
        self.doors = doors # the child sets the doors
