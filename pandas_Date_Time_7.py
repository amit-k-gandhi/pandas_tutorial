import pandas as pd


# Convert staring date format to DATETIME
df = pd.read_csv('D:\Amit\Python Practical work\pandas_tutorial\orders_beta.csv')
print(df.head(5))
print(df.dtypes)
df['order_date'] = pd.to_datetime(df['order_date'], format='%d-%m-%Y')
df['ship_date'] = pd.to_datetime(df['ship_date'], format='%d-%m-%Y')
df['Year'] = df['order_date'].dt.year
df['Year'] = df['order_date'].dt.month
print(df.head(5))
print(df.dtypes)

# Filtering records with date
filter_condition = df['order_date'] > '2021-01-01'
print(df[filter_condition])
print(df[df['order_date'] > '2021-01-01'])

#Sort based on dates
print(df.sort_values('order_date'))

# date diff
df['transit_days'] = (df['ship_date'] - df['order_date']).dt.days
print(df)