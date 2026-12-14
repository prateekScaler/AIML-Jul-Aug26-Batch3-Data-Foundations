# Our table so far, in one cell: everything we have done to it
# in Classes 8 to 10. Then the last cleaning tool: save the
# table with to_csv, so that we can use it later.
# This file writes t.csv and clean_amazon_data.csv into the
# current folder.
# In Colab, run these four lines first (lines that start with
# ! are commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/101/214/original/amazon_data4.zip"
#   !wget -q $url
#   !unzip -o -q amazon_data4.zip
import numpy as np
import pandas as pd

# Our table so far, in one cell. From Class 8: merge the two
# files, make the prices numbers, add the discount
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
print(df.shape)         # 1,737 rows: say rows, not orders

# From Class 10 and its homework: three more columns.
# Does the description say "durable"? (any capitals)
df['contains_durable'] = df['about_product'].str.contains(
    'durable', case=False, na=False)

# Real dates, then a day name and a month number
df['order_timestamp'] = pd.to_datetime(df['order_timestamp'])
df['day_name'] = df['order_timestamp'].dt.day_name()
df['month'] = df['order_timestamp'].dt.month
print(df.shape)         # 17 columns became 20


# ---------- Saving: to_csv ----------
# The analytics team: save the clean table, to share it
# One switch matters: index=False. See it on a tiny table
t = pd.DataFrame({'item': ['Pen', 'Bag'],
                  'rating': [4.2, 3.9]})

t.to_csv('t.csv')                   # row labels saved too
print(pd.read_csv('t.csv').columns.tolist())

t.to_csv('t.csv', index=False)      # only the real columns
print(pd.read_csv('t.csv').columns.tolist())

# Our table
df.to_csv('clean_amazon_data.csv', index=False)

check = pd.read_csv('clean_amazon_data.csv')
print(len(check))
# A CSV holds plain text: the dates come back as object
print(check['order_timestamp'].dtype)
