# Two charts on one page: plt.subplot(rows, columns, which), then plt.subplots with ax=.
# Not covered in class: study it on your own.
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

# ---- On your own 1: two charts on one page (subplots) ----

monthly = df.groupby('month')['rating'].mean()

plt.figure(figsize=(14, 6))        # one wide page

plt.subplot(1, 2, 1)               # 1 row, 2 columns: chart 1
sns.boxplot(data=big, x='category', y='rating',
            color='skyblue')
plt.xticks(rotation=45)
plt.title('Ratings by category')

plt.subplot(1, 2, 2)               # the same grid: chart 2
plt.bar(monthly.index, monthly.values, color='skyblue')
plt.xticks(monthly.index)
plt.title('Average rating by month')

plt.tight_layout()                 # keep the charts apart
plt.show()

# ---- On your own 2: the same dots, coloured two ways ----

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

sns.scatterplot(data=big, x='discounted_price', y='rating',
                hue='category', ax=axes[0])        # left
axes[0].set_title('Colour: the category')

sns.scatterplot(data=big, x='discounted_price', y='rating',
                hue='contains_durable', ax=axes[1])   # right
axes[1].set_title('Colour: says durable?')

plt.tight_layout()
plt.show()
