import pandas as pd 

data = {
    'Name'  :['Amit', 'Rahul', 'Priya', 'Sneha', 'Rohan'],
    'Age'   :[21, 22 ,20 , 21 ,23],
    'Marks' :[85 ,65 ,92 , 78 , 55],
    'City'  :['Pune', 'Mumbai', 'Pune', 'Nashik', 'Mumbai']
}

df = pd.DataFrame(data)
print(df)

# Inspect and Select data

print(df.head())     # first five rows
print(df.tail())     # last five rows
print(df.columns)     # (rows , columns)
print(df.info())     # data types and non-null counts
print(df.describe()) # numerical summary

print(df['Name'])
print(df[['Name' , 'Marks']])
print(df.loc[ 0 , 'Name'])   # label-based selection
print(df.iloc[0 , 2])        # position-based selection



# Filter , sort and create columns

print(df[df['Marks'] > 75 ])
print(df[df['City'] == 'Pune'])

sorted_df = df.sort_values(by='Marks', ascending=False)
print(sorted_df)
df['Result'] = df['Marks'].apply(
    lambda x : 'Pass' if x >= 40 else 'Fail'
)
print(df)


#Statistics , grouping and missing values 

print(df['Marks'].mean())
print(df['Marks'].max())
print(df['Marks'].min())
print(df['Marks'].sum())

print(df.groupby('City')['Marks'].mean())

print(df.isnull().sum())
df['Marks'] = df['Marks'].fillna(df['Marks'].mean())
df = df.dropna()       # remove rows conttaining missing values
df = df.drop_duplicates()


# Read and Write CSV Files

df = pd.read_csv('students.csv')
print(df.head())
df.to_csv('student_output.csv', index=False)



