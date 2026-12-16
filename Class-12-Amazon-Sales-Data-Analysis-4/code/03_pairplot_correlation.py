# Many columns at once: every pair of columns with sns.pairplot, the correlation of two columns,
# and the correlation of every pair as a table.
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

# ---- A pair plot: every pair of columns, in one grid ----

cols = ['discounted_price', 'actual_price',
        'calculated_discount', 'rating']

sns.pairplot(data=df[cols])   # every pair, in one grid
plt.show()

sns.pairplot(data=df[cols],
             corner=True,              # the lower half only
             diag_kind='kde',          # curves on the diagonal
             plot_kws={'alpha': 0.5})  # see-through dots
plt.show()

# ---- Correlation: "they move together", as one number ----

t = pd.DataFrame({'price': [200, 500, 800, 1500, 3000, 4000],
                  'sold': [90, 70, 65, 40, 20, 12]})
print(round(t['price'].corr(t['sold']), 2))

# ---- Every pair of our columns, as a number ----

corr_cols = ['rating', 'discounted_price', 'actual_price',
             'rating_count', 'calculated_discount']
corr_matrix = df[corr_cols].corr()
print(corr_matrix.round(2))
