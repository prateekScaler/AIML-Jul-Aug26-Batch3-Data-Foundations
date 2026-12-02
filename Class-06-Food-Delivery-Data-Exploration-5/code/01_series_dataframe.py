# Why Pandas, then a Series (one labelled column) and a DataFrame
# (a table of Series, each column with its own type). Small typed data.
import numpy as np
import pandas as pd

# Recap of last class: np.concatenate with axis=1 joins beside
a = np.array([[1, 2],
              [3, 4]])
b = np.array([[5],
              [6]])
print(np.concatenate((a, b), axis=1))

# The analyst: one restaurant, three facts. NumPy keeps one type only
row = np.array(['Jalsa', 775, 4.1])
print(row)            # everything became text
print(row.dtype)

# A restaurant owner: how many votes does Jalsa have?
votes = np.array([775, 787, 918])
names = ['Jalsa', 'Spice Elephant', 'San Churro Cafe']

votes_s = pd.Series(votes, index=names, name='votes')
print(votes_s)
print(votes_s['Jalsa'])     # ask by label
print(votes_s.max())        # NumPy maths still works

# The manager: votes and ratings in one sheet
ratings_s = pd.Series([4.1, 4.1, 3.8], index=names, name='rating')

sheet = pd.concat([votes_s, ratings_s], axis=1)   # axis=1: beside
print(sheet)
print(sheet.shape)

# The manager: five restaurants, typed as a dictionary.
# Each key is a column name; each list is that column.
small = pd.DataFrame({
    'name': ['Jalsa', 'Spice Elephant', 'San Churro Cafe',
             'Addhuri Udupi Bhojana', 'Grand Village'],
    'votes': [775, 787, 918, 88, 166],
    'rating': [4.1, 4.1, 3.8, 3.7, 3.8],
    'cost': [800, 800, 800, 300, 600]})
print(small)

# One column of a DataFrame is a Series
print(small.shape)              # rows first, then columns
print(small['votes'])
print(small['votes'].mean())    # the average votes of the five places

# Quick check
s = pd.Series([4.1, 3.8], index=['Jalsa', 'Grand Village'])
print(s['Grand Village'])

t = pd.DataFrame({'dish': ['Dosa', 'Idli', 'Vada'],
                  'price': [80, 40, 30]})
print(t.shape)
