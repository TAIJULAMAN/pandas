import pandas as pd

df =pd.read_csv('pandas_practice_orders-v2.csv')
# print(df.to_string())

# dhaka_data  = df[df['city'] == 'Rangpur']
# status_data = df[df['status'] == 'pending']
range_data = df[(df['city'] == 'Rangpur') & (df['status'] == 'pending')]
all_data = df[(df['city'] == 'Rangpur') | (df['status'] == 'pending')]


# print(dhaka_data.to_string())
# print(status_data.to_string())
# print(range_data.to_string())
print(all_data.to_string())