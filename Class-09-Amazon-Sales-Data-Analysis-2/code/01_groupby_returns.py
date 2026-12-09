# groupby once more, then: what does a groupby give back, a
# Series or a DataFrame? After that, on our table: keeping only
# some groups, and your own function for each group.
# In Colab, run these four lines first (lines that start with
# ! are commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/101/214/original/amazon_data4.zip"
#   !wget -q $url
#   !unzip -o -q amazon_data4.zip
import pandas as pd

# Our table from last class, in one cell: merge the two files,
# make the prices numbers, add the discount column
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
print(df.shape)         # every order, with its product details

# The sales head: one total per city, not one for the company
w = pd.DataFrame({'city': ['Goa', 'Pune', 'Goa', 'Pune', 'Goa'],
                  'orders': [5, 10, 15, 30, 10],
                  'refunds': [1, 0, 2, 3, 0]})

# 1. split by city  2. take orders  3. one total per group
print(w.groupby('city')['orders'].sum())    # Goa: 5 + 15 + 10

# Quick check: the average, then how many rows each city has
print(w.groupby('city')['orders'].mean())
print(w.groupby('city')['orders'].count())

# The analytics team: what kind of thing is the result?
# Case 1: one column, one answer per city. A Series
one = w.groupby('city')['orders'].sum()
print(one)
print(type(one))

# It is a Series, so everything a Series can do works
print(one.loc['Pune'])                      # pick by label
print(one.sort_values(ascending=False))     # best city first
print(one.max())                            # the largest total

# Case 2: a list of columns (two pairs of brackets). A DataFrame
two = w.groupby('city')[['orders', 'refunds']].sum()
print(two)
print(type(two))

# Case 3: one column, two answers. .agg with a list: a DataFrame
print(w.groupby('city')['orders'].agg(['sum', 'mean']))

# Say it first, then run: Series or DataFrame?
g = w.groupby('city')
print(type(g[['orders', 'refunds']].sum()).__name__)
print(type(g['orders'].mean()).__name__)
print(type(g['orders'].agg(['sum', 'mean'])).__name__)
print(type(g[['orders']].sum()).__name__)   # a list of one
print(type(g['refunds'].max()).__name__)
print(type(g[['refunds']].max()).__name__)

# The cities are labels, not a column. reset_index() makes them
# a normal column again
table = one.reset_index()
print(table)

# The customer experience team: categories rated 4 or above
# Way 1: the result is a Series. Filter it with a mask
avg = df.groupby('category')['rating'].mean()
print(avg[avg >= 4].round(2))

# Way 2: .filter keeps the rows of the groups that pass a test
print(df.groupby('category').ngroups)   # groups to begin with
big = df.groupby('category').filter(
    lambda g: len(g) >= 30)             # keep groups of 30+
print(len(df), len(big))                # rows before, after
print(big.groupby('category').ngroups)  # groups left

# Extra (optional): .apply on groups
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
