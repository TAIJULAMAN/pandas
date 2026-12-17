import pandas as pd

df = pd.read_json('pandas_practice_orders-v2.json')
# print(df)
print(df.to_string())  # Display the entire DataFrame without truncation