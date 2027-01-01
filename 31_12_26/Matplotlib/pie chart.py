import matplotlib.pyplot as plt

subject = ['Python' , 'java' , 'C++' , 'React']
marks = [85 , 75 , 90 , 70]

plt.pie(marks , label=subjects )
plt.title('Subject Performance')
plt.show()