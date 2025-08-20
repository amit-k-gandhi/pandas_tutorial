import pandas as pd

df_orders =  pd.read_csv('D:\\Amit\\Python Practical work\\pandas_tutorial\\orders.csv')
df_returns = pd.read_csv('D:\\Amit\\Python Practical work\\pandas_tutorial\\returns.csv')
print(df_orders.head(5))
print(df_returns.head(5))

# Now merge/join both data frame to prepare some result

Inner_df = pd.merge(left = df_orders, right= df_returns, on ='order_id', how = 'inner')
print(Inner_df)

print(Inner_df.groupby('return_reason').agg(total_loss = ('sales', 'sum')))




######## UNION

emp1 = {"id":[1,2,3],
      "name":["Ankit","Sumit","Amit"],
      "salary":[100,200,300]}
emp2 = {"id":[4,5,6],
      "name":["Nachiket","Rahul","Vinay"],
      "salary":[400,500,600]}

df1 = pd.DataFrame(emp1)
df2 = pd.DataFrame(emp2)

print(df1)
print(df2)

Union_df = pd.concat([df1,df2])
Union_df = pd.concat([df1,df2], ignore_index=True)
print(Union_df)


