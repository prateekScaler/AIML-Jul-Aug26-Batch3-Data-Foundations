# Columns: look first (info, describe), then take columns out, rename,
# clean the text, convert to numbers and build new columns.
# In Colab, run these four lines first (lines that start with ! are
# commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/100/375/original/zomato_dataset.zip"
#   !wget -q $url
#   !unzip -o -q zomato_dataset.zip
import pandas as pd

df = pd.read_csv('zomato_dataset.csv')

# The manager: which of the 17 columns are numbers?
df.info()

# The manager: how many votes does a typical restaurant get?
print(df.describe())

# Marketing: only the name and the rating, not all 17 columns
print(df['rate'].head(3))               # one name: a Series
print(df[['name', 'rate']].head(3))     # a list of names: a DataFrame
print(df.rate.head(3))                  # the dot shortcut: same column

# The analyst: names you can type. old name : new name
df = df.rename(columns={
    'approx_cost(for two people)': 'cost_for_two',
    'votes': 'Total_Votes',
    'rate': 'Ratings'})
print(df[['name', 'Ratings', 'cost_for_two']].head(2))

# Marketing: the average rating. First, the rating without "/5"
print('4.1/5'[:-2])                     # one Python string
df['only_rating'] = df['Ratings'].str[:-2]    # every row, no loop
print(df[['name', 'Ratings', 'only_rating']].head(3))
print(df.shape)                         # 18 columns now

# Text to numbers: one bad value stops astype
# df['only_rating'].astype(float)
# ValueError: could not convert string to float: 'N'
print((df['Ratings'] == 'NEW').sum())   # the listings rated NEW

# Convert what you can; put NaN (an empty cell) where you cannot
df['only_rating'] = pd.to_numeric(df['only_rating'],
                                  errors='coerce')
print(df['only_rating'].head(3))
print(df['only_rating'].mean().round(2))    # mean() skips NaN

# The manager: the average cost for two, in the whole city
cost = df['cost_for_two'].str.strip("'")    # drop the quote marks
df['cost_for_two'] = pd.to_numeric(cost, errors='coerce')
df['cost_for_one'] = df['cost_for_two'] / 2     # maths on a column
print(df[['name', 'cost_for_two', 'cost_for_one']].head(3))
print(df['cost_for_two'].mean().round(2))

# The product team: a "Top rated" flag on every listing above 4
df['is_good'] = df['only_rating'] > 4
print(df[['name', 'only_rating', 'is_good']].head(3))
print(df['is_good'].sum())      # True counts as 1: how many are True
print(df.shape)                 # 20 columns now

# describe again: the cleaned columns are in the summary now
print(df.describe())

# Quick check: what do these print?
s = pd.Series(['10', '20', 'abc'])
print(pd.to_numeric(s, errors='coerce').sum())

t = pd.DataFrame({'price': ['Rs 80', 'Rs 40']})
t['clean'] = t['price'].str[3:]
print(t.shape, t['clean'][0])
