# pd.cut: from numbers to bands (Low, Medium, High).
# The if / elif way and its flaw, then bins and labels, then
# price bands and rating bands for our products.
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

# The marketing team: put every product in a price band
# A small table first: five items and their prices.
# The way we know: a function with if / elif, run with .apply
items = pd.DataFrame({
    'item': ['Pen', 'Bag', 'Lamp', 'Shoes', 'Phone'],
    'price': [200, 500, 800, 1500, 3000]})

def label(price):
    if price <= 500:
        return 'Low'
    elif price <= 2000:
        return 'Medium'
    else:
        return 'High'

items['band'] = items['price'].apply(label)    # a new column
print(items)
# The flaw: an empty price falls to else and gets 'High'
print(label(np.nan))

# The tool: pd.cut. 4 edges make 3 bands, one name per band
edges = [0, 500, 2000, 5000]         # the cut points
names = ['Low', 'Medium', 'High']    # band names
items['band_cut'] = pd.cut(items['price'],    # a new column
                           bins=edges, labels=names)
print(items)                    # 500 is Low: the right edge

# Outside the edges, or empty: no band, NaN
odd = pd.Series([0, 500, 6000, np.nan])
print(pd.cut(odd, bins=[0, 500, 2000, 5000],
             labels=['Low', 'Medium', 'High']).tolist())

# Quick check: what does this print?
x = pd.Series([100, 150, 250])
print(pd.cut(x, bins=[0, 100, 200],
             labels=['A', 'B']).tolist())

# Our products. First the range: the edges must cover it
print(df['actual_price'].min(), df['actual_price'].max())

# Edges from the smallest price to the largest
bins = [39, 5000, 20000, 50000, 139900]
labels = ['Low', 'Medium', 'High', 'Very High']
df['price_range'] = pd.cut(df['actual_price'],
                           bins=bins, labels=labels)
print(df['price_range'].value_counts())
print(df['price_range'].isna().sum())   # 10, but 8 are empty

# Why 10? Two products cost exactly 39, the first edge
print((df['actual_price'] == 39).sum(),
      df['actual_price'].isna().sum())

# The fix: start the first edge below the smallest value
bins = [0, 5000, 20000, 50000, 140000]
df['price_range'] = pd.cut(df['actual_price'],
                           bins=bins, labels=labels)
print(df['price_range'].value_counts())
print(df['price_range'].isna().sum())   # only the empty prices

# Another fix: include_lowest=True on the first set of edges
low = pd.cut(df['actual_price'],
             bins=[39, 5000, 20000, 50000, 139900],
             labels=labels, include_lowest=True)
print(low.isna().sum())

# Your turn: the same tool on the ratings
stars = pd.cut(df['rating'], bins=[0, 2, 3.5, 4.5, 5],
               labels=['Poor', 'Average',
                       'Good', 'Excellent'])
print(stars.value_counts())
