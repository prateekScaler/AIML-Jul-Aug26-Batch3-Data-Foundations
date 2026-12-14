# A KDE plot: a histogram drawn as one smooth curve.
# First a plain histogram with five bins, then the curve on
# top of the bars (the discounts), then the curve alone
# (the prices).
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

# The pricing team: is there a "usual" discount?
# First a histogram with five bins: the two tallest bars are
# almost equal, so the answer is only "from 38 to 75 percent"
plt.figure(figsize=(8, 6))
sns.histplot(data=df, x='calculated_discount',
             bins=5)                # five wide bars
plt.title('How big are our discounts?')
plt.xlabel('Discount (percent)')
plt.show()

# Seaborn picks the bins, and kde=True adds the smooth curve
# on top of the bars: now one peak shows, near 60 percent
plt.figure(figsize=(8, 6))
sns.histplot(data=df, x='calculated_discount',
             kde=True)              # add a smooth curve
plt.title('How big are our discounts?')
plt.xlabel('Discount (percent)')
plt.show()

# Where do our prices sit? Only the curve: sns.kdeplot.
# One tall peak on the left, a long thin tail to the right
plt.figure(figsize=(8, 6))
sns.kdeplot(data=df, x='discounted_price',
            fill=True)              # colour under the curve
plt.grid(axis='x', linestyle='--')  # dashed guide lines
plt.title('Where our prices sit')
plt.xlabel('Discounted price (rupees)')
plt.show()
