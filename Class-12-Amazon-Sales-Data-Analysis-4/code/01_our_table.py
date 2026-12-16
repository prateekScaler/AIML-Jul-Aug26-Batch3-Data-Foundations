# Our table so far, in one cell: the two files merged, the prices as numbers, the discount,
# contains_durable, real dates, day_name and month, and `big` (the four large categories).
#
# In Google Colab, run these lines first to download the two data files:
# url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
# url += "assets/000/101/214/original/amazon_data4.zip"
# !wget -q $url
# !unzip -o -q amazon_data4.zip

# ---- Our table so far, in one cell ----

import numpy as np  # np.nan marks an empty cell
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

orders = pd.read_csv('orders.csv')
products = pd.read_csv('products.csv')
df = pd.merge(orders, products, on='product_id', how='left')

def to_number(price):
    price = str(price).replace('₹', '').replace(',', '')
    return float(price)

df['actual_price'] = df['actual_price'].apply(to_number)
df['discounted_price'] = df['discounted_price'].apply(to_number)

def discount_percent(row):
    saved = row['actual_price'] - row['discounted_price']
    return saved / row['actual_price'] * 100

df['calculated_discount'] = df.apply(discount_percent, axis=1)

df['contains_durable'] = df['about_product'].str.contains(
    'durable', case=False, na=False)  # ignore capitals

df['order_timestamp'] = pd.to_datetime(df['order_timestamp'])
df['day_name'] = df['order_timestamp'].dt.day_name()  # weekday
df['month'] = df['order_timestamp'].dt.month  # month number

big = df.groupby('category').filter(
    lambda g: len(g) >= 30)        # the 4 large categories
print(df.shape, big.shape)
