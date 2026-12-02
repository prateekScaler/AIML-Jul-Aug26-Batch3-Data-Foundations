# Rows: iloc picks by position, loc picks by label.
# set_index chooses the labels; inplace decides if a change sticks.
# In Colab, run these four lines first (lines that start with ! are
# commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/100/375/original/zomato_dataset.zip"
#   !wget -q $url
#   !unzip -o -q zomato_dataset.zip
import pandas as pd

df = pd.read_csv('zomato_dataset.csv')

# The small table from 01_series_dataframe.py
small = pd.DataFrame({
    'name': ['Jalsa', 'Spice Elephant', 'San Churro Cafe',
             'Addhuri Udupi Bhojana', 'Grand Village'],
    'votes': [775, 787, 918, 88, 166],
    'rating': [4.1, 4.1, 3.8, 3.7, 3.8],
    'cost': [800, 800, 800, 300, 600]})

# The support team: pull up the first restaurant in the list
print(small.iloc[0])      # one row: a Series
print(small.iloc[1:4])    # rows 1, 2, 3: the end is left out

# The same on the real file, with a step: every third listing
print(df[['name', 'votes']].iloc[1:9:3])

# The support team: we look restaurants up by name
small_named = small.set_index('name')
print(small_named)
print(small_named.shape)    # (5, 3): name is the index, not a column
print(small.shape)          # (5, 4): small itself did not change

# The owner of Jalsa is on the phone: show Jalsa's row
print(small_named.loc['Jalsa'])
print(small_named.loc[['Jalsa', 'Grand Village']])    # a list of labels

# On the real file: labels may repeat, and loc returns every match
df_explicit = df.set_index('name')
print(df_explicit.loc['Jalsa'].shape)
print(df_explicit.loc['Jalsa'][['location', 'listed_in(type)']])

# Position or label? iloc never changes
print(small_named.iloc[0]['votes'])    # the first row is still first
# print(small_named.loc[0])
# KeyError: 0    (no row is labelled 0 any more: the labels are names)

# The data team: did my change stick?
small_named.reset_index()                # a new table, and nobody kept it
print(small_named.shape)                 # (5, 3): nothing changed

small_named.reset_index(inplace=True)    # changes small_named itself
print(small_named.shape)                 # (5, 4): name is a column again
print(small_named)

# drop=True throws the old labels away instead of making them a column
by_name = small.set_index('name')
print(by_name.reset_index(drop=True))

# Quick check: what does this print?
t = pd.DataFrame({'dish': ['Dosa', 'Idli'],
                  'price': [80, 40]})
t.set_index('dish')
print(t.shape)
