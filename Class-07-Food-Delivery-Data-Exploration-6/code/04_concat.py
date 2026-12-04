# Joining tables with pd.concat: new rows below, or a new column
# beside (axis=1).
# This file uses only small typed tables. It does not need the
# Zomato file, so there is nothing to download.
import pandas as pd

# The small table from last class
small = pd.DataFrame({
    'name': ['Jalsa', 'Spice Elephant', 'San Churro Cafe',
             'Addhuri Udupi Bhojana', 'Grand Village'],
    'votes': [775, 787, 918, 88, 166],
    'rating': [4.1, 4.1, 3.8, 3.7, 3.8],
    'cost': [800, 800, 800, 300, 600]})

# The manager: two new restaurants signed up today
new = pd.DataFrame({'name': ['Truffles', 'Onesta'],
                    'votes': [500, 300],
                    'rating': [4.5, 4.4],
                    'cost': [900, 600]})

both = pd.concat([small, new], ignore_index=True)    # new goes below
print(both)
print(both.shape)

# Without ignore_index the new rows keep their own labels 0 and 1
print(pd.concat([small, new]))

# The manager: the delivery team sent a new column
times = pd.DataFrame({'delivery_min': [30, 25, 35, 20, 40]})
print(pd.concat([small, times], axis=1))             # beside

# Quick check: what does this print?
a = pd.DataFrame({'dish': ['Dosa', 'Idli', 'Vada'],
                  'price': [80, 40, 30]})
b = pd.DataFrame({'dish': ['Tea', 'Coffee'],
                  'price': [15, 25]})
print(pd.concat([a, b], ignore_index=True).shape)
