def calculate_result(m1, m2 , m3):
    total = m1 + m2 + m3
    percentage = total / 3
    
    if m1 >= 40 and m2 >= 40 and m3 >=40:
        status = "Pass"
    else:
        status = "Fail"
        
    return total, percentage, status

name = input("Enter student name:")

m1 = int(input("Enter marks of subject 1"))
m2 = int(input("Enter marks of subject 2"))
m3 = int(input("Enter marks of subject 3"))

total , percentage , status = calculate_result(m1, m2, m3)

print("Student :", name)
print("Total:", total)
print("Percentage:",percentage)
print("Result:", status)