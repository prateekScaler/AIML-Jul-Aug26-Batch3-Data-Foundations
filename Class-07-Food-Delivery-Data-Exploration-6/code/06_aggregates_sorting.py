# Totals and averages (sum, count, mean, min, max, .agg), then
# sorting whole rows with sort_values, by one column or by two.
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
# Each restaurant once, from 05_duplicates.py
one = df.drop_duplicates(subset=['name', 'address'])

# The small table from last class
small = pd.DataFrame({
    'name': ['Jalsa', 'Spice Elephant', 'San Churro Cafe',
             'Addhuri Udupi Bhojana', 'Grand Village'],
    'votes': [775, 787, 918, 88, 166],
    'rating': [4.1, 4.1, 3.8, 3.7, 3.8],
    'cost': [800, 800, 800, 300, 600]})

# The manager: one slide for the weekly review
print(df['Total_Votes'].sum())                  # the total
print(df['only_rating'].count())                # cells with a value
print(df['cost_for_two'].mean().round(2))       # the average
print(df['cost_for_two'].min(), df['cost_for_two'].max())

# The manager: several summaries in one go
print(small[['votes', 'cost']].agg(['sum', 'mean', 'max']))

# The same on the real file, with one decimal
cols = df[['Total_Votes', 'cost_for_two']]
print(cols.agg(['mean', 'min', 'max']).round(1))

# The product team: a "Most popular" list, most votes first
print(small.sort_values(by='votes'))                     # smallest first
print(small.sort_values(by='votes', ascending=False))    # largest first
print(small)                    # small itself is not changed

# On the real file, on the table with each restaurant once
top = one.sort_values(by='Total_Votes', ascending=False)
print(top[['name', 'location', 'Total_Votes']].head(3))

# On the raw file the top three rows are one restaurant, three times
raw = df.sort_values(by='Total_Votes', ascending=False)
print(raw[['name', 'location', 'Total_Votes']].head(3))

# Cheapest first; for the same cost, the more popular one first
print(small.sort_values(by=['cost', 'votes'],
                        ascending=[True, False]))
