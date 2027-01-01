import matplotlib.pyplot as plt

months = ['Jan' , 'Feb', 'Mar', 'Apr', 'May']
sales = [100 , 150 ,120 ,200 ,250]

plt.plot(months , sales , marker = 'o', label='Sales')
plt.title('Monthly sales ')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.legend()
plt.grid(True)
plt.show()