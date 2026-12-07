# .apply: run your own function. On every value of a column, on
# every row of a table (axis=1), or on whole columns.
# In Colab, run these four lines first (lines that start with ! are
# commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/101/214/original/amazon_data4.zip"
#   !wget -q $url
#   !unzip -o -q amazon_data4.zip
import pandas as pd

# The two files, and the left merge from 02_merge.py
orders = pd.read_csv('orders.csv')
products = pd.read_csv('products.csv')
df = pd.merge(orders, products, on='product_id', how='left')

# Recall NumPy: np.vectorize ran a one-number function on every
# element of an array. Pandas has this built in: .apply
import numpy as np

def tag(r):
    if r >= 4:
        return 'good'
    return 'ok'

arr = np.array([4.5, 3.2, 4.0])
print(np.vectorize(tag)(arr))    # NumPy: wrap the function first

s = pd.Series([4.5, 3.2, 4.0])
print(s.apply(tag))              # Pandas: the same function, no wrapping
# Both call tag once per value: convenient, not fast

# Marketing: the review titles in capital letters
titles = pd.Series(['good', 'value for money', 'bad'])

def shout(t):
    return t.upper()        # one value in, one value out

print(titles.apply(shout))  # no brackets after shout
print(titles)               # the original is not changed

# lambda: a short way to write a one-line function
print(titles.apply(lambda t: t.upper()))

# Quick check: what does this print?
s = pd.Series([2, 5, 10])

def double(x):
    return x * 2

print(s.apply(double).sum())

# The pricing team: the prices are text, like ₹1,099
# Last class's way: slice the text, then pd.to_numeric
p = products['actual_price']
cut = p.str[1:]                        # drops the ₹, not the comma
nums = pd.to_numeric(cut, errors='coerce')
print(nums.head(3))                    # 1,099 became NaN, silently
print(p.count(), nums.count())         # 1457 went in, 529 came out
# The flaw: a slice cuts by position; the comma has no fixed position

# So: a rule for one price, then .apply
# First make the function work on one price
def to_number(price):
    price = str(price).replace('₹', '').replace(',', '')
    return float(price)

print(to_number('₹1,099'))

# Then apply it to the two price columns. Run these lines once
df['actual_price'] = df['actual_price'].apply(to_number)
df['discounted_price'] = df['discounted_price'].apply(to_number)
print(df[['actual_price', 'discounted_price']].head(3))
print(df['actual_price'].mean().round(1))    # the average price

# axis is a direction of travel: 0 is down, 1 is across
t = pd.DataFrame({'mon': [1, 2], 'tue': [10, 20]})
print(t.sum(axis=0))    # down each column: one total per column
print(t.sum(axis=1))    # across each row: one total per row

# The pricing team: how many percent off is each product?
# That needs two values from the same row
tiny = pd.DataFrame({'actual_price': [1000.0, 500.0],
                     'discounted_price': [800.0, 250.0]})

def discount_percent(row):
    saved = row['actual_price'] - row['discounted_price']
    return saved / row['actual_price'] * 100

print(tiny.apply(discount_percent, axis=1))    # across: one row at a time

# On the real table: a new column, calculated_discount
df['calculated_discount'] = df.apply(discount_percent, axis=1)
print(df[['actual_price', 'discounted_price',
          'calculated_discount']].head(3))
print(df['calculated_discount'].mean().round(1))

# "Show me 3 ways": the same with maths on whole columns.
# Shorter and much faster than a row function
fast = ((df['actual_price'] - df['discounted_price'])
        / df['actual_price'] * 100)
print(fast.head(3))
print(fast.mean().round(1))

# The customer experience team: the best rating and the smallest
# number of ratings. Without axis=1, each function gets a column
def max_rating(series):
    return series.max()

def min_rating_count(series):
    return series.min()

cols = products[['rating', 'rating_count']]
print(cols.apply([max_rating, min_rating_count]))
