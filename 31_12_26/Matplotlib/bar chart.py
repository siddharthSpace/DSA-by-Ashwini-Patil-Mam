import matplotlib.pyplot as plt

students = ['Amit', 'Rahul', 'Priya', 'Sneha']
marks = [75,85,90,65]

plt.bar(students, marks)
plt.title('Student Marks')
plt.xlabel('Students')
plt.ylabel('Marks')
plt.show()