import pandas as pd

# 1 define a dictonary where we have data
data = {
    "name": ["Sumit", "Rahul", "Ankit"],
    "age": [25, 30, 35],
    "salary": [25000, 30000, 35000]
}

# create dataframe from data structure
df= pd.DataFrame(data)
print(df.to_string())


# 2 - Create dataframe by reading csv
df1 = pd.read_csv("D:\Amit\Python Practical work\pandas_tutorial\orders.csv")
print(df1.head(5))
print(df1.tail(5))
print(df1.describe)
print(df1.dtypes)
print(df1.info())
print(df1.columns)


# 3- rename column from data frame
print(df1.head(3))
print(df1.columns)
df1.columns =['order_id_key', 'order_date', 'ship_date', 'ship_mode', 'customer_id',
              'region', 'product_id', 'category', 'sales', 'quantity', 'profit']
print("modified order_id to order_id_key")
print(df1.columns)
print(df1.head(3))


# 4- load csv in data frame without heaers. And add headers manaully
df2 = pd.read_csv("D:\Amit\Python Practical work\pandas_tutorial\orders.csv", header =None)
print(df2.head(3))
df2.columns =['order_id', 'order_date', 'ship_date', 'ship_mode', 'customer_id',
              'region', 'product_id', 'category_id', 'sales', 'quantity', 'profit']
print(df2.head(3))


# 4 - selection specific no. of columns from data frame - by creating list of columns we need
print("\nselect only few columns as per need")
df_small = df1[['order_id_key', 'order_date', 'ship_date']]
print(df_small.head(2))
print(df_small['order_id_key'].head(2))
print(type(df_small))

# Note --> Data frame with single column called as Series


# 5 - select only specific rows based on Index
print("\nselect only few rows as per need")
print(df1.iloc[0:4])
print(df1.iloc[:4])
print(df1.iloc[[0,3]])


# 6 - select specific column with specific rows
print(df1.iloc[[0,3], 0:2])   # we can add the second index value for headers (starts from 0)
print(df1.loc[[0,3], ['order_id_key', 'order_date', 'ship_date']])


# 7 - We can set other column from data frame as index
# just print
print(df1.set_index('order_id_key').head(3))

# want to modify data frame then 
print("\nIndex modified- Order ID column set as Index")
df1.set_index('order_id_key', inplace=True)
print(df1.head(3))

# find value based on index value ex: based on order id
print("\nFetching vlaue of an OrderID with some columns")
print(df1.loc[['CA-2020-152156'], ['order_date', 'ship_date']])
print(df1.loc[['CA-2020-152156','CA-2020-138688'], ['order_date', 'ship_date', 'ship_mode', 'customer_id']])

# reset index back to int index (default)
print("\nRe-setting index to dafault")
df1.reset_index( inplace= True)
print(df1.head(2))