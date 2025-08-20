import pandas as pd

df = pd.read_csv('D:\Amit\Python Practical work\pandas_tutorial\orders_beta.csv')
print(df.head(5))

# we have 2 empty values as - NaN

# check for null
print(df.isnull())
print(df.isnull().sum())
print(df.info())


#drop null --> This function will delete all the records where value in NaN
df.dropna(subset=['ship_mode'], inplace=True)
print(df.head(5))


# fill null with an optional value
df['category'] = df['category'].fillna('N/A')
print(df.head(5))

#fill forward, fill backword



#drop duplicates

data = {
    "name": ["Sumit", "Rahul", "Ankit","Sumit"],
    "age": [25, 30, 30,25],
    "salary": [25000, 30000, 35000,25000]
}

df1= pd.DataFrame(data)
print(df1)

print(df1.duplicated())   #by defaut it marks the last value as duplicate
print(df1.duplicated(keep = "last"))  #by defaut it markds the first value as duplicate
print(df1.duplicated(subset= "name", keep = "last"))
df1.drop_duplicates(subset= "name", keep = "last", inplace=True)
print(df1)