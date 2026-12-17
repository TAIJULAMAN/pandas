import pandas as pd

df = pd.read_csv('pandas_practice_orders-v2.csv')

#selection by column
# print(df["customer_name"].to_string())  # Display the entire column without truncation
# print(df[["customer_name", "order_date"]].to_string())  # Display multiple columns without truncation

#selection by row
print(df.iloc[0])  # Display the first row

#selection by rows
print(df.iloc[0:3])  # Display the first three rows

#selection by row and column
print(df.iloc[0:20, 0:2])  # Display the first twenty rows and first two columns.
