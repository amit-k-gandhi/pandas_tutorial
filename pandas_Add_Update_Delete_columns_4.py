import pandas as pd

df= pd.read_csv('D:\Amit\Python Practical work\pandas_tutorial\orders.csv')
print(df.head(2))

# adding a column to last 
df['Country'] ='India'
print(df.head(2))

#update the existing column
df['Country'] ='USA'
print(df.head(2))

#drop an existing column
df.drop(columns='Country', inplace=True)
print(df.head(2))



# adding a column to last baed on condition
df['Profit_flag'] =1
print(df.head(2))
df.loc[df['profit'] <= 0, 'Profit_flag'] =0
print(df)


# Task to do add a new column by  (if profilt < 0 then loss, if 0-50 low, if >50 high profit)
df['Profit_or_loss'] ='Loss'
print(df.head(2))
df.loc[df['profit'] >=50 ,  'Profit_or_loss' ] ='High Profit' 
df.loc[(df['profit'] >0) & (df['profit'] <50) ,  'Profit_or_loss' ] ='Low Profit' 
print(df.head(20))



# Apply function for data modification
df.drop(columns='Profit_or_loss' , inplace=True)
print(df.head(2))

def profit_loss(profit):
        if profit<0: 
            return "Loss"
        else:
            return "Profit"
    
df['Profit_or_loss'] = df['profit'].apply(profit_loss)
print(df.head(10))