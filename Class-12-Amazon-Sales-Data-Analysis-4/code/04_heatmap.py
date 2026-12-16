# The table of correlations as colours: sns.heatmap, with annot, fmt and cmap.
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

# ---- Every pair of our columns, as a number ----

corr_cols = ['rating', 'discounted_price', 'actual_price',
             'rating_count', 'calculated_discount']
corr_matrix = df[corr_cols].corr()
print(corr_matrix.round(2))

# ---- A heatmap: the numbers, as colours ----

sns.heatmap(corr_matrix)      # one coloured square per number
plt.show()

plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix,
            annot=True,       # write the number in each square
            fmt='.2f',        # with two decimals
            cmap='Blues')     # light is low, dark is high
plt.title('How our number columns move together')
plt.show()

plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, fmt='.2f',
            cmap='coolwarm',  # blue below 0, red above 0
            vmin=-1, vmax=1)  # the colours cover -1 to +1
plt.show()
