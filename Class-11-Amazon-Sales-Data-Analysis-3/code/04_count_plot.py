# A count plot: value_counts(), drawn. One bar per category.
# Then the names turned, the bars lying down, and the table
# big (the four large categories) for the later charts.
# Extra: the histogram and the bar chart in plain Matplotlib.
# In Colab, run these four lines first (lines that start with
# ! are commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/101/214/original/amazon_data4.zip"
#   !wget -q $url
#   !unzip -o -q amazon_data4.zip
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt    # the drawing library
import seaborn as sns              # charts from a table

# Our table, in one cell (every line is from Class 8): merge
# the two files, make the prices numbers, add the discount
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

# Category managers: which categories fill our catalogue?
# The way we know: value_counts()
print(df['category'].value_counts())

# The tool: a count plot. The long names run into each other
plt.figure(figsize=(8, 6))
sns.countplot(data=df, x='category')   # one bar per category
plt.show()

# A styling tip: turn the names, then add title and labels
plt.figure(figsize=(8, 6))
sns.countplot(data=df, x='category', color='skyblue')
plt.xticks(rotation=45)                # turn the names
plt.title('Rows in each category')
plt.xlabel('Category')
plt.ylabel('Number of rows')
plt.show()

# Your turn: y= instead of x=. The bars lie down
plt.figure(figsize=(8, 6))
sns.countplot(data=df, y='category', color='skyblue')
plt.show()

# For the charts that follow: keep the four large categories
big = df.groupby('category').filter(
    lambda g: len(g) >= 30)        # keep groups of 30+ rows
print(len(df), len(big))

# Extra: the same two charts with Matplotlib alone.
# plt.hist takes the values themselves; we drop the empty
# cells first
plt.figure(figsize=(8, 6))
plt.hist(df['rating'].dropna(), bins=15,   # no empty cells
         color='skyblue')
plt.title('How our ratings are spread')
plt.show()

# Matplotlib does not count: we count, then give the names
# and the heights
counts = df['category'].value_counts()   # we count

plt.figure(figsize=(8, 6))
plt.bar(counts.index, counts.values,     # names, heights
        color='skyblue')
plt.xticks(rotation=45)
plt.title('Rows in each category')
plt.show()
