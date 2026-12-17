import pandas as pd

df = pd.read_csv('pandas_practice_orders-v2.csv')

# print(df)
print(df.to_string())  # Display the entire DataFrame without truncation