# Missing values: find the empty cells with isna(), remove rows
# with dropna(), fill with fillna(). On a small table first,
# then on our table.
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

# The data team: are there empty cells? Where?
# An empty cell shows as NaN. In code we write np.nan
t = pd.DataFrame({'item': ['Pen', 'Bag', 'Cap', 'Mug'],
                  'rating': [4.2, np.nan, 3.9, np.nan],
                  'city': ['Pune', 'Goa', np.nan, 'Goa']})
print(t)

# A question we know: which rows are from Goa? A mask with ==
print(t['city'] == 'Goa')

# The same idea for the empty ratings finds nothing
print(t['rating'] == np.nan)

# Why: NaN means unknown. It is not equal to anything,
# not even to another NaN
print(np.nan == np.nan)

# The tool: isna() asks every cell "are you empty?"
print(t.isna())

# True counts as 1, so .sum() counts the empty cells per column
print(t.isna().sum())

# Quick check: what does this print?
s = pd.Series([10, np.nan, 30, np.nan])
print(s.isna().sum(), s.mean())     # mean skips empty cells

# The same line on our table: which columns have empty cells?
print(df.isna().sum())

# Why 21 in calculated_discount? 13 rows have no discounted
# price, 8 other rows have no actual price. No row misses both
both = df['discounted_price'].isna() & df['actual_price'].isna()
print(both.sum())

# The customer experience team: no empty rating in the report
# dropna() removes every row that has an empty cell
print(t.dropna())
print(len(t))                       # t itself did not change

# subset: look only at the rating column
print(t.dropna(subset=['rating']))

# On our table: a plain dropna() against dropna with subset
print(len(df), len(df.dropna()))
print(len(df.dropna(subset=['rating'])))

# Quick check: what does this print?
x = pd.DataFrame({'a': [1, np.nan, 3],
                  'b': [np.nan, 5, 6]})
print(len(x.dropna()),
      len(x.dropna(subset=['a'])))

# Category managers: keep the row, and mark the empty cell
# fillna(value) writes a value into every empty cell
print(t['city'].fillna('Unknown'))

# For numbers: which value? Filling with 0 changes the average
print(t['rating'].mean())
print(t['rating'].fillna(0).mean())

# A safer value: the average of the column
mean_rating = t['rating'].mean()
print(t['rating'].fillna(mean_rating))
print(t['rating'].fillna(mean_rating).mean())   # still 4.05

# Our table: fill into new columns. The original columns still
# show where the empty cells were
mean_rating = df['rating'].mean()
df['rating_filled'] = df['rating'].fillna(mean_rating)
df['category_filled'] = df['category'].fillna('Unknown')

cols = ['rating', 'rating_filled',
        'category', 'category_filled']
print(df[cols].isna().sum())
print(round(mean_rating, 2))        # the value we filled in
print((df['category_filled'] == 'Unknown').sum())

# Should the missing discounts become 0? Look at what it does
d = df['calculated_discount']
print(d.mean().round(2))
print(d.fillna(0).mean().round(2))  # the average drops
