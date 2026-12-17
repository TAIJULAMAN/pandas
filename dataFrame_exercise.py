import pandas as pd


data = {'Name': ['Alice', 'Bob', 'Charlie'], 'Age': [25, 30, 35]}
df = pd.DataFrame(data)
# print(data_frame)

#add custom index
df = pd.DataFrame(data, index=['employee1', 'employee2', 'employee3'])
# print(df)

# print(data_frame.loc['employee2'])  # Accessing the row with index 'employee2'
# print(data_frame.iloc[1])  # Accessing the row at position 1


# add new column
df['Salary'] = [50000, 60000, 70000]
df['Department'] = ['HR', 'Finance', 'IT']
# print(df)

# add new row
new_row = pd.DataFrame([{'Name': 'David', 'Age': 40, 'Salary': 80000}], index=['employee4'])
df = pd.concat([df, new_row])

# add new rows
new_rows = pd.DataFrame([{"Name": "Eve", "Age": 28, "Salary": 55000}, {"Name": "Frank", "Age": 32, "Salary": 65000}, {"Name": "Grace", "Age": 29, "Salary": 58000}], index=['employee5', 'employee6', 'employee7'])
df = pd.concat([df, new_rows])

print(df)