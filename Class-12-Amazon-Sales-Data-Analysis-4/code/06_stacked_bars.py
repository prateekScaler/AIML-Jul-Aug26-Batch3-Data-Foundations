# Two category columns: pd.crosstab counts every pair, and .plot(kind='bar', stacked=True) draws it.
# normalize='index' makes every bar 100 percent tall.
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

# ---- Stacked bars: the parts of a whole ----

df['price_range'] = pd.cut(df['actual_price'],  # a new column
    bins=[0, 5000, 20000, 50000, 140000],
    labels=['Low', 'Medium', 'High', 'Very High'])

df['rating_category'] = pd.cut(df['rating'],
    bins=[0, 3.9, 4.2, 5.0],
    labels=['Below 4', '4.0 to 4.2', 'Above 4.2'])

counts = pd.crosstab(df['price_range'],
                     df['rating_category'])
print(counts)

counts.plot(kind='bar',       # a table can draw itself
            stacked=True,     # the parts on top of each other
            figsize=(10, 6))
plt.title('Ratings inside each price band')
plt.xlabel('Price band')
plt.ylabel('Number of rows')
plt.legend(title='Rating')
plt.xticks(rotation=0)        # the names stay level
plt.show()

share = pd.crosstab(df['price_range'],
                    df['rating_category'],
                    normalize='index') * 100   # each row: 100
print(share.round(1))

share.plot(kind='bar', stacked=True, figsize=(10, 6))
plt.title('Ratings inside each price band, in percent')
plt.xlabel('Price band')
plt.ylabel('Percent of the rows of the band')
plt.legend(title='Rating',
           bbox_to_anchor=(1, 1))   # outside, on the right
plt.xticks(rotation=0)
plt.show()
