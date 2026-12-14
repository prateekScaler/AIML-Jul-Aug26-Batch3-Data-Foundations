# Two columns. A scatter plot: one dot per row, for two number
# columns. A line plot: a number over time. Extras: a third
# column as colour (hue), and month names on the axis.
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

# What the charts below need, from our table so far:
# real dates and a month number
df['order_timestamp'] = pd.to_datetime(df['order_timestamp'])
df['month'] = df['order_timestamp'].dt.month
# and the four large categories
big = df.groupby('category').filter(
    lambda g: len(g) >= 30)        # keep groups of 30+ rows
print(len(df), len(big))

# The pricing team: six products. Do costly products sell less?
price = [200, 500, 800, 1500, 3000, 4000]
sold = [90, 70, 65, 40, 20, 12]

plt.scatter(price, sold)     # one dot per product
plt.xlabel('Price')
plt.ylabel('Units sold')
plt.show()

# Why not plt.plot? A line joins the points in the order of
# the list. Another order gives a zigzag that means nothing
mixed_price = [800, 4000, 200, 3000, 500, 1500]
mixed_sold = [65, 12, 90, 20, 70, 40]

plt.plot(mixed_price, mixed_sold)   # the same six products
plt.show()

# Our table: do costlier products get better ratings?
plt.figure(figsize=(8, 6))
sns.scatterplot(data=df, x='discounted_price',
                y='rating',
                alpha=0.5)        # see-through dots
plt.title('Price against rating')
plt.xlabel('Discounted price (rupees)')
plt.ylabel('Rating')
plt.show()

# Extra: a third column, as colour
plt.figure(figsize=(8, 6))
sns.scatterplot(data=big, x='discounted_price',
                y='actual_price',
                hue='category')   # a colour per category
plt.title('Price paid against label price')
plt.xlabel('Price paid (rupees)')
plt.ylabel('Label price (rupees)')
plt.show()

# The store head: did the average rating change in the year?
# A number over time: first the twelve numbers
monthly = df.groupby('month')['rating'].mean()
print(monthly.round(2))

# The line. x: the labels of the Series. y: its values
plt.figure(figsize=(10, 6))
plt.plot(monthly.index, monthly.values,   # months, averages
         marker='o')                      # a dot on each
plt.xticks(monthly.index)                 # a tick per month
plt.grid(True, linestyle='--')            # guide lines
plt.title('Average rating by month')
plt.xlabel('Month')
plt.ylabel('Average rating')
plt.show()

# The same data on the full scale: read the axis first
plt.figure(figsize=(10, 6))
plt.plot(monthly.index, monthly.values, marker='o')
plt.xticks(monthly.index)
plt.ylim(0, 5)                    # the y axis: from 0 to 5
plt.title('Average rating by month')
plt.show()

# Extra: month names. Grouping by the name sorts by the
# alphabet, so a line would join the months in a wrong order.
# [:4] keeps the first four labels
df['month_name'] = df['order_timestamp'].dt.month_name()
by_name = df.groupby('month_name')['rating'].mean()
print(by_name.index.tolist()[:4])

# The fix: keep the number for the order, write the names
names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
         'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

plt.figure(figsize=(10, 6))
plt.plot(monthly.index, monthly.values, marker='o')
plt.xticks(monthly.index, names)   # 12 places, 12 names
plt.title('Average rating by month')
plt.show()
