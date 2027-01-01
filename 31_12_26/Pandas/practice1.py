import pandas as pd

data = {
    'Name' :['Rahul' , 'Amit' , 'Priya'],
    'Marks' : [ 89, 90  , 92]  
}

df = pd.DataFrame(data)
marks = df['Marks']

print(marks)
# print(df)