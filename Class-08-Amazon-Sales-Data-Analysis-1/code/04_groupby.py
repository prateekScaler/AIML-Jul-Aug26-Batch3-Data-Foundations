# groupby: split the rows into groups, apply a summary to each
# group, combine the answers. Then: count next to the average,
# what comes back, keeping some groups, your own function per group.
# In Colab, run these four lines first (lines that start with ! are
# commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/101/214/original/amazon_data4.zip"
#   !wget -q $url
#   !unzip -o -q amazon_data4.zip
import pandas as pd

# The two files and the left merge from 02_merge.py
orders = pd.read_csv('orders.csv')
products = pd.read_csv('products.csv')
df = pd.merge(orders, products, on='product_id', how='left')

# From 03_apply.py: the prices as numbers, and the discount column
def to_number(price):
    price = str(price).replace('₹', '').replace(',', '')
    return float(price)

def discount_percent(row):
    saved = row['actual_price'] - row['discounted_price']
    return saved / row['actual_price'] * 100

df['actual_price'] = df['actual_price'].apply(to_number)
df['discounted_price'] = df['discounted_price'].apply(to_number)
df['calculated_discount'] = df.apply(discount_percent, axis=1)

# Category managers: one total per group, not one for the store
t = pd.DataFrame({'key': ['A', 'B', 'C', 'A', 'B', 'C'],
                  'value': [1, 2, 3, 4, 5, 6]})

print(t.groupby('key')['value'].sum())      # A: 1 + 4, and so on

# Read the line piece by piece: group by category, take the
# discount, average it
s = pd.DataFrame({
    'category': ['Books', 'Toys', 'Books', 'Toys', 'Books'],
    'discount': [10, 30, 20, 50, 30]})

print(s.groupby('category')['discount'].mean())

# Quick check: what does this print?
q = pd.DataFrame({
    'city': ['Pune', 'Delhi', 'Pune', 'Delhi', 'Pune'],
    'sales': [10, 40, 30, 20, 50]})
print(q.groupby('city')['sales'].sum())

# The real data: the average discount of each category
by_cat = df.groupby('category')['calculated_discount'].mean()
print(by_cat.round(1))

# How many rows stand behind each average? count next to mean
print(df.groupby('category')['calculated_discount']
        .agg(['mean', 'count']).round(1))

# You can also group by two columns, with a list:
# df.groupby(['category', 'product_name'])

# Quick check: what does this print?
print(q.groupby('city')['sales'].count())

# What comes back: a Series or a DataFrame?
r = pd.DataFrame({
    'region': ['North', 'South', 'North', 'South'],
    'score': [85, 90, 92, 95],
    'sales': [200, 250, 210, 260]})

print(r.groupby('region')['score'].mean())              # a Series
print(r.groupby('region')[['score', 'sales']].mean())   # a DataFrame

# The customer experience team: categories rated 4 or above
# Way 1: the result is a Series. Filter it with a mask
avg = df.groupby('category')['rating'].mean()
print(avg[avg >= 4].round(2))

# Way 2: .filter keeps the rows of the groups that pass a test
big = df.groupby('category').filter(lambda g: len(g) >= 30)
print(len(df), len(big))
print(big['category'].nunique())    # how many categories are left

# The pricing team: the average saving in rupees, per category
# Our own function: it takes one group (a small table)
def avg_price_diff(group):
    avg_actual = group['actual_price'].mean()
    avg_discounted = group['discounted_price'].mean()
    return avg_actual - avg_discounted

# Select the columns first, then apply
prices = df.groupby('category')[['actual_price',
                                 'discounted_price']]
print(prices.apply(avg_price_diff).round(0))
