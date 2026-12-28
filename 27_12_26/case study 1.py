# employee salary management

def calculate_salary(basic):
    hra = basic * 0.20
    da = basic * 10
    gross = basic + hra + da

    return hra,da,gross

def display details(name, basic):
    hra , da , gross = calculate_salary(basic)

    print("Employee Name:", name)
    print("Basic Salary:", basic)
    print("HRA", hra)
    print("Gross Salary", gross)

name = input("Enter employee name:")

basic = float(input("Enter basic salary:"))

display_details(name , basic)