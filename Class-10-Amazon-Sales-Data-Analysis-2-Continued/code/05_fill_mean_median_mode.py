# Fill empty cells with the mean, the median or the mode?
# Which one fits which column.
# In Colab, run these four lines first (lines that start with
# ! are commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/101/214/original/amazon_data4.zip"
#   !wget -q $url
#   !unzip -o -q amazon_data4.zip
import numpy as np
import pandas as pd

# Our table from Class 8, in one cell: merge the two files,
# make the prices numbers, add the discount column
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
print(df.shape)

# Numbers with a few huge values: the median
p = pd.Series([100, 120, 110, 5000, np.nan])
print(p.mean(), p.median())
print(p.fillna(p.median()).tolist())

# Text, one value clearly the most common: the mode
c = pd.Series(['Pune', 'Goa', 'Goa', 'Goa', np.nan])
print(c.fillna(c.mode()[0]).tolist())

# Text, and a wrong guess would mislead: a word
k = pd.Series(['Laptop', 'Phone', 'Cable', np.nan])
print(k.fillna('Unknown').tolist())

# Our table: rating_count has a few huge values
rc = df['rating_count']
print(rc.mean().round(0), rc.median())
rc_filled = rc.fillna(rc.median())
print(rc_filled.isna().sum())
