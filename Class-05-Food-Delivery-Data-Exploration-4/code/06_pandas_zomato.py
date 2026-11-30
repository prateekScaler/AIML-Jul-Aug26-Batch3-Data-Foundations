# The real Zomato file in Pandas.
# In Colab, run these four lines first (they start with !, so they are for Colab, not plain Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/100/375/original/zomato_dataset.zip"
#   !wget $url
#   !unzip zomato_dataset.zip
import numpy as np
import pandas as pd

df = pd.read_csv('zomato_dataset.csv')
print(df.shape)
print(df[['name', 'votes', 'location']].head(3))

# The same ideas as NumPy
votes = df['votes'].values      # the NumPy array inside
print(votes[:5])
print(df.iloc[0, 2], df.loc[0, 'name'])          # by position, by label
print((df['votes'] > 500).sum())                 # a mask, counted
print(round(df['votes'].mean(), 2))              # an aggregate
top = df.sort_values('votes', ascending=False)   # whole rows sorted
print(top['name'].head(3).tolist())
print(np.where(df['votes'] > 500, 'Popular', 'New')[:5])
