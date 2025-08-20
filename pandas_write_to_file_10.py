import pandas as pd
from openpyxl import Workbook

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

Union_df = pd.concat([df1,df2], ignore_index=True)
print(Union_df)


# CSV
Union_df.to_csv('D:\\Amit\\Python Practical work\\pandas_tutorial\\Union_Result.csv', index= False)

# xlsx
Union_df.to_excel('D:\\Amit\\Python Practical work\\pandas_tutorial\\Union_Result.xlsx', index= False)

# JSON
Union_df.to_json('D:\\Amit\\Python Practical work\\pandas_tutorial\\Union_Result.json', orient="records", indent=2)


#Read 
# df_excel = pd.read_excel("full_orders.xlsx" , sheet_name='orders1')