import pandas as pd

df = pd.read_csv('D:\Amit\Python Practical work\pandas_tutorial\orders.csv')
print(df.head(4))

#sort by Index
print(df.sort_index().head(3))  #by default asc
print(df.sort_index(ascending=False).head(3)) # we can sort in reverse

# Sort in main data frame in reverse order
print(df.sort_index(ascending=False, inplace=True))
print (df.head(3))

# Revert sort to dafault get default dataframe
print(df.sort_index(ascending=True, inplace=True))
print (df.head(3))


## Sort by values in the data frame for one or multiple columns
print(df.sort_values('sales').head(5))
df.sort_values(['quantity','profit'],ascending=[True,False], inplace=True)
print("Data frame after Sorting of columns")
print(df)

####### When we reset a index, the old index column will be there in df as new column
# reset index 

print(df.reset_index())

print(df.reset_index(drop=True, inplace=True))   
print(df)