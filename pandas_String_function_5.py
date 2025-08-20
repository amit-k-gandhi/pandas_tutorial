import pandas as pd

df= pd.read_csv('D:\Amit\Python Practical work\pandas_tutorial\orders.csv')
print(df.head(2))

#Upper
df['Category_new'] = df['category'].str.upper()
print(df.head(2))
df.drop(columns='Category_new', inplace=True)
print(df.head(2))
