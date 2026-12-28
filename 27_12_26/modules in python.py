# import math

# print(math.sqrt(25))
# print(math.factorial(5))
# print(math.pi)


# from math import sqrt

# print(sqrt(64))



# import math as m
# print(m.sqrt(100))


# from math import *
# print(sqrt(49))
# print(pow(2, 3))




# import math

# print(math.sqrt(36))
# print(math.factorial(5))
# print(math.ceil(4.2))
# print(math.floor(4.8))



# import random

# print(random.randint(1, 100))
# print(random.choice(["python ", "Java ", "C++"]))





# import datetime

# today = datetime.data.today()

# print("Today's date:", today)







import billing

price = float(input("Enter product price: "))
quantity = int(input("Enter Quantity:"))

total = billing.calculate_bill(price, quantity)

discount = billing.calculate_discount(total)

final_amount = total - discount

print("Total bill :", total)
print("Discount :", discount)
print("Final amount:", final_amount)








