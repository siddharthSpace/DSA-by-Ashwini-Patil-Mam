# class Student:
#     def __init__(self, name , roll_no , marks):
#         self.name = name
#         self.roll_no = roll_no
#         self.marks = marks
    
#     def display(self):
#         print("Name:", self.name)
#         print("Roll No:", self.roll_no)
#         print("Marks :", self.marks)

# s1 = Student("Siddharth", 101 ,99)
# s1.display()






# class Rectangle:
#     def __init__(self, length , breadth):
#         self.length = length
#         self.breadth = breadth

#     def area(self):
#         print("Area:", self.length * self.breadth)
    
#     def perimeter(self):
#         print("Perimeter:", 2 *(self.length + self.breadth))
    
# r = Rectangle(10 , 5)

# r.area()
# r.perimeter()





class BankAccount:
    def __init__(self, balance):
        self.__balance = balance
    
    def get_balance(self):
        return self.__balance
    
    def set_balance(self):
        if balance > 0:
            self.balance = balance
        else:
            print("Invalid balance")
    
b= BankAccount(5000)
print("Old Balance:", b.get_balance())

b.set_balance(8000)
print("New Balance:", b.get_balance())