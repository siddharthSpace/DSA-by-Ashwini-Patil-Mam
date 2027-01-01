import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#1 create a Numpy array of total crashes (2m)
df = sns.load_dataset('car_crashes')
print(df.head())

total_crashes  =  np.array(df['total'])
print(total_crashes)


#2 Create a Series for alcohol-related creahes(5m)

alcohol_crashes = pd.Series(df['alcohol'])
print(alcohol_crashes)



#3 Check missing values and fill missing entries in not_distracted using column mean(5m)

print(df.isnull().sum())

mean_value = df['not_distracted'].mean()
print(mean_value)


df['not_distraced'] = df['not_distracted'].fillna(mean_value)
print(df['not_distracted'])


medain_speeding = df['speeding'].medain()
result = df[df['speeding'] > median_speeding]
print(result)




#5 Scatter plot of alcohol vs speeding(8m)

plt.scatter(df['alcohol'] , df['speeding'])
plt.xlabel('Alcohol')
plt.ylabel('Speeding')
plt.title('Alcohol vs Speeding')
plt.show( )