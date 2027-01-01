import matplotlib.pyplot as plt

hours = [0, 1, 2, 3, 4, 5]
marks = [40, 50, 60, 75, 82, 90]

plt.scatter(hours, marks)
plt.xlabel('Study hours')
plt.ylabel('Marks')
plt.title('Study Hours vs Marks')
plt.tight_layout()
plt.show()

all_marks = [45, 55, 60, 65, 70, 70, 80, 85, 90]
plt.hist(all_marks, bins=5)
plt.xlabel('Marks')
plt.ylabel('Frequency')
plt.title('Marks Distribution')
plt.tight_layout()
plt.grid(True)
plt.show()