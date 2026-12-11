# Dates: pd.to_datetime turns text into real dates, and .dt
# pulls out the year, month, day and day name. Extra: strftime.
# Then to_csv saves the table.
# This file writes t.csv and clean_amazon_data.csv into the
# current folder.
# In Colab, run these four lines first (lines that start with
# ! are commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/101/214/original/amazon_data4.zip"
#   !wget -q $url
#   !unzip -o -q amazon_data4.zip
import numpy as np
import pandas as pd

# Our table from Class 8, in one cell: merge the two files,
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

# The operations team: which day of the week has most orders?
# The order time is stored as text (object)
print(df['order_timestamp'].head(2))
# The way we know: slice the text. It gives the year, as text.
# No slice can give the day of the week
print(df['order_timestamp'].str[:4].head(2))

# The tool: pd.to_datetime reads text as real dates
d = pd.Series(['2023-01-01', '2023-02-14', '2023-12-25'])
d = pd.to_datetime(d)
print(d)                            # dtype: datetime64

# .dt opens the date tools, the way .str opens the text tools
print(d.dt.month.tolist())
print(d.dt.day_name().tolist())
print(d.max() - d.min())            # dates can be subtracted
print(d.dt.year.tolist(), d.dt.day.tolist(),
      d.dt.month_name().tolist())

# Quick check: what does this print?
x = pd.to_datetime(pd.Series(['2024-03-10']))
print(x.dt.month[0], x.dt.day[0])

# Why [0]? x.dt.month is a Series: one month per row
print(x.dt.month)

# Year at the end: Pandas guesses month first (the US way)
a = pd.to_datetime(pd.Series(['10/03/2024']))
print(a.dt.month[0], a.dt.day[0])   # month first

# dayfirst=True: day first, the Indian way
b = pd.to_datetime(pd.Series(['10/03/2024']), dayfirst=True)
print(b.dt.month[0], b.dt.day[0])   # day first

# One column, mixed formats: plain pd.to_datetime(mixed) stops
# with a ValueError. Find the odd rows, or read each row alone
mixed = pd.Series(['2024-03-10', '15/03/2024', '20-03-2024'])
md = pd.to_datetime(mixed, format='%Y-%m-%d', errors='coerce')
print(mixed[md.isna()].tolist())        # the rows that do not fit
md = pd.to_datetime(mixed, format='mixed', dayfirst=True)
print(md.dt.day.tolist(), md.dt.month.tolist())

# Our table: real dates, then a day name and a month number
df['order_timestamp'] = pd.to_datetime(df['order_timestamp'])

df['day_name'] = df['order_timestamp'].dt.day_name()
df['month'] = df['order_timestamp'].dt.month
print(df['day_name'].value_counts())

# A check: df has 1,737 rows, but there are 1,465 orders
# (the merge repeated some). Count orders on orders itself.
when = pd.to_datetime(orders['order_timestamp'])
print(len(df), len(orders))
print(when.dt.day_name().value_counts().head(3))

# The first and the last order date
print(df['order_timestamp'].min().date(),
      df['order_timestamp'].max().date())

# Extra: strftime writes a date as text, in a pattern you give
# %d day, %m month number, %b short month, %B full month,
# %Y year with four digits, %y year with two
print(d.dt.strftime('%d %b %Y').tolist())
print(d.dt.strftime('%d/%m/%y').tolist())

# A month label for each order
df['month_year'] = df['order_timestamp'].dt.strftime('%B %Y')
print(df['month_year'].unique()[:3])

# The analytics team: save the clean table, to share it
# One switch matters: index=False. See it on a small table
t = pd.DataFrame({'item': ['Pen', 'Bag', 'Cap', 'Mug'],
                  'rating': [4.2, np.nan, 3.9, np.nan],
                  'city': ['Pune', 'Goa', np.nan, 'Goa']})

t.to_csv('t.csv')                   # row labels saved too
print(pd.read_csv('t.csv').columns.tolist())

t.to_csv('t.csv', index=False)      # only the real columns
print(pd.read_csv('t.csv').columns.tolist())

# Our table. Here it holds the columns made in this file.
# In a full notebook it would hold every column added so far
df.to_csv('clean_amazon_data.csv', index=False)

check = pd.read_csv('clean_amazon_data.csv')
print(len(check))
# A CSV holds plain text: the dates come back as object
print(check['order_timestamp'].dtype)
