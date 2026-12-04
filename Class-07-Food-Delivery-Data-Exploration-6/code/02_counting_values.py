# Counting values in a text column: unique, nunique, value_counts.
# In Colab, run these four lines first (lines that start with ! are
# commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/100/375/original/zomato_dataset.zip"
#   !wget -q $url
#   !unzip -o -q zomato_dataset.zip
import pandas as pd

# Load the file and repeat the rename from last class
df = pd.read_csv('zomato_dataset.csv')
df = df.rename(columns={
    'approx_cost(for two people)': 'cost_for_two',
    'votes': 'Total_Votes',
    'rate': 'Ratings'})

# The expansion team: in how many areas do we have listings?
print(df['location'].unique()[:4])    # each value once; the first 4
print(df['location'].nunique())       # how many different values

# The expansion team: the busiest areas, largest first
print(df['location'].value_counts().head(5))

# Quick check: what does this print?
s = pd.Series(['BTM', 'HSR', 'BTM', 'BTM', 'HSR'])
print(s.value_counts()['BTM'], s.nunique())
