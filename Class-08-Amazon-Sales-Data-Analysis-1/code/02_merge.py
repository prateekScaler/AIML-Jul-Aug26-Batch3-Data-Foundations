# pd.merge: join two tables on a shared column (the key).
# The four joins on two small tables, then the real files, then
# why the merged table has more rows than the orders file.
# In Colab, run these four lines first (lines that start with ! are
# commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/101/214/original/amazon_data4.zip"
#   !wget -q $url
#   !unzip -o -q amazon_data4.zip
import pandas as pd

orders = pd.read_csv('orders.csv')
products = pd.read_csv('products.csv')

# Two small tables: three orders, three products
# P1 and P2 are in both. P3 is only in o. P4 is only in p
o = pd.DataFrame({'product_id': ['P1', 'P2', 'P3'],
                  'qty': [2, 1, 5]})
p = pd.DataFrame({'product_id': ['P1', 'P2', 'P4'],
                  'name': ['Cable', 'Mouse', 'Lamp']})

# First idea: concat side by side. It joins by position, not by id
# Row 2 is wrong: order P3 sits beside the Lamp, which is P4
print(pd.concat([o, p], axis=1))

# The analytics team: for each order, the product's name
# inner: only the keys found in both tables
print(pd.merge(o, p, on='product_id', how='inner'))

# Category managers: do not lose an order
# left: every row of the left table; no match gives NaN
print(pd.merge(o, p, on='product_id', how='left'))

# outer: every key of either table
print(pd.merge(o, p, on='product_id', how='outer'))

# right: every row of the right table
print(pd.merge(o, p, on='product_id', how='right'))

# Quick check: what does this print?
a = pd.DataFrame({'id': [1, 2, 3],
                  'x': ['a', 'b', 'c']})
b = pd.DataFrame({'id': [2, 3, 4],
                  'y': ['p', 'q', 'r']})
m = pd.merge(a, b, on='id', how='left')
print(len(m), m['y'].count())

# Our case: every order, with its product details. A left join
df = pd.merge(orders, products, on='product_id', how='left')
print(df.shape)                 # 7 + 10 columns, the key only once
print(df[['product_id', 'category', 'actual_price']].head(3))

# If the key has a different name in each table, name both.
# The join type is still how. With no how, Pandas uses 'inner'
# pd.merge(orders, products,
#          left_on='product_id', right_on='id', how='left')

# Why 1,737 rows and not 1,465? Try a key that repeats
o2 = pd.DataFrame({'product_id': ['P1', 'P1'],
                   'qty': [2, 3]})
p2 = pd.DataFrame({'product_id': ['P1', 'P1'],
                   'name': ['Cable', 'Cable 1m']})
# Each order row is paired with every product row of the same id
# 2 order rows x 2 product rows = 4 rows
print(pd.merge(o2, p2, on='product_id', how='left'))

# In our files: how many rows repeat an earlier product_id?
print(orders['product_id'].duplicated().sum())
print(products['product_id'].duplicated().sum())
print(len(orders), len(df))     # the repeats multiply the rows
