# The real file: every Zomato listing in Bangalore, in one DataFrame.
# In Colab, run these four lines first (lines that start with ! are
# commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/100/375/original/zomato_dataset.zip"
#   !wget -q $url
#   !unzip -o -q zomato_dataset.zip
import numpy as np
import pandas as pd

# The manager: open the whole city
df = pd.read_csv('zomato_dataset.csv')
print(df.shape)       # rows first, then columns

# A first look. In Colab, df.head(3) on the last line of a cell draws
# all 17 columns as a table. Here we pick a few columns so it fits.
print(df[['name', 'rate', 'votes']].head(3))
print(df[['name', 'location', 'approx_cost(for two people)']].head(3))
print(df[['name', 'rate', 'votes']].tail(2))    # the last two rows

# The same ideas, in NumPy and in Pandas
a = np.array([775, 787, 918, 88, 166])    # the first five votes

print(a.shape)                            # size
print(df.shape)

print(a[1:4])                             # by position
print(df[['name', 'votes']].iloc[1:4])    # by position: iloc

print(df['votes'].head(3))                # by name: only in Pandas

print(a[a > 500])                         # filter with a mask
print(df[df['votes'] > 500].shape)        # the same mask, on a column

print(a.mean(), a.max())                  # aggregate
print(df['votes'].mean().round(2), df['votes'].max())
