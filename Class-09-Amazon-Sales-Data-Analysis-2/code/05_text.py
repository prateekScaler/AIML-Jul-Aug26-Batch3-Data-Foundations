# Text: search inside a column with .str.contains (case, na).
# Then our product descriptions, and why a count needs a look
# at the matches. Extra: pull a piece out of a link.
# In Colab, run these four lines first (lines that start with
# ! are commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/101/214/original/amazon_data4.zip"
#   !wget -q $url
#   !unzip -o -q amazon_data4.zip
import numpy as np
import pandas as pd

# Our table from last class, in one cell: merge the two files,
# make the prices numbers, add the discount column
orders = pd.read_csv('orders.csv')
products = pd.read_csv('products.csv')
df = pd.merge(orders, products, on='product_id', how='left')

def to_number(price):
    price = str(price).replace('₹', '').replace(',', '')
    return float(price)

df['actual_price'] = df['actual_price'].apply(to_number)
df['discounted_price'] = df['discounted_price'].apply(to_number)

def discount_percent(row):
    saved = row['actual_price'] - row['discounted_price']
    return saved / row['actual_price'] * 100

df['calculated_discount'] = df.apply(discount_percent, axis=1)
print(df.shape)         # every order, with its product details

# The quality team: which products say "durable"?
# Four small descriptions. One is empty
d = pd.Series(['Durable steel bottle', 'Soft cotton towel',
               'durable nylon bag', np.nan])

# The way we know: Python's in, run with .apply
def has_word(text):
    return 'durable' in text

# The empty cell is NaN, a float. Python cannot search in it,
# so this stops with an error. We catch it to show it
try:
    print(d.apply(has_word))
except TypeError as e:
    print(type(e).__name__ + ':', e)

# The tool: .str.contains. No error on the empty cell
print(d.str.contains('durable'))    # capital D does not match

# case=False: ignore capitals. na=False: empty counts as False
mask = d.str.contains('durable', case=False, na=False)
print(mask)
print(d[mask])                      # use it like any mask

# Quick check: what does this print?
s = pd.Series(['cat', 'dog', np.nan])
print(s.str.contains('a').tolist())

# The marketing team: how many of our products say "durable"?
about = df['about_product']
print(about.str.contains('durable').sum())  # small d only

df['contains_durable'] = about.str.contains(
    'durable', case=False, na=False)
print(df['contains_durable'].sum())         # any capitals

# A search finds letters, not meaning. Which products mention
# lead, the metal? It also matches Leading, leader, a cable lead
lead = about.str.contains('lead', case=False, na=False)
print(lead.sum(), df.loc[lead, 'product_id'].nunique())

# Extra: every product link carries a number after qid=
# split cuts text at a marker and gives a list of pieces
link = 'shop.in/p/B07?qid=1672909124&s=electronics'

parts = link.split('qid=')
print(parts)
print(parts[1].split('&'))
print(parts[1].split('&')[0])

# On every link: the two cuts in a function, run with .apply
def extract_qid(link):
    after = link.split('qid=')[1]
    return after.split('&')[0]

df['product_qid'] = df['product_link'].apply(extract_qid)
print(df['product_qid'].head(3))            # still text

# Every link has qid=. One without it would stop the function
print(df['product_link'].str.contains('qid=').sum())
