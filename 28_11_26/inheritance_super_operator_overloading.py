class Employee:
    def __init__(self, name , salary):
        self.name = name 
        self.salary = salary
# operator overloading : defines what '+' does between two employee object
    
    def __add__(self, other):
        return self.salary + other.salary 

class Manager(Employee): # Inheritance
    def __init__(self, name , salary , bonus):
        super().__init__(name , salary) # calls employee .__init__
        self.bonus = bonus

m1 = Manager("Komal", 50000, 10000)
m2 = Manager("Siddharth", 60000, 15000)

print(m1 + m2) #uses __add__ -> o/p : 110000

    