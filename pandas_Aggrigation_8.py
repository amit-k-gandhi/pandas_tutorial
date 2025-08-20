import pandas as pd

df = pd.read_csv('D:\Amit\Python Practical work\pandas_tutorial\orders_beta.csv')
print(df.head(5))

print(df['sales'].sum())
print(df['region'].unique())
print(df['category'].unique())

# category wise total sales
region_wise_sum = df.groupby('region')['sales'].sum()
print(region_wise_sum)

Category_wise_agg = df.groupby('region')['sales'].agg(['min','max','sum'])
print(Category_wise_agg)

Category_wise_agg = df.groupby(['region','category'])['sales'].agg(['min','max','sum'])
print(Category_wise_agg)


# aggrigate multiple columns
multi_agg= df.groupby(['region','category']).agg({'sales':'sum', 'profit':'sum', 'order_id' :'count'})
print(multi_agg)

# give colun aliasing 
multi_agg= df.groupby(['region','category']).agg(total_sales=('sales', 'sum'), total_profit=('profit', 'sum'), order_count=('order_id', 'count'))
print(multi_agg)


# count of value
print(df['category'].value_counts())



#Pivot table
pivot = pd.pivot_table (
df,
index ='region',
columns ='category',
values ='sales',
aggfunc ='sum',
fill_value=0
)

print(pivot)