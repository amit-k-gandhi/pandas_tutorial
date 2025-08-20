import pandas as pd

df= pd.read_csv('D:\Amit\Python Practical work\pandas_tutorial\orders.csv')
print(df.head(4))


# filter based on column values
filter_condition = (df['region'] =='South') & (df['profit'] > 0)
print(df.loc[filter_condition, ['order_id','order_date','region']])
print(df.loc[filter_condition])
print(df.loc[(df['region'] =='South') & (df['profit']>0), ['order_id','order_date','region']])

# operators are :   (AND &,   OR |,  NOT )

#Revert filter, it will show all results apart from filter

print(df.loc[~(df['region'] =='South') & (df['profit']>0), ['order_id','order_date','region']])