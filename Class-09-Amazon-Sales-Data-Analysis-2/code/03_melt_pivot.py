# Reshaping: pd.melt turns a wide table into a long one.
# pivot_table makes a grid with a summary in each cell
# (pivot_table is homework: the last part of this file).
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

# The reporting team: one price per row, for a chart
# A wide table: one row per item, one column for each price
s = pd.DataFrame({'item': ['Pen', 'Bag'],
                  'mrp': [100, 500],
                  'sale': [80, 350]})
print(s)

# Why change it? On the wide table, the average of each kind
# of price needs one line per column. A groupby cannot group
# by column names, only by values in a column
print(s['mrp'].mean())
print(s['sale'].mean())

# pd.melt stacks the price columns under each other
# id_vars: the column that stays. value_vars: columns to stack
long = pd.melt(s, id_vars=['item'],
               value_vars=['mrp', 'sale'])
print(long)                     # 2 items x 2 prices = 4 rows

# Better names for the two new columns
long = pd.melt(s, id_vars=['item'],
               value_vars=['mrp', 'sale'],
               var_name='price_type', value_name='price')
print(long)

# "Which price" is now a column, so it can be a groupby key
print(long.groupby('price_type')['price'].mean())

# Quick check: only id_vars is given, so every other column
# is stacked. What does this print?
x = pd.DataFrame({'item': ['Pen', 'Bag', 'Cap'],
                  'mrp': [100, 500, 300],
                  'sale': [80, 350, 250],
                  'online': [75, 340, 240]})
y = pd.melt(x, id_vars=['item'])
print(y.shape)

# Our table: stack the two prices of every order
m = pd.melt(df, id_vars=['product_id', 'category'],
            value_vars=['actual_price', 'discounted_price'],
            var_name='price_type', value_name='price')
print(m.shape)                  # 1,737 x 2 prices
print(m.iloc[[0, 1737]])        # the same order, twice

# Use it: the average of each kind of price
print(m.groupby('price_type')['price'].mean().round(0))

# Extra: another business. A lab notes readings every hour,
# in one new column per hour
lab = pd.DataFrame({
    'drug': ['A', 'A', 'B', 'B'],
    'reading': ['Temperature', 'Pressure',
                'Temperature', 'Pressure'],
    '1:30': [23, 12, 17, 22],
    '2:30': [22, 13, 18, 22],
    '3:30': [21, 11, 17, 23]})
print(lab)

# No value_vars: every other column is stacked. 4 x 3 = 12 rows
d = pd.melt(lab, id_vars=['drug', 'reading'],
            var_name='time', value_name='value')
print(d.shape)
print(d)             # all 12 rows; d.head(4) shows the first 4

# ---------------------------------------------------------
# Homework 2 (study on your own): pivot_table
# ---------------------------------------------------------
# The sales head: orders of each city, Saturday against Sunday
w2 = pd.DataFrame({
    'city': ['Goa', 'Pune', 'Goa', 'Pune', 'Goa', 'Pune'],
    'day': ['Sat', 'Sat', 'Sun', 'Sun', 'Sat', 'Sun'],
    'orders': [5, 10, 15, 30, 10, 20]})
print(w2)

# index: the rows of the grid. columns: its columns.
# values: the numbers to combine. aggfunc: how to combine them
grid = w2.pivot_table(index='city', columns='day',
                      values='orders', aggfunc='sum')
print(grid)                     # Pune, Sun: 30 + 20

# No aggfunc? Then it takes the mean
print(w2.pivot_table(index='city', columns='day',
                     values='orders'))

# The reverse of melt: our long price table, back to wide
wide = long.pivot_table(index='item', columns='price_type',
                        values='price')
print(wide)

# Quick check: what is in the cell Goa, Sat?
print(w2.pivot_table(index='city', columns='day',
                     values='orders',
                     aggfunc='count'))

# The pricing team: for each category, the average actual
# price and the average discounted price, side by side
pt = pd.pivot_table(m, index='category',
                    columns='price_type',
                    values='price', aggfunc='mean')
print(pt.round(0))
