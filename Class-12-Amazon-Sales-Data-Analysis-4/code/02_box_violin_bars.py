# A number by a category: a box plot of nine delivery times, one box per category,
# a violin plot (extra), and grouped bars with hue.
#
# In Google Colab, run these lines first to download the two data files:
# url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
# url += "assets/000/101/214/original/amazon_data4.zip"
# !wget -q $url
# !unzip -o -q amazon_data4.zip

# ---- the table (the same cell as in 01_our_table.py) ----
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

# ---- Four categories, almost the same median ----

print(big.groupby('category')['rating'].median())

print(big.groupby('category')['rating'].describe().round(2))

# ---- A box plot: five numbers as a picture ----

mins = pd.Series([25, 23, 45, 34, 21, 23, 26, 67, 89])
print(mins.describe())

plt.figure(figsize=(4, 6))
plt.boxplot(mins)            # five numbers, drawn
plt.ylabel('Minutes')
plt.show()

# ---- Ratings by category: four boxes side by side ----

plt.figure(figsize=(10, 6))
sns.boxplot(data=big, x='category',   # one box per category
            y='rating',               # of this number
            color='skyblue')
plt.title('Ratings by category')
plt.show()

# ---- Extra: a violin plot, a box plot with a shape ----

plt.figure(figsize=(10, 6))
sns.violinplot(data=big, x='category', y='rating',
               inner='quartile',     # lines at 25, 50, 75%
               color='skyblue')
plt.title('Ratings by category')
plt.show()

# ---- Grouped bars: two categories at once ----

# the rows where contains_durable is True
durable = big[big['contains_durable'] == True]

# their average rating, per category
print(durable.groupby('category')['rating'].mean().round(2))

# the rows where contains_durable is False
others = big[big['contains_durable'] == False]

# their average rating, per category
print(others.groupby('category')['rating'].mean().round(2))

plt.figure(figsize=(10, 6))
sns.barplot(data=big, x='category', y='rating',
            hue='contains_durable',   # two bars per category
            errorbar=None)            # plain bars
plt.legend(title='Says durable?',
           loc='lower right')         # off the bar tops
plt.title('Average rating: durable or not')
plt.ylabel('Average rating')
plt.show()

# ---- Bar plot: average or total? And is it a histogram? ----

plt.figure(figsize=(8, 4))
sns.barplot(data=big, x='category',
            y='discounted_price',    # the number
            errorbar=None, color='skyblue')
plt.title('Average price')
plt.show()

plt.figure(figsize=(8, 4))
sns.barplot(data=big, x='category',
            y='discounted_price',
            estimator='sum',         # total, not average
            errorbar=None, color='skyblue')
plt.title('Total sales')
plt.show()
