import pandas as pd
 
df = pd.read_csv('pandas_practice_orders-v2.csv')

# print(df.to_string())

#whole data frame
# print(df.mean(numeric_only=True))
# print(df.max(numeric_only=True))
# print(df.min(numeric_only=True))
# print(df.sum(numeric_only=True))
# print(df.count())

#single column
# print(df['unit_price'].mean())
# print(df['unit_price'].max())
# print(df['unit_price'].min())
# print(df['unit_price'].sum())
# print(df['unit_price'].count())

#group by example
print(df.groupby('city')['unit_price'].mean())


