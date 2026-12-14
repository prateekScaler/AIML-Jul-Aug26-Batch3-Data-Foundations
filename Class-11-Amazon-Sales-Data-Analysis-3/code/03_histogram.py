# A histogram: cut a number column into bands, count the rows
# in each band, draw one bar per band. First on eight ratings,
# then on the ratings of our table, then with a line for the
# mean, and with 5 and 40 bins.
# In Colab, run these four lines first (lines that start with
# ! are commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/101/214/original/amazon_data4.zip"
#   !wget -q $url
#   !unzip -o -q amazon_data4.zip
import numpy as np
import pandas as pd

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

# The customer experience head: are our customers happy?
# Eight ratings first. The way we know: bands, then counts
r = pd.Series([3.2, 3.7, 3.8, 4.1, 4.2, 4.2, 4.3, 4.4])
bands = pd.cut(r, bins=[3.0, 3.5, 4.0, 4.5])   # Class 9
print(bands.value_counts())

# The tool: a histogram. The same counts, as bars: 1, 2, 5
import matplotlib.pyplot as plt    # the drawing library
import seaborn as sns              # charts from a table

plt.figure(figsize=(6, 4))
sns.histplot(x=r, bins=[3.0, 3.5, 4.0, 4.5])
plt.xlabel('Rating')               # name the x axis
plt.show()

# Our table. The way we know: the summary numbers
print(df['rating'].describe().round(2))

# The histogram: the table, the column, how many bands
plt.figure(figsize=(8, 6))
sns.histplot(data=df, x='rating', bins=15)   # 15 equal bands
plt.show()

# Finish the chart: a line at the mean, a title, axis names
mean_rating = df['rating'].mean()

plt.figure(figsize=(8, 6))
sns.histplot(data=df, x='rating', bins=15,
             color='skyblue')
plt.axvline(mean_rating, color='red',     # a line going up
            linestyle='--',               # dashed
            label=f'Mean: {round(mean_rating, 2)}')
plt.title('How our ratings are spread')
plt.xlabel('Rating')
plt.ylabel('Number of rows')
plt.legend()
plt.show()

# Your turn: the number of bins changes the picture.
# 5 bins: one bar holds almost everything
plt.figure(figsize=(8, 6))
sns.histplot(data=df, x='rating', bins=5)    # try 5, then 40
plt.show()

# 40 bins: gaps, because ratings have one decimal
plt.figure(figsize=(8, 6))
sns.histplot(data=df, x='rating', bins=40)
plt.show()
