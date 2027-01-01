import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset('tips')
# print(df.head())


#1. Convert columns into NumPy arrays

total_bill = np.array(df['total_bill'])
tip = np.array(df['tip'])
# print("Total Bill:", total_bill)
print("Tip : ", tip)



#2. Detect missing values in tip and total_bill (5 marks)

print("Missing values in total_bills:")
print(df['total_bill'].isnull().sum())

print("Missing tips in total_bills")
print(df['tip'].isnull().sum())


#3. Fill missing tip with the median (5 marks)
median_tip = df['tip'].median()
df['tip'] = df['tip'].fillna(median_tip)
print(df['tip'])

#4 Rank coustomers by tip percentage(5m)

# df['Tip_percentage'] = (
#     df['tip'] / df['total_bill']
# ) * 100


# df['rank'] = df['tip_percentage'].rank(
#     ascending=False
# )


# df = df.sort_values(
#     by='tip_percentage',
#     ascending=False
# )


# print(df[['total_bill' , 'tip',
        #   'tip_percentage', 'rank']])



plt.scatter(df['total_bill'], df['tip'])
plt.xlabel('Total Bill')
plt.ylabel('Tip')
plt.title('Total Bill vs Tip')
plt.show()










