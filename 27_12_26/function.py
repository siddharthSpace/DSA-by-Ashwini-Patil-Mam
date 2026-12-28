def calculate_total(price, quantity):
    total = price * quantity
    return total

result = calculate_total(500 , 3)

print("Total amount:", result)

def greet():
    print("Welcome to Python")
greet()



def add(a,b):
    print("sum", a+b)
add(10,30)


# function with return

def calculate_area(length, width):
    area = length * width
    return area

result = calculate_area(10, 5)

print("Area :", result)


# Type of function arguments
# A. Default arguments


def student(name, city="Pune"):
    print(name, city)

student("Rahul")
student("Amit", "Mumbai")

# B Keyword arguments

def employee(name, salary):
    print(name, salary)

employee(salary=3000, name="Rahul")

# C Variable-length arguments(*args)

def total(*numbers):
    print("Sum",sum(numbers))
total(10,20,30,40)


# D Keyword variable length arguments(**kwargs)

def details(**data):
    print(data)

details(name="Rahul", age=22, city="Pune")


# Lambda function

square = lambda x: x* x
print(square(5))

# Recursive function

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
print(factorial(5))

