class Student:
    name = "Siddharth"
    age = 22

    def display(self):
        print("Name", self.name)
        print("Age ", self.age)

s1 = Student()
s1.display()




class Student:
    def display(self, name , age):
        print("Name :", name)
        print("Age :", age)
    
s1 = Student()
s2 = Student()

s1.display("Rahul", 21)
s2.display("Amit", 22)






class Student:
    def __init__(self, name , age):
        self.name = name
        self.age = age

    def display(self):
        print("Name :", self.name)
        print("Age :", self.age)

s1 = Student("Rahul", 22)
s2 = Student("Amit", 21)

s1.display()
s2.display()
