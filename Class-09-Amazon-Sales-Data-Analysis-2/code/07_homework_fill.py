# Homework 1 (study on your own): fill empty cells with the
# mean, the median or the mode? Which one fits which column.
# In Colab, run these four lines first (lines that start with
# ! are commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/101/214/original/amazon_data4.zip"
#   !wget -q $url
#   !unzip -o -q amazon_data4.zip
import numpy as np
import pandas as pd

# Our table from last class, in one cell: merge the two files,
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
print(df.shape)         # every order, with its product details

# The median: sort the values, take the one in the middle.
# Four prices are near 100, one is 5000, one is empty
p = pd.Series([100, 120, 110, 130, 5000, np.nan])
print(p.mean())      # 1092.0: no price is near this
print(p.median())    # 120.0: the middle value

# Fill the empty cell both ways. Look at the last value
print(p.fillna(p.mean()).tolist())      # fill with the mean
print(p.fillna(p.median()).tolist())    # fill with the median

# On our table: rating_count has 2 empty cells
rc = df['rating_count']
print(rc.isna().sum())
print(rc.mean().round(0), rc.median())    # three times apart
print((rc > rc.mean()).sum(), len(rc))    # rows above the mean

# A few products have lakhs of ratings and pull the mean up.
# So we fill with the median, in a new name (df stays as it is)
rc_filled = rc.fillna(rc.median())
print(rc_filled.isna().sum())

# The ratings stay between 1 and 5: no huge values.
# Mean and median are almost the same, so the mean was fine
print(df['rating'].mean().round(2), df['rating'].median())

# The mode: the most common value. Text has no mean or median
c = pd.Series(['Pune', 'Goa', np.nan, 'Goa'])
print(c.mode())       # a Series: two values can tie
print(c.mode()[0])    # take the word out
print(c.fillna(c.mode()[0]).tolist())

# On our table: the 13 rows with no category
top = df['category'].mode()[0]    # the most common category
print(top)
filled = df['category'].fillna(top)
print(filled.value_counts().head(2))    # 647 + 13 = 660
# Here this misleads: we do not know that these 13 products
# are computer accessories. 'Unknown' (in class) is honest

# Quick check: what does this print?
s = pd.Series([1, 2, 2, np.nan, 9])
print(s.fillna(s.median()).tolist())
