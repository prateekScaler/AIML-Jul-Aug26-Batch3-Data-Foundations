# Rows and columns together: iloc[row, column] by position,
# loc[row label, column name] by name. Then changing values:
# one cell, or every row that matches a condition.
# In Colab, run these four lines first (lines that start with ! are
# commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/100/375/original/zomato_dataset.zip"
#   !wget -q $url
#   !unzip -o -q zomato_dataset.zip
import pandas as pd

# Load the file and rename. Then the cleaning from
# 01_clean_columns.py: the rating and the cost become numbers
df = pd.read_csv('zomato_dataset.csv')
df = df.rename(columns={
    'approx_cost(for two people)': 'cost_for_two',
    'votes': 'Total_Votes',
    'rate': 'Ratings'})
df['only_rating'] = pd.to_numeric(df['Ratings'].str[:-2],
                                  errors='coerce')
cost = df['cost_for_two'].str.strip("'")
df['cost_for_two'] = pd.to_numeric(cost, errors='coerce')

# The small table from last class
small = pd.DataFrame({
    'name': ['Jalsa', 'Spice Elephant', 'San Churro Cafe',
             'Addhuri Udupi Bhojana', 'Grand Village'],
    'votes': [775, 787, 918, 88, 166],
    'rating': [4.1, 4.1, 3.8, 3.7, 3.8],
    'cost': [800, 800, 800, 300, 600]})

# The support team: one fact about one restaurant, by position
print(small)
print(small.iloc[0, 1])         # row 0, column 1: one cell
print(small.iloc[0:2, 0:2])     # rows 0 and 1, columns 0 and 1
print(small.iloc[-2:, -1])      # the last 2 rows, the last column

# The same on the real file: first 3 listings, columns 2 and 3
print(df.iloc[0:3, 2:4])

# A restaurant owner: the votes of Jalsa. Names, not positions
small_named = small.set_index('name')
print(small_named.loc['Jalsa', 'votes'])    # row label, column name
print(small_named.loc[['Jalsa', 'Grand Village'],
                      ['votes', 'cost']])   # two lists: a 2 by 2 table

# The data team: update two cells
shop = pd.DataFrame({'name': ['Jalsa', 'Onesta', 'Truffles'],
                     'votes': [775, 300, 500],
                     'rating': [4.1, 2.8, 4.5]})

shop.iloc[1, 1] = 320          # row 1, column 1
shop.loc[2, 'rating'] = 4.6    # label 2, column 'rating'
print(shop)

# The quality team: flag every restaurant rated below 3
shop['flag'] = 1                              # every row gets 1
shop.loc[shop['rating'] < 3, 'flag'] = -1     # where True, set -1
print(shop)

# The same two lines on the real file
df['flag'] = 1
df.loc[df['only_rating'] < 3, 'flag'] = -1
print(df['flag'].value_counts())

# Quick check: what do these print?
m = pd.DataFrame({'dish': ['Dosa', 'Idli', 'Vada'],
                  'price': [80, 40, 30],
                  'stock': [10, 0, 5]})
print(m.iloc[2, 1], m.loc[0, 'stock'])

m.loc[m['stock'] == 0, 'price'] = 0
print(m['price'].sum())
