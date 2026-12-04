# Class 7 · Food Delivery Data Exploration and Analysis 6

The seventh class of Data Foundations: Pandas on the Zomato Bangalore file, continued. We finish cleaning the columns. Then we answer the questions that need a clean table: one cell of the table, changing values, joining tables, repeated rows, totals and averages, and sorting.

We are the data team of a food delivery app. Last class we opened the whole city's file and started cleaning it. Every tool today answers a question the business asks:

| Who asks | The question | The tool today |
|---|---|---|
| Marketing | The average rating and the average cost for two, city-wide | `.str`, `pd.to_numeric`, new columns |
| The expansion team | Which areas have the most listings? | `unique`, `value_counts` |
| The support team | One cell of the table: this restaurant, this fact | `iloc` and `loc` with a row **and** a column |
| The quality team | Flag every listing rated below 3 | changing values with `loc` |
| The manager | New restaurants joined; a new column arrived | `pd.concat` |
| The manager | How many restaurants do we really have? | `duplicated`, `drop_duplicates` |
| The manager | Totals and averages for the weekly review | `sum`, `count`, `mean`, `.agg` |
| The product team | The top restaurants, most votes first | `sort_values` |

The answers are collected at the end, in [The business questions, answered](#the-business-questions-answered).

**By the end of this class you can:**

- Turn a text column into numbers with `.str` and `pd.to_numeric`, and build new columns.
- Count the different values in a column with `unique`, `nunique` and `value_counts`.
- Read one cell with `iloc[row, column]` or `loc[row, column]`, and change one cell or many rows.
- Join tables with `pd.concat`: below, or beside.
- Find and remove repeated rows, and say what "the same" means.
- Summarise columns with `sum`, `count`, `mean` and `.agg`, and sort rows with `sort_values`.

## How to use this folder

| File | What it is |
|---|---|
| [`index.html`](index.html) | The interactive class page. **Step by step** shows a little at a time (press → or Next). **Show everything** gives the whole class on one page. |
| [`code/`](code/) | Every example from the class as a runnable file, in order. |
| [`PRACTICE.md`](PRACTICE.md) | 24 practice questions on new business data, from warm-up to a Challenge band, each with an explained answer. |
| [`Data-Foundations-Class-07-Food-Delivery-Data-Exploration-6.ipynb`](Data-Foundations-Class-07-Food-Delivery-Data-Exploration-6.ipynb) | The same examples as one notebook. Upload it to [Google Colab](https://colab.research.google.com/) and run the cells, nothing to install. |

Run the code in Google Colab. Every file in `code/` except `04` needs the Zomato file: the download lines are at the top of each file, and in the recap below.

---

## Before we start: a short recap

Every example starts with this line:

```python
import pandas as pd
```

### Position or label

Every row has two addresses. Its **position** (0, 1, 2, ...) is for `iloc`. Its **label** in the index is for `loc`.

```python
menu = pd.DataFrame({'dish': ['Dosa', 'Idli', 'Vada'],
                     'price': [80, 40, 30]})
menu = menu.set_index('dish')    # the dish names are the labels now
print(menu)
#       price
# dish
# Dosa     80
# Idli     40
# Vada     30
print(menu.iloc[0])              # by position: the first row
# price    80
# Name: Dosa, dtype: int64
print(menu.loc['Dosa'])          # by label: the same row
# price    80
# Name: Dosa, dtype: int64
print(menu.loc[0])
# KeyError: 0
```

- `iloc[0]` is the first row, whatever its label.
- `loc` needs the label: `menu.loc['Dosa']`. No row is labelled 0, so `menu.loc[0]` is a KeyError.

### A change sticks only if you keep it

Most Pandas methods give back a **new** table and leave the old one alone.

```python
t = pd.DataFrame({'dish': ['Dosa', 'Idli'], 'rate': [4.1, 3.8]})

t.rename(columns={'rate': 'Ratings'})        # a new table, not kept
print(t['Ratings'])
# KeyError: 'Ratings'

t = t.rename(columns={'rate': 'Ratings'})    # keep it
print(t['Ratings'])
# 0    4.1
# 1    3.8
# Name: Ratings, dtype: float64
```

- The first `rename` ran with no error. But nobody kept the new table, so `t` still had the old name.
- Keep the result: `t = t.rename(...)`.

### Start again: load the file, rename three columns

*The analyst: pick up where we stopped: the whole city's file, with names we can type.*

A new Colab session forgets everything. So we load the file again and repeat **one** step from last class: `rename`.

In Colab, this cell downloads the file. Lines that start with `!` are commands for Colab, not Python.

```python
url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
url += "assets/000/100/375/original/zomato_dataset.zip"
!wget -q $url
!unzip -o -q zomato_dataset.zip
```

| The part | What it means |
|---|---|
| `pd.read_csv('...')` | read the file into a table: 23,193 listings, 17 columns |
| `df.rename(columns={old: new})` | three long names become short ones |
| `df = ...` | keep the new table |

```python
df = pd.read_csv('zomato_dataset.csv')
df = df.rename(columns={
    'approx_cost(for two people)': 'cost_for_two',
    'votes': 'Total_Votes',
    'rate': 'Ratings'})
print(df[['name', 'Ratings', 'cost_for_two']].head(2))
#              name Ratings cost_for_two
# 0           Jalsa   4.1/5      '800.0'
# 1  Spice Elephant   4.1/5      '800.0'
```

- From here on: `Ratings` (was `rate`), `Total_Votes` (was `votes`), `cost_for_two`.
- Look at the values: `4.1/5` and `'800.0'`. Both are still **text**. That is where we stopped.

**Why the business needs this:** no average is possible on text. The next four steps turn these two columns into numbers.

## 1. Finishing the columns

All of this section runs on the real file, `df`.

### A new column: the rating without `/5`

*Marketing: what is the average rating in the city? The ratings say "4.1/5".*

- For one Python string you know the slice: `'4.1/5'[:-2]` drops the last two characters and keeps `'4.1'`.
- `.str` does a string job on **every row** of a text column, with no loop.
- Assigning to a column name that does not exist yet **creates** the column.

| The part | What it means |
|---|---|
| `df['Ratings']` | the rating column: text such as `4.1/5` |
| `.str[:-2]` | on every row, drop the last two characters |
| `df['only_rating'] = ...` | save the result as a new column |

```python
df['only_rating'] = df['Ratings'].str[:-2]
print(df[['name', 'Ratings', 'only_rating']].head(3))
#               name Ratings only_rating
# 0            Jalsa   4.1/5         4.1
# 1   Spice Elephant   4.1/5         4.1
# 2  San Churro Cafe   3.8/5         3.8
print(df.shape)       # (23193, 18)
```

- A new column, `only_rating`, added at the end: 18 columns. `Ratings` is still there.
- It looks like a number now. But it is still **text**: `'4.1'`.

**Why the business needs this:** the same pattern builds most new columns: take a column, do one job on every row, save it under a new name.

### Text to numbers: one bad value stops everything

*Marketing: still waiting for that average rating.*

In NumPy we converted with `astype(float)`. A Pandas column has it too.

```python
df['only_rating'].astype(float)
# ValueError: could not convert string to float: 'N'

print((df['Ratings'] == 'NEW').sum())     # 147
```

- **ValueError.** Some value is the text `'N'`. Where from? 147 new listings have the rating `NEW`; our slice cut it down to `N`.
- One bad value in 23,193 stops the whole conversion.

**How do we find the bad values without reading 23,193 rows?** Ask for each different value once, with `.unique()`:

```python
print(df['only_rating'].unique())
# ['4.1' '3.8' '3.7' '4.6' '4.0' '4.2' '3.9' '3.0' '3.6' '2.8' '4.4' '3.1'
#  '4.3' '2.6' '3.3' '3.5' '3.8 ' '3.2' '4.5' '2.5' '2.9' '3.4' '2.7' '4.7'
#  'N' '2.4' '2.2' '2.3' '4.8' '3.9 ' '4.2 ' '4.0 ' '4.1 ' '2.9 ' '2.7 '
#  '2.5 ' '2.6 ' '4.5 ' '4.3 ' '3.7 ' '4.4 ' '4.9' '2.1' '2.0' '1.8' '3.4 '
#  '3.6 ' '3.3 ' '4.6 ' '4.9 ' '3.2 ' '3.0 ' '2.8 ' '3.5 ' '3.1 ' '4.8 '
#  '2.3 ' '4.7 ' '2.4 ' '2.1 ' '2.2 ' '2.0 ' '1.8 ']
```

- 23,193 rows, but only about 60 different values. That is a list you can read.
- Almost all of them look like numbers. One does not: `'N'`. That is the value that broke `astype(float)`.

The fix is `pd.to_numeric`:

| The part | What it means |
|---|---|
| `pd.to_numeric(column, ...)` | turn the text in a column into numbers |
| `errors='coerce'` | where a value cannot convert, put **NaN** ("not a number": an empty cell) and carry on |
| `df['only_rating'] = ...` | save the numbers in place of the text |
| `.mean().round(2)` | the average, with 2 decimals |

```python
df['only_rating'] = pd.to_numeric(df['only_rating'],
                                  errors='coerce')
print(df['only_rating'].head(3))
# 0    4.1
# 1    4.1
# 2    3.8
# Name: only_rating, dtype: float64
print(df['only_rating'].mean().round(2))    # 3.9
```

- The type is `float64` now: real numbers.
- Good values convert: `'4.1'` becomes `4.1`. Bad values become empty: `'N'` becomes NaN. No crash.
- The 147 `NEW` listings became NaN, and `mean()` skips them. **The average rating in the city is 3.9.**

**Does `mean()` count the empty cells?** No. It leaves them out of the sum and out of the count.

```python
tiny = pd.to_numeric(pd.Series(['4', '2', 'N']),
                     errors='coerce')
print(tiny.mean())      # 3.0
```

- The values are 4, 2 and NaN. The mean is (4 + 2) divided by **2**, not by 3.
- So on our file the mean adds the 23,046 real ratings and divides by 23,046, not by 23,193.

**Why the business needs this:** real files always hold a few broken values. "Convert what you can, mark the rest as missing" keeps the analysis moving, and `NEW` restaurants rightly have no rating yet.

### Your turn: clean the cost for two

*The manager: and the average cost for two, in the whole city? In Class 2 we got ₹625 for 10 restaurants.*

The cost is text with quote marks inside: `'800.0'`. Three lines: strip the quote marks, convert to numbers, then make a new column with the cost for **one** person. Try it before you read on.

| The part | What it means |
|---|---|
| `.str.strip("'")` | on every row, remove the quote marks at both ends |
| `pd.to_numeric(cost, errors='coerce')` | text to numbers, as for the rating |
| `df['cost_for_two'] / 2` | divide every row by 2 |
| `df['cost_for_one'] = ...` | save the result as a new column |

```python
cost = df['cost_for_two'].str.strip("'")
df['cost_for_two'] = pd.to_numeric(cost, errors='coerce')
df['cost_for_one'] = df['cost_for_two'] / 2
print(df[['name', 'cost_for_two', 'cost_for_one']].head(3))
#               name  cost_for_two  cost_for_one
# 0            Jalsa         800.0         400.0
# 1   Spice Elephant         800.0         400.0
# 2  San Churro Cafe         800.0         400.0
print(df['cost_for_two'].mean().round(2))   # 755.9
```

- Strip, then convert: the same two steps as Class 2, now on 23,193 rows.
- `df['cost_for_two'] / 2`: maths on a whole column, element by element, as in NumPy.
- **The average cost for two is about ₹756.**

**Why the business needs this:** with the cost as a number, the app can sort by price, filter "under ₹500" and show a cost per person. As text, none of that works.

### A True / False column: "Top rated"

*The product team: put a "Top rated" badge on every listing rated above 4.*

A comparison on a column gives True or False for every row: the **mask** you know from NumPy. Save it as a column.

| The part | What it means |
|---|---|
| `df['only_rating'] > 4` | True or False for every row |
| `df['is_good'] = ...` | save the True / False values as a new column |
| `df['is_good'].sum()` | True counts as 1, False as 0: how many are True |

```python
df['is_good'] = df['only_rating'] > 4
print(df[['name', 'only_rating', 'is_good']].head(3))
#               name  only_rating  is_good
# 0            Jalsa          4.1     True
# 1   Spice Elephant          4.1     True
# 2  San Churro Cafe          3.8    False
print(df['is_good'].sum())      # 8889
```

- **8,889 listings** are rated above 4: about 38% of the file.
- For example, a "Rated 4.0+" filter or a "Top rated" badge on a food app is a column like this one behind the screen.

**Why the business needs this:** a yes / no column turns a rule into something the app can filter, count and show as a badge.

Check yourself:

```python
s = pd.Series(['10', '20', 'abc'])
print(pd.to_numeric(s, errors='coerce').sum())    # 30.0

t = pd.DataFrame({'price': ['Rs 80', 'Rs 40']})
t['clean'] = t['price'].str[3:]
print(t.shape, t['clean'][0])                     # (2, 2) 80
```

- `errors='coerce'` turns `'abc'` into NaN instead of stopping, and `sum()` skips NaN: 10 + 20. It prints `30.0` because a column with NaN in it is a float column.
- Assigning to a new name adds a column: 2 columns now. `.str[3:]` slices every string from position 3: `'Rs 80'` becomes `'80'` (still text).

**Block recap.** Per column: clean the text (`.str`), convert (`pd.to_numeric`), and build new columns from it.

## 2. Counting values

### `unique` and `nunique`: which areas do we serve?

*The expansion team: in how many areas of Bangalore do we have listings? Which ones?*

The `location` column has 23,193 values, but the same area repeats many times.

| The part | What it means |
|---|---|
| `df['location']` | the area column |
| `.unique()` | each different value, **once** |
| `[:4]` | the first 4 of them |
| `.nunique()` | **how many** different values there are |

```python
print(df['location'].unique()[:4])
# ['Banashankari' 'Basavanagudi' 'Jayanagar' 'Kumaraswamy Layout']
print(df['location'].nunique())       # 88
```

- `unique()` gives a NumPy array of the different areas; we print the first 4 with a slice.
- **88 areas.**

**Why the business needs this:** "where do we operate?" is a question about different values, not about rows.

### `value_counts`: how many listings in each area?

*The expansion team: where should the next delivery hub go? Show me the busiest areas.*

| The part | What it means |
|---|---|
| `.value_counts()` | how many times each value appears, **largest first** |
| `.head(5)` | the first 5: the five busiest areas |

```python
print(df['location'].value_counts().head(5))
# location
# Koramangala 5th Block    1783
# BTM                      1456
# Indiranagar              1350
# HSR                      1162
# Jayanagar                1037
# Name: count, dtype: int64
```

- The result is a Series: the areas are its labels.
- Koramangala 5th Block has the most listings: 1,783. Then BTM, Indiranagar, HSR and Jayanagar.
- Remember Jalsa: these are **listings**, not restaurants. One restaurant can be counted several times. We remove the repeats in section 5.

Check yourself:

```python
s = pd.Series(['BTM', 'HSR', 'BTM', 'BTM', 'HSR'])
print(s.value_counts()['BTM'], s.nunique())     # 3 2
```

`value_counts()` counts each value: BTM appears 3 times. `nunique()` counts the different values: BTM and HSR, 2.

**Why the business needs this:** where demand is concentrated decides where riders, hubs and offers go.

**Block recap.** `unique()`: the different values. `nunique()`: how many. `value_counts()`: how often each one appears, largest first.

## 3. Rows and columns together

We go back to the small table from last class, then try each tool on the real file.

```python
small = pd.DataFrame({
    'name': ['Jalsa', 'Spice Elephant', 'San Churro Cafe',
             'Addhuri Udupi Bhojana', 'Grand Village'],
    'votes': [775, 787, 918, 88, 166],
    'rating': [4.1, 4.1, 3.8, 3.7, 3.8],
    'cost': [800, 800, 800, 300, 600]})
```

### `iloc` with a row and a column

*The support team: I do not need the whole row. Give me one fact about one restaurant.*

Last class `iloc` picked whole rows. Add a **comma** and it picks columns too, exactly like a 2D NumPy array: **rows first, then columns**.

| The part | What it means |
|---|---|
| `small.iloc[0, 1]` | row 0, column 1: one cell |
| `small.iloc[0:2, 0:2]` | rows 0 and 1, columns 0 and 1: a small table |
| `small.iloc[-2:, -1]` | the last 2 rows, the last column |

```python
print(small)
#                     name  votes  rating  cost
# 0                  Jalsa    775     4.1   800
# 1         Spice Elephant    787     4.1   800
# 2        San Churro Cafe    918     3.8   800
# 3  Addhuri Udupi Bhojana     88     3.7   300
# 4          Grand Village    166     3.8   600
print(small.iloc[0, 1])         # 775
print(small.iloc[0:2, 0:2])
#              name  votes
# 0           Jalsa    775
# 1  Spice Elephant    787
print(small.iloc[-2:, -1])
# 3    300
# 4    600
# Name: cost, dtype: int64
```

- Columns are counted from 0 too: `name` is column 0, `votes` 1, `rating` 2, `cost` 3.
- Row 0 is Jalsa and column 1 is `votes`, so `small.iloc[0, 1]` is 775.
- Slices on both sides give a smaller table: the first 2 rows of the first 2 columns.

On the real file it is the same. The first 3 listings, columns 2 and 3:

```python
print(df.iloc[0:3, 2:4])
#               name online_order
# 0            Jalsa          Yes
# 1   Spice Elephant          Yes
# 2  San Churro Cafe          Yes
```

**Why the business needs this:** a support screen shows one fact about one restaurant, not every column of it.

### `loc` with a row and a column

*A restaurant owner: how many votes does Jalsa have? I know names, not positions.*

`loc` works the same way with **names**: the row label first, then the column name.

| The part | What it means |
|---|---|
| `small.set_index('name')` | make the names the row labels (last class) |
| `small_named.loc['Jalsa', 'votes']` | the row labelled Jalsa, the column named votes |
| `[['Jalsa', 'Grand Village'], ['votes', 'cost']]` | a list of row labels, then a list of column names |

```python
small_named = small.set_index('name')
print(small_named.loc['Jalsa', 'votes'])    # 775
print(small_named.loc[['Jalsa', 'Grand Village'],
                      ['votes', 'cost']])
#                votes  cost
# name
# Jalsa            775   800
# Grand Village    166   600
```

- One label and one name give one cell: 775.
- Two labels and two names give a 2 by 2 table. It reads like the question: "votes and cost of Jalsa and Grand Village".

| You know | You write | Example |
|---|---|---|
| positions | `.iloc[row, column]` | `small.iloc[0, 1]` |
| names | `.loc[row label, column name]` | `small_named.loc['Jalsa', 'votes']` |

**Why the business needs this:** "the votes of Jalsa" is how people ask. `loc` lets the code say the same thing.

### Changing a value: point at the cell, then `=`

*The data team: Onesta got 20 new votes, and Truffles' rating went up to 4.6. Update the table.*

The same address that **reads** a cell can **change** it: put it on the left of `=`.

| The part | What it means |
|---|---|
| `shop.iloc[1, 1]` | the cell at row 1, column 1 |
| `= 320` | put 320 in that cell |
| `shop.loc[2, 'rating'] = 4.6` | the row labelled 2, the column named rating: put 4.6 there |

```python
shop = pd.DataFrame({'name': ['Jalsa', 'Onesta', 'Truffles'],
                     'votes': [775, 300, 500],
                     'rating': [4.1, 2.8, 4.5]})

shop.iloc[1, 1] = 320          # row 1, column 1
shop.loc[2, 'rating'] = 4.6    # label 2, column 'rating'
print(shop)
#        name  votes  rating
# 0     Jalsa    775     4.1
# 1    Onesta    320     2.8
# 2  Truffles    500     4.6
```

- `iloc[1, 1]`: row 1 (Onesta), column 1 (votes): 300 became 320.
- `loc[2, 'rating']`: the row labelled 2 (Truffles), the column named rating: 4.5 became 4.6.
- Nothing else moved. And there is no `shop = ...` here: an assignment to a cell changes the table itself.

**Why the business needs this:** data changes every day: new votes, a new rating, a corrected price. Fix the one cell; do not rebuild the table.

### Changing many rows at once: a condition inside `loc`

*The quality team: flag every listing rated below 3, so the team can call those restaurants.*

Start with a new column where every row is 1. Then change only the rows that match a **condition**.

| The part | What it means |
|---|---|
| `shop['flag'] = 1` | a new column; one number is given to every row |
| `shop['rating'] < 3` | the condition: True or False for every row (a mask) |
| `shop.loc[mask, 'flag'] = -1` | in the rows where the mask is True, set the column flag to -1 |

```python
shop['flag'] = 1
shop.loc[shop['rating'] < 3, 'flag'] = -1
print(shop)
#        name  votes  rating  flag
# 0     Jalsa    775     4.1     1
# 1    Onesta    320     2.8    -1
# 2  Truffles    500     4.6     1
```

- Only Onesta is below 3, so only its flag became -1. The others keep 1.
- Read it as: **where** the rating is below 3, **set** the flag to -1.

The same two lines on the real file (the rating column there is `only_rating`):

```python
df['flag'] = 1
df.loc[df['only_rating'] < 3, 'flag'] = -1
print(df['flag'].value_counts())
# flag
#  1    22019
# -1     1174
# Name: count, dtype: int64
```

- **1,174 listings** are rated below 3 and are now flagged -1. The other 22,019 keep 1.
- One line changed 1,174 rows. No loop.

**Why the business needs this:** rules like "below 3 needs a call" or "above 4 gets a badge" touch thousands of rows. A condition does it in one line.

Check yourself:

```python
m = pd.DataFrame({'dish': ['Dosa', 'Idli', 'Vada'],
                  'price': [80, 40, 30],
                  'stock': [10, 0, 5]})
print(m.iloc[2, 1], m.loc[0, 'stock'])    # 30 10

m.loc[m['stock'] == 0, 'price'] = 0
print(m['price'].sum())                   # 110
```

- `iloc[2, 1]`: row 2 (Vada), column 1 (price): 30. `loc[0, 'stock']`: the row labelled 0 (Dosa), the column stock: 10.
- The condition `m['stock'] == 0` is True only for Idli, so only Idli's price becomes 0. The prices are now 80, 0, 30: the sum is 110.

**Block recap.** `iloc[row, column]` by position, `loc[row, column]` by name. Put the address on the left of `=` to change it. A condition in the row place changes every matching row.

## 4. Joining tables: `pd.concat`

### New rows under a table

*The manager: two new restaurants signed up today. Add them to our table.*

`pd.concat` **glues tables together**. With nothing else said, the second table goes **below** the first.

| The part | What it means |
|---|---|
| `pd.concat([small, new])` | a list of tables to glue: the second goes below the first |
| `ignore_index=True` | number the rows again: 0, 1, 2, ... |

```python
new = pd.DataFrame({'name': ['Truffles', 'Onesta'],
                    'votes': [500, 300],
                    'rating': [4.5, 4.4],
                    'cost': [900, 600]})

both = pd.concat([small, new], ignore_index=True)
print(both)
#                     name  votes  rating  cost
# 0                  Jalsa    775     4.1   800
# 1         Spice Elephant    787     4.1   800
# 2        San Churro Cafe    918     3.8   800
# 3  Addhuri Udupi Bhojana     88     3.7   300
# 4          Grand Village    166     3.8   600
# 5               Truffles    500     4.5   900
# 6                 Onesta    300     4.4   600
```

- 7 rows: the 5 old ones, then the 2 new ones. The columns matched by **name**.
- With `ignore_index=True` the rows are numbered 0 to 6.

Without it, the new rows keep their own labels 0 and 1. Two rows are called 0:

```python
print(pd.concat([small, new]))
#                     name  votes  rating  cost
# 0                  Jalsa    775     4.1   800
# 1         Spice Elephant    787     4.1   800
# 2        San Churro Cafe    918     3.8   800
# 3  Addhuri Udupi Bhojana     88     3.7   300
# 4          Grand Village    166     3.8   600
# 0               Truffles    500     4.5   900
# 1                 Onesta    300     4.4   600
```

Check yourself:

```python
a = pd.DataFrame({'dish': ['Dosa', 'Idli', 'Vada'],
                  'price': [80, 40, 30]})
b = pd.DataFrame({'dish': ['Tea', 'Coffee'],
                  'price': [15, 25]})
print(pd.concat([a, b], ignore_index=True).shape)    # (5, 2)
```

The second table goes below the first: 3 + 2 = 5 rows. Both have the same two columns, so there are still 2.

**Why the business needs this:** data arrives in pieces: today's sign-ups, another city's file, last month's orders. `pd.concat` puts the pieces in one table.

### A new column beside: `axis=1`

*The manager: the delivery team sent the average delivery time of each restaurant. Put it next to our table.*

`axis=1` means **beside**, as with two Series last class.

| The part | What it means |
|---|---|
| `[small, times]` | the two tables to glue |
| `axis=1` | put the second one **beside** the first: new columns, not new rows |

```python
times = pd.DataFrame({'delivery_min': [30, 25, 35, 20, 40]})
print(pd.concat([small, times], axis=1))
#                     name  votes  rating  cost  delivery_min
# 0                  Jalsa    775     4.1   800            30
# 1         Spice Elephant    787     4.1   800            25
# 2        San Churro Cafe    918     3.8   800            35
# 3  Addhuri Udupi Bhojana     88     3.7   300            20
# 4          Grand Village    166     3.8   600            40
```

- 5 columns: the delivery time sits beside the other four. Still 5 rows.
- The rows are matched by their labels: 0 with 0, 1 with 1.
- Below (the default) adds **rows**. `axis=1` adds **columns**.

**Why the business needs this:** each team keeps its own sheet. Joining them side by side gives one table with everything about a restaurant.

**Block recap.** `pd.concat` glues tables: below by default, beside with `axis=1`. `ignore_index=True` numbers the rows again.

## 5. Duplicates

### `duplicated`: is this row a repeat?

*The manager: last class Jalsa showed up 11 times. How do we find rows that are repeats?*

A small table first. Two rows of it are exactly the same. Which ones?

| The part | What it means |
|---|---|
| `dup.duplicated()` | True for a row that is a repeat of an **earlier** row, in every column |
| `.sum()` | True counts as 1: how many repeats |

```python
dup = pd.DataFrame({
    'name': ['Jalsa', 'Onesta', 'Truffles', 'Onesta', 'Jalsa'],
    'area': ['Banashankari', 'HSR', 'Koramangala', 'HSR',
             'Marathahalli'],
    'votes': [775, 300, 500, 300, 2173]})
print(dup)
#        name          area  votes
# 0     Jalsa  Banashankari    775
# 1    Onesta           HSR    300
# 2  Truffles   Koramangala    500
# 3    Onesta           HSR    300
# 4     Jalsa  Marathahalli   2173
print(dup.duplicated())
# 0    False
# 1    False
# 2    False
# 3     True
# 4    False
# dtype: bool
print(dup.duplicated().sum())    # 1
```

- Row 3 (Onesta, HSR, 300) is the same as row 1 in **every** column: True.
- Row 1 itself is False: the first time a row appears, it is not a repeat.
- Row 4 is Jalsa again, but in another area with other votes. It is a different row: False.

`keep` says which copy is **not** marked:

| You write | Rows marked True |
|---|---|
| `dup.duplicated()` | row 3. The first copy (row 1) is not marked. Same as `keep='first'` |
| `dup.duplicated(keep='last')` | row 1. The last copy (row 3) is not marked |
| `dup.duplicated(keep=False)` | rows 1 and 3: every copy |

```python
print(dup.duplicated(keep='last').sum())    # 1
print(dup.duplicated(keep=False).sum())     # 2
```

**Why the business needs this:** a row counted twice inflates every total: votes, listings, revenue. First find the repeats.

### `drop_duplicates`: remove the repeats

*The manager: give me the table with each restaurant only once.*

| The part | What it means |
|---|---|
| `dup.drop_duplicates()` | remove rows that repeat an earlier row in every column |
| `subset=['name']` | look only at these columns when deciding what is a repeat |
| `keep='first'` | which copy stays: `'first'` (the default), `'last'`, or `False` to remove all copies |

```python
print(dup.drop_duplicates())
#        name          area  votes
# 0     Jalsa  Banashankari    775
# 1    Onesta           HSR    300
# 2  Truffles   Koramangala    500
# 4     Jalsa  Marathahalli   2173
print(dup.drop_duplicates(subset=['name']))
#        name          area  votes
# 0     Jalsa  Banashankari    775
# 1    Onesta           HSR    300
# 2  Truffles   Koramangala    500
```

- First line: only row 3 goes (the exact repeat). 4 rows are left, with two Jalsa rows: they are different outlets.
- Second line: looking only at the name, the second Jalsa is a repeat too. 3 rows are left: one per name.
- It gives back a new table. To keep it: `dup = dup.drop_duplicates()`.

The same two lines with another `keep`:

```python
print(dup.drop_duplicates(subset=['name'], keep='last'))
#        name          area  votes
# 2  Truffles   Koramangala    500
# 3    Onesta           HSR    300
# 4     Jalsa  Marathahalli   2173
print(dup.drop_duplicates(keep=False))
#        name          area  votes
# 0     Jalsa  Banashankari    775
# 2  Truffles   Koramangala    500
# 4     Jalsa  Marathahalli   2173
```

- `keep='last'`: the last copy of each name stays (look at the labels: 2, 3, 4).
- `keep=False`: both Onesta rows go. No copy stays.

**You decide what "the same" means.** Same in every column? Same name? Same name and area? The business question decides the `subset`.

**Why the business needs this:** "how many restaurants do we have?" has different answers for different meanings of "the same". Choose the meaning first.

### On the real file: how many restaurants do we really have?

*The manager: 23,193 listings. But how many restaurants?*

| The part | What it means |
|---|---|
| `df.duplicated().sum()` | how many rows repeat an earlier row in every column |
| `subset=['name', 'address']` | "the same restaurant" = the same name at the same address |
| `one = ...` | keep the new table, with each restaurant once |
| `len(one)` | how many rows are left |

```python
print(df.duplicated().sum())      # 0
one = df.drop_duplicates(subset=['name', 'address'])
print(len(one))                   # 4605
```

- **No exact repeats.** The 11 Jalsa rows are not the same in every column: each has a different listing type (Buffet, Delivery, Dine-out) or city page.
- So we say what "the same restaurant" means: the same **name** at the same **address**.
- `len(one)` counts the rows that are left: **4,605 restaurants**, not 23,193 listings.

Jalsa goes from 11 rows to 2: its two outlets.

```python
print(len(df[df['name'] == 'Jalsa']))     # 11
print(len(one[one['name'] == 'Jalsa']))   # 2
print(one[one['name'] == 'Jalsa'][['name', 'location']])
#        name      location
# 0     Jalsa  Banashankari
# 3325  Jalsa  Marathahalli
```

Check yourself: which statement about `df.drop_duplicates()` is **false**?

1. By default it keeps the first copy of each repeated row.
2. `subset` chooses the columns to compare.
3. It removes repeated columns, not rows.
4. `keep=False` removes every copy of a repeated row.

Statement 3 is false. It works on **rows**: it removes rows that repeat an earlier row. The other three are true.

**Why the business needs this:** every count so far (areas, top-rated listings) was a count of listings. For "how many restaurants", remove the repeats first.

**Block recap.** `duplicated()` marks the repeats. `drop_duplicates()` removes them. `subset` says which columns must match; `keep` says which copy stays.

## 6. Totals and averages

### One number from a whole column: `sum`, `count`, `mean`

*The manager: one slide for the weekly review: total votes, how many listings are rated, the average cost, the cheapest and the costliest.*

You know these from NumPy. On a Pandas column they are the same, and you ask **by column name**.

| The part | What it means |
|---|---|
| `df['Total_Votes'].sum()` | add up every value in the column |
| `.count()` | how many cells hold a value (empty cells are skipped) |
| `.mean().round(2)` | the average, with 2 decimals |
| `.min()`, `.max()` | the smallest and the largest value |

```python
print(df['Total_Votes'].sum())                 # 13940720
print(df['only_rating'].count())               # 23046
print(df['cost_for_two'].mean().round(2))      # 755.9
print(df['cost_for_two'].min(), df['cost_for_two'].max())
# 40.0 6000.0
```

- About 13.9 million votes in all.
- **23,046** ratings, not 23,193: the 147 `NEW` listings became empty (NaN), and `count()` skips empty cells. So do `sum()` and `mean()`.
- The average cost for two is about ₹756. The cheapest is ₹40 and the costliest ₹6,000.

**Why the business needs this:** a manager reads totals and averages, not 23,193 rows. And knowing that empty cells are skipped explains numbers that "do not add up".

### `.agg`: several summaries in one go

*The manager: the same summary for votes and for cost, side by side.*

| The part | What it means |
|---|---|
| `small[['votes', 'cost']]` | 1. take these two columns |
| `.agg(['sum', 'mean', 'max'])` | 2. for each column, work out these three numbers |

```python
print(small[['votes', 'cost']].agg(['sum', 'mean', 'max']))
#        votes    cost
# sum   2734.0  3300.0
# mean   546.8   660.0
# max    918.0   800.0
```

- 2 columns and 3 summaries give a small table: one row per summary, one column per column asked.
- Read it across: the total of the votes is 2734 and of the costs 3300.

On the real file:

```python
cols = df[['Total_Votes', 'cost_for_two']]
print(cols.agg(['mean', 'min', 'max']).round(1))
#       Total_Votes  cost_for_two
# mean        601.1         755.9
# min           0.0          40.0
# max       16832.0        6000.0
```

- Votes: 601 on average, from 0 to 16,832. Cost for two: ₹756 on average, from ₹40 to ₹6,000.
- `.round(1)` keeps one decimal, so the numbers are easy to read.

**Why the business needs this:** one line gives the manager's whole summary table, instead of six separate lines.

**Block recap.** `sum`, `count`, `mean`, `min`, `max` give one number from a column, and skip empty cells. `.agg([...])` gives several of them for several columns.

## 7. Sorting

### `sort_values`: put the rows in order

*The product team: a "Most popular" list: the restaurants with the most votes first.*

| The part | What it means |
|---|---|
| `small.sort_values(by='votes')` | order the rows by this column, smallest first |
| `ascending=False` | largest first |

```python
print(small.sort_values(by='votes', ascending=False))
#                     name  votes  rating  cost
# 2        San Churro Cafe    918     3.8   800
# 1         Spice Elephant    787     4.1   800
# 0                  Jalsa    775     4.1   800
# 4          Grand Village    166     3.8   600
# 3  Addhuri Udupi Bhojana     88     3.7   300
```

- San Churro Cafe (918 votes) is first, Addhuri Udupi Bhojana (88) is last.
- **Whole rows move together**: each restaurant keeps its own rating and cost. Look at the labels on the left: 2, 1, 0, 4, 3.
- It gives back a new table; `small` itself is not changed.

On the real file, on the table with each restaurant once (`one`):

```python
top = one.sort_values(by='Total_Votes', ascending=False)
print(top[['name', 'location', 'Total_Votes']].head(3))
#                              name               location  Total_Votes
# 1634  Byg Brewski Brewing Company          Sarjapur Road        16345
# 8157                         Toit            Indiranagar        14956
# 3629                     Truffles  Koramangala 5th Block        14654
```

The three most voted restaurants in Bangalore: Byg Brewski Brewing Company, Toit, Truffles.

The same sort on the raw file, with the repeats still in it:

```python
raw = df.sort_values(by='Total_Votes', ascending=False)
print(raw[['name', 'location', 'Total_Votes']].head(3))
#                               name       location  Total_Votes
# 22232  Byg Brewski Brewing Company  Sarjapur Road        16832
# 22531  Byg Brewski Brewing Company  Sarjapur Road        16832
# 22364  Byg Brewski Brewing Company  Sarjapur Road        16832
```

- The top three rows are all Byg Brewski: the same restaurant, listed three times. Removing the repeats first gives a real top three.
- The votes differ a little (16,345 and 16,832): `one` kept the **first** listing of each restaurant, and that listing shows 16,345 votes.

**Why the business needs this:** every "top 10", "cheapest first" or "best rated" list on an app is a sort. And a sort on dirty data gives a wrong list.

### Sorting by two columns: the second one breaks ties

*The product team: cheapest first. And when two places cost the same, show the more popular one first.*

| The part | What it means |
|---|---|
| `by=['cost', 'votes']` | sort by cost first; use votes only when the cost is the same |
| `ascending=[True, False]` | one True or False per column: cost smallest first, votes largest first |

```python
print(small.sort_values(by=['cost', 'votes'],
                        ascending=[True, False]))
#                     name  votes  rating  cost
# 3  Addhuri Udupi Bhojana     88     3.7   300
# 4          Grand Village    166     3.8   600
# 2        San Churro Cafe    918     3.8   800
# 1         Spice Elephant    787     4.1   800
# 0                  Jalsa    775     4.1   800
```

- First the cost: 300, 600, then the three at 800.
- Among the three at 800 the votes decide, largest first: 918, 787, 775.
- The second column is used **only for ties** in the first.

Check yourself: what does `df.sort_values(by=['age', 'salary'], ascending=[True, False])` do?

It sorts by age, smallest first. Salary is used only when two rows have the same age, and then the larger salary comes first. The list in `ascending` has one entry per column, in the same order.

**Why the business needs this:** real lists have ties: many places cost the same. The second column decides who goes first.

**Block recap.** `sort_values(by=...)` orders whole rows. `ascending=False` for largest first. With two columns, the second one only breaks ties.

## Recap

- Clean a text column: `.str` to cut or strip, `pd.to_numeric(..., errors='coerce')` to convert; new columns by assignment.
- `unique`, `nunique`, `value_counts` count the different values.
- `iloc[row, column]` by position, `loc[row, column]` by name. On the left of `=` they change values; a condition changes many rows.
- `pd.concat` glues tables: below by default, beside with `axis=1`.
- `duplicated` finds repeats, `drop_duplicates` removes them; `subset` says what "the same" means.
- `sum`, `count`, `mean`, `.agg` summarise; `sort_values` orders whole rows.

## The business questions, answered

| The question | Our answer |
|---|---|
| The average rating and cost for two | 3.9, and about ₹756 (after cleaning the text). |
| The busiest areas | 88 areas; Koramangala 5th Block leads with 1,783 listings. |
| Flag listings rated below 3 | 1,174 listings flagged -1, in one line. |
| How many restaurants do we really have? | 4,605 (same name and address), not 23,193 listings. Jalsa: 2 outlets, not 11. |
| The weekly numbers | About 13.9 million votes; 23,046 rated listings; cost from ₹40 to ₹6,000. |
| The most popular restaurants | Byg Brewski Brewing Company, Toit, Truffles. |

**Next class:** a new case, Amazon sales data.
