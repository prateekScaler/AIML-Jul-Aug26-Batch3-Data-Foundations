# A number by a category. A box plot: five numbers as a
# picture, with far values drawn as circles. One box per
# category. Extra: a violin plot. Then grouped bars: the mean
# rating, split by two categories at once.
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
# does the description say "durable"? (any capitals)
about = df['about_product']
df['contains_durable'] = about.str.contains(
    'durable', case=False, na=False)
# and the four large categories
big = df.groupby('category').filter(
    lambda g: len(g) >= 30)        # keep groups of 30+ rows
print(len(df), len(big))

# The operations team: nine delivery times, in minutes.
# The way we know: describe(). 50% is the median
mins = pd.Series([25, 23, 45, 34, 21, 23, 26, 67, 89])
print(mins.describe())

# The tool: a box plot. 89 is drawn as a separate circle
plt.figure(figsize=(4, 6))
plt.boxplot(mins)            # five numbers, drawn
plt.ylabel('Minutes')
plt.show()

# Category managers: which category has uneven ratings?
# The way we know: one number per category
print(big.groupby('category')['rating'].median())

# One box per category: the circles show the difference
plt.figure(figsize=(10, 6))
sns.boxplot(data=big, x='category',   # one box per category
            y='rating',               # of this number
            color='skyblue')
plt.title('Ratings by category')
plt.show()

# Extra: a violin plot. Wide means many rows there
plt.figure(figsize=(10, 6))
sns.violinplot(data=big, x='category', y='rating',
               inner='quartile',     # lines at 25, 50, 75%
               color='skyblue')
plt.title('Ratings by category')
plt.show()

# The marketing team: do "durable" products rate higher?
# The way we know: split the table in two, group each half
yes = big[big['contains_durable']]
no = big[big['contains_durable'] == False]
print(yes.groupby('category')['rating'].mean().round(2))
print(no.groupby('category')['rating'].mean().round(2))

# The tool: sns.barplot with hue. It takes the mean itself
plt.figure(figsize=(10, 6))
sns.barplot(data=big, x='category', y='rating',
            hue='contains_durable',   # two bars per category
            errorbar=None)            # plain bars
plt.legend(title='Says durable?',
           loc='lower right')         # off the bar tops
plt.title('Average rating: durable or not')
plt.ylabel('Average rating')
plt.show()
