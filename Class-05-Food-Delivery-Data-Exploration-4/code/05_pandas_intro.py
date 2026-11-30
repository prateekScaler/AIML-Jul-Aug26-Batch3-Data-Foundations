# Pandas adds names to NumPy: a Series is one labelled column, a DataFrame a table of them.
import pandas as pd

s = pd.Series([775, 787, 918],
              index=['Jalsa', 'Spice Elephant', 'San Churro Cafe'],
              name='votes')
print(s)
print(s['Jalsa'])

# The first five rows of the Zomato Bangalore file, as a DataFrame
df = pd.DataFrame({
    'name': ['Jalsa', 'Spice Elephant', 'San Churro Cafe',
             'Addhuri Udupi Bhojana', 'Grand Village'],
    'votes': [775, 787, 918, 88, 166],
    'rating': [4.1, 4.1, 3.8, 3.7, 3.8],
    'cost': [800, 800, 800, 300, 600]})
print(df)
print(df.shape)
print(df['votes'])
print(df['votes'].mean())
