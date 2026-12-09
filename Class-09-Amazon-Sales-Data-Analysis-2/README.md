# Class 9 · Amazon Sales Data Analysis 2

The ninth class of Data Foundations: the second class on the online store. Last class we **built** one table from two files and summarised it per category. Today we **prepare** it: empty cells, a better shape, labels, text, dates.

We start with a short return to `groupby`: what kind of thing does it give back? Then we bring back last class's table in one cell and go on from there.

By the end of the class we should be able to answer these:

| Who asks | The question |
|---|---|
| The data team | Where are the empty cells in our table, and how many? |
| The customer experience team | A ratings report, with no empty rating in it |
| Category managers | 13 rows have no category. Keep them, and mark them |
| The reporting team | Both prices in one column, ready for a chart |
| The pricing team (homework) | For each category: the average actual price and discounted price, side by side |
| The marketing team | Put every product in a price band: Low, Medium, High, Very High |
| The quality team | Which products say "durable" in their description? |
| The operations team | On which day of the week do most orders come? |
| The analytics team | Save the clean table, to share it |

The tool for each question is in [Which tool answered each question?](#which-tool-answered-each-question). The answers are in [The business questions, answered](#the-business-questions-answered).

**By the end of this class you can:**

- Say what a `groupby` gives back, a Series or a DataFrame, and turn its labels into a column with `reset_index()`.
- Find empty cells with `isna().sum()`, remove rows with `dropna`, fill with `fillna`, and say which choice you made.
- Turn a wide table into a long one with `pd.melt`, and say what each shape is good at.
- Turn numbers into bands with `pd.cut`, and check the result for NaN.
- Search text with `.str.contains`, and read the matches before trusting the count.
- Turn text into real dates with `pd.to_datetime`, pull out parts with `.dt`, and save a table with `to_csv`.

**In class (9 December) we reached `pd.cut`.** The parts after it, searching text with `.str.contains`, dates, and saving with `to_csv`, are in these notes and on the class page, and they open the next class.

**Homework (study on your own, after class):** when to fill with the median or the mode, and summary grids with `pivot_table`. Both are at the end of these notes, under [Homework](#homework-study-these-two-parts-on-your-own).

## How to use this folder

| File | What it is |
|---|---|
| [`index.html`](index.html) | The interactive class page. **Step by step** shows a little at a time (press → or Next). **Show everything** gives the whole class on one page. |
| [`code/`](code/) | Every example from the class as a runnable file, in order. |
| [`PRACTICE.md`](PRACTICE.md) | 27 practice questions on new business data, from warm-up to a Challenge band, each with an explained answer. |
| [`Data-Foundations-Class-09-Amazon-Sales-Data-Analysis-2.ipynb`](Data-Foundations-Class-09-Amazon-Sales-Data-Analysis-2.ipynb) | The same examples as one notebook. Upload it to [Google Colab](https://colab.research.google.com/) and run the cells, nothing to install. |

Run the code in Google Colab. Every file in `code/` needs the two data files: the download lines are at the top of each file, and in [Our table from last class, in one cell](#our-table-from-last-class-in-one-cell) below.

Four parts are marked **Extra**. They show one more use of a tool. Nothing after them depends on them. Two parts are marked **Homework**: they were not taught in class, and you are expected to study them.

---

## Last class: which tool answered each question?

| Who asked | The question | The tool |
|---|---|---|
| Category managers | Which categories give the biggest discounts? | `groupby` and `mean` |
| Category managers | Keep every order, even when a product detail is missing | a left join: `how='left'` |
| The pricing team | What discount does each product give, in percent? | `.apply` with `axis=1` |
| The analytics team | Orders are in one file, product details in another. Put them in one table | `pd.merge` |
| Category managers | How many products stand behind each average? | `count`, `.agg` |
| The pricing team | Prices are text like `₹1,099`. Make them numbers | `.apply` on a column |

So far: two files became one table, the prices became numbers, and `groupby` gave one answer per category. Today starts with `groupby`.

## Before we start: `groupby` once more

Every example starts with this line:

```python
import pandas as pd
```

### `groupby`, one more time

*The sales head: not one total for the whole company. One total **per city**.*

A `groupby` line answers a **"per something"** question. It does three things, in this order:

1. **Split**: put the rows with the same key together.
2. **Apply**: work out one answer for each group.
3. **Combine**: put the answers in one small table.

| The part | What it means |
|---|---|
| `w.groupby('city')` | 1. split: one group per city |
| `['orders']` | 2. from each group, take this column |
| `.sum()` | 3. one total per group, then combine |

```python
import pandas as pd

w = pd.DataFrame({'city': ['Goa', 'Pune', 'Goa', 'Pune', 'Goa'],
                  'orders': [5, 10, 15, 30, 10],
                  'refunds': [1, 0, 2, 3, 0]})

print(w.groupby('city')['orders'].sum())
# city
# Goa     30
# Pune    40
# Name: orders, dtype: int64
```

| Step | Goa | Pune |
|---|---|---|
| 1. Split: the orders of each city | 5, 15, 10 | 10, 30 |
| 2. Apply: the sum of each group | 30 | 40 |

- Goa: 5 + 15 + 10 = 30. Pune: 10 + 30 = 40.
- Two cities, two groups, two answers.

Check yourself: in `w.groupby('city')['orders'].sum()`, which part decides **the groups**?

`groupby('city')`. The column inside `groupby( )` is the key: rows with the same city go together. `['orders']` is the column we ask about. `.sum()` is the answer we want for each group.

Check yourself: how many order rows does each city have?

```python
print(w.groupby('city')['orders'].count())
# city
# Goa     3
# Pune    2
# Name: orders, dtype: int64
```

`count` says how many values each group holds: Goa 3, Pune 2. It does not add them.

**Why the business needs this:** a manager never asks about "all rows". The questions are per city, per category, per month. Each one is a groupby.

### What does a groupby give back: a Series or a DataFrame?

*The analytics team: I want to sort the result and pick the best city. What kind of thing is the result?*

Two shapes we know:

- A **Series** is **one** column of values with labels.
- A **DataFrame** is a table: **several** columns.

A groupby gives back one of these two. Which one depends on **what you ask for**.

**Case 1: one column, one answer.** We keep the result in a name, `one`, and ask Python what it is.

| The part | What it means |
|---|---|
| `one = w.groupby('city')['orders'].sum()` | keep the result of the groupby |
| `print(type(one))` | `type( )` says what kind of thing it is |

```python
one = w.groupby('city')['orders'].sum()
print(one)
# city
# Goa     30
# Pune    40
# Name: orders, dtype: int64
print(type(one))
# <class 'pandas.core.series.Series'>
```

- **A Series.** One list of values: 30 and 40.
- Its **labels** are the cities, `Goa` and `Pune`. Not 0 and 1.
- Its name is `orders`, the column we asked about.
- Five rows went in. One value per city came out.

**What can we do with it?** Everything we do with any Series.

```python
print(one.loc['Pune'])
# 40
print(one.sort_values(ascending=False))
# city
# Pune    40
# Goa     30
# Name: orders, dtype: int64
print(one.max())
# 40
```

- `one.loc['Pune']`: pick one answer by its label. 40.
- `sort_values(ascending=False)`: best city first.
- `one.max()`: the largest total.

**Why the business needs this:** the answer of a groupby is not the end. The manager wants it sorted, or only its top row. A Series can do both.

### Two columns, or two answers: a DataFrame

*The analytics team: orders and refunds, side by side, for each city.*

**Case 2: two columns.** Put a **list** of column names in the brackets. That is why there are two pairs of brackets.

| The part | What it means |
|---|---|
| `['orders']` | one name: one column |
| `[['orders', 'refunds']]` | a list of names: several columns |

```python
two = w.groupby('city')[['orders', 'refunds']].sum()
print(two)
#       orders  refunds
# city
# Goa       30        3
# Pune      40        3
print(type(two))
# <class 'pandas.core.frame.DataFrame'>
```

- **A DataFrame**: a small table. One row per city, one column per column we asked about.
- The cities are still the **labels** of the rows.

**Case 3: one column, two answers.** `.agg` with a list of functions also gives a table: one column per function.

```python
print(w.groupby('city')['orders'].agg(['sum', 'mean']))
#       sum  mean
# city
# Goa    30  10.0
# Pune   40  20.0
```

- One row per city. One column for `sum`, one for `mean`. A DataFrame.

**Say it first, then check**: Series or DataFrame? Here `g = w.groupby('city')`.

| The line | What comes back |
|---|---|
| `g[['orders', 'refunds']].sum()` | **DataFrame**: two columns |
| `g['orders'].mean()` | **Series**: one column, one answer |
| `g['orders'].agg(['sum', 'mean'])` | **DataFrame**: two answers |
| `g[['orders']].sum()` | **DataFrame**: a list of one column is still a list |

**The cities are labels, not a column.** Want them back as a normal column, for a merge or a chart? `reset_index()`, from Class 6.

```python
table = one.reset_index()
print(table)
#    city  orders
# 0   Goa      30
# 1  Pune      40
```

- `city` is a column again, and the rows are numbered 0 and 1.
- A Series went in. A normal two-column table came out.

Check yourself: you run `df.groupby("Region")["Sales"].mean()`. What comes back?

A Series, with the regions as its labels. One column and one function give one value per group. With a list of columns, or several functions in `.agg`, the result is a DataFrame.

**Why the business needs this:** the result of a groupby is itself a small table. Knowing its shape tells you what you can do next: sort it, filter it, merge it, plot it.

**Block recap.** `groupby(key)[column].function()` gives a **Series**. A list of columns, or `.agg` with several functions, gives a **DataFrame**. Either way the keys are the labels; `reset_index()` turns them into a column.

### Our table from last class, in one cell

*The analytics team: same store, same data. Bring back the table we built last class.*

A new Colab session starts empty. This cell downloads the two files again. Lines that start with `!` are commands for Colab, not Python.

```python
url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
url += "assets/000/101/214/original/amazon_data4.zip"
!wget -q $url
!unzip -o -q amazon_data4.zip
```

And this cell repeats last class in a few lines: **merge** the two files, make the **prices numbers**, add the **discount** column.

```python
import pandas as pd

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
print(df.shape)
# (1737, 17)
```

- 1,737 rows and 17 columns: every order with its product details.
- Remember last class: 1,465 orders became 1,737 rows, because some ids repeat. So today we say **rows**, not products or orders.
- Nothing new here. Every line is from last class.

**Why the business needs this:** real analysis runs over many days. The first cell of each day rebuilds the table, so everyone starts from the same place.

### Keeping only some groups

*The customer experience team: which categories are rated 4 or above on average? And drop the categories that are too small to judge.*

**Way 1.** The result of a groupby is a Series. Filter it with a mask, as you filter any Series.

| The part | What it means |
|---|---|
| `avg = df.groupby('category')['rating'].mean()` | the average rating of each category |
| `avg >= 4` | True or False for each category (a mask) |
| `avg[avg >= 4]` | keep the True ones |

```python
avg = df.groupby('category')['rating'].mean()
print(avg[avg >= 4].round(2))
# category
# Computers&Accessories    4.16
# Electronics              4.09
# Health&PersonalCare      4.00
# Home&Kitchen             4.05
# HomeImprovement          4.25
# OfficeProducts           4.31
# Toys&Games               4.30
# Name: rating, dtype: float64
```

- Seven of the nine categories average 4 or more.
- Car&Motorbike (3.8) and MusicalInstruments (3.9) do not.

**Way 2.** `.filter` on the groups keeps the **rows** of the groups that pass a test.

| The part | What it means |
|---|---|
| `df.groupby('category')` | one group per category |
| `.ngroups` | how many groups there are |
| `.filter(...)` | keep or drop each whole group |
| `lambda g: len(g) >= 30` | the test: `g` is one group (a small table). True means keep its rows |

```python
print(df.groupby('category').ngroups)    # 9 groups to begin with

big = df.groupby('category').filter(
    lambda g: len(g) >= 30)              # keep groups of 30+ rows
print(len(df), len(big))                 # 1737 1717
print(big.groupby('category').ngroups)   # 4 groups left
```

- `.ngroups` counts the groups of a groupby: 9 categories to begin with.
- Four categories pass. Their rows stay: 1,717 of the 1,737.
- The result is a normal table of rows, not a summary. The small categories are simply gone from it.

**Why the business needs this:** comparing a category of 600 products with a category of 1 is not fair. Filter the groups first, then compare.

**Block recap.** After a groupby you can: summarise (`mean`, `count`, `.agg`), or keep some groups (a mask, or `.filter`). One more, running your own function per group, is in the [Extra part at the end](#extra-apply-on-groups-your-own-function-for-each-group).

## 1. Missing values

### Empty cells: find them first

*The data team: before any average: are there empty cells in our table? Where?*

Real tables have empty cells. A product with no rating yet. A price nobody typed. Pandas shows an empty cell as `NaN` ("not a number"). In code we write it as `np.nan`.

```python
import numpy as np

t = pd.DataFrame({'item': ['Pen', 'Bag', 'Cap', 'Mug'],
                  'rating': [4.2, np.nan, 3.9, np.nan],
                  'city': ['Pune', 'Goa', np.nan, 'Goa']})
print(t)
#   item  rating  city
# 0  Pen     4.2  Pune
# 1  Bag     NaN   Goa
# 2  Cap     3.9   NaN
# 3  Mug     NaN   Goa
```

- Two ratings are empty. One city is empty.

**First, a question we know.** Which rows are from Goa? A mask with `==`: compare the column with the value we look for.

```python
print(t['city'] == 'Goa')     # True where the city is Goa
# 0    False
# 1     True
# 2    False
# 3     True
# Name: city, dtype: bool
```

- `True` for rows 1 and 3: the two Goa rows. This is how we find a value.

**Now the same question for the empty cells.** Which ratings are empty? The same idea: compare the column with `np.nan`.

```python
print(t['rating'] == np.nan)  # does == find the empty cells?
# 0    False
# 1    False
# 2    False
# 3    False
# Name: rating, dtype: bool
```

- **False, everywhere.** Rows 1 and 3 have no rating, and the mask still says False. The Goa way does not work for NaN.

**Why?** Ask Python directly: is NaN equal to NaN?

```python
print(np.nan == np.nan)       # is NaN equal to NaN?
# False
```

- **NaN means "unknown".** One unknown rating may be 4.2. The other may be 3.1.
- Are two unknown values the same? Nobody can say. So the answer is `False`.
- NaN is not equal to anything, not even to another NaN. So `==` can never find an empty cell.

**The tool: `isna()`.** It asks every cell one question: are you empty?

```python
print(t.isna())
#     item  rating   city
# 0  False   False  False
# 1  False    True  False
# 2  False   False   True
# 3  False    True  False
```

- The same shape as the table. `True` where the cell is empty: the three empty cells are the only True cells.

**Count them.** `True` counts as 1 (Class 2). So a `.sum()` counts the empty cells of each column.

| The part | What it means |
|---|---|
| `t.isna()` | True where a cell is empty |
| `.sum()` | add the Trues, going down each column |

```python
print(t.isna().sum())
# item      0
# rating    2
# city      1
# dtype: int64
```

- `rating`: 2 empty. `city`: 1 empty. `item`: none.
- `isnull()` is a second name for the same tool.

Check yourself:

```python
s = pd.Series([10, np.nan, 30, np.nan])
print(s.isna().sum(), s.mean())     # 2 20.0
```

Two cells are empty, so `isna().sum()` is 2. `mean()` leaves empty cells out: (10 + 30) / 2 = 20. It does not divide by 4.

**Why the business needs this:** an average quietly skips empty cells. If you do not know how many are empty, you do not know how many rows your number stands for.

### The empty cells in our table

*The data team: same question, on the real table: which columns have empty cells, and how many?*

One line, the same as on the small table.

```python
print(df.isna().sum())
# product_id              0
# user_id                 0
# user_name               0
# review_id               0
# review_title            0
# review_content          0
# order_timestamp         0
# product_name            0
# category               13
# discounted_price       13
# actual_price            8
# rating                 20
# rating_count            2
# about_product           0
# img_link                0
# product_link            0
# calculated_discount    21
# dtype: int64
```

- `rating`: 20 empty cells. `category`: 13.
- Six columns have empty cells. The other eleven are complete.

**Why 21 in `calculated_discount`?** We made it from the two prices.

- 13 rows have no discounted price. 8 other rows have no actual price. 13 + 8 = 21.
- **A calculation with an empty cell gives an empty cell.** Empty cells travel into every column you build.

**AI moment.** Ask Gemini in Colab, then check its answer against the output above.

> In my DataFrame df, which columns have missing values and how many? Give me one line of pandas, and explain the output in two lines.

**Why the business needs this:** 1,737 rows does not mean 1,737 ratings. A report should say "the average of the 1,717 rows that have a rating", not "the average rating".

### `dropna`: remove the rows with empty cells

*The customer experience team: send me the ratings report. No row with an empty rating in it.*

`dropna()` removes **rows** that have an empty cell. It gives back a **new** table. `t` itself does not change.

```python
print(t.dropna())
#   item  rating  city
# 0  Pen     4.2  Pune
```

- **Only Pen.** `t` has 4 rows; 1 is left. A row goes if **any** cell in it is empty.
- Cap has a rating. It went anyway: its city is empty.

**Look at one column only: `subset`.** The ratings report does not care about the city.

| The part | What it means |
|---|---|
| `t.dropna(` | remove rows with an empty cell |
| `subset=['rating']` | but look only at this column |

```python
print(t.dropna(subset=['rating']))
#   item  rating  city
# 0  Pen     4.2  Pune
# 2  Cap     3.9   NaN
```

- Cap stays: its rating is there. Only Bag and Mug go.

**On our table.** 20 ratings are empty.

```python
print(len(df), len(df.dropna()))
# 1737 1681
print(len(df.dropna(subset=['rating'])))
# 1717
```

- A plain `dropna()` leaves 1,681 rows: **56 rows gone**, for any empty cell in any column.
- With `subset`, 1,717 rows stay: only the 20 with no rating go.
- 36 rows saved.

Check yourself:

```python
x = pd.DataFrame({'a': [1, np.nan, 3],
                  'b': [np.nan, 5, 6]})
print(len(x.dropna()),
      len(x.dropna(subset=['a'])))      # 1 2
```

A plain `dropna()` keeps only the rows with no empty cell at all: the last row. With `subset=['a']` only column `a` is checked: rows 0 and 2 stay.

**Why the business needs this:** every dropped row is real data, gone from every later count. Drop only the rows your question cannot use.

### `fillna`: put a value in the empty cells

*Category managers: 13 rows have no category. Do not throw them away. Mark them.*

`dropna` removes the row. `fillna(value)` **keeps the row** and writes a value into the empty cell.

| The part | What it means |
|---|---|
| `t['city']` | one column |
| `.fillna('Unknown')` | every empty cell gets this value |

```python
print(t['city'].fillna('Unknown'))
# 0       Pune
# 1        Goa
# 2    Unknown
# 3        Goa
# Name: city, dtype: object
```

- Row 2 had no city. Now it says `Unknown`.
- A new Series comes back. To keep it, store it in a column.

**For numbers: which value?** The easy choice is 0. Try it on the ratings: 4.2 and 3.9, two empty.

```python
print(t['rating'].mean())               # 4.05
print(t['rating'].fillna(0).mean())     # 2.025
```

- Filling with 0 says "these two products were rated 0". Nobody said that.
- The average falls from 4.05 to 2.025. A wrong picture of the products.

**A safer value: the average of the column.**

```python
mean_rating = t['rating'].mean()
print(t['rating'].fillna(mean_rating))
# 0    4.20
# 1    4.05
# 2    3.90
# 3    4.05
# Name: rating, dtype: float64
```

- The two empty cells now hold 4.05, the average of the ratings we do have.
- The average of the column stays 4.05.

| The `rating` column | Row 0 | Row 1 | Row 2 | Row 3 | Average |
|---|---|---|---|---|---|
| with the empty cells | 4.2 | NaN | 3.9 | NaN | 4.05 |
| after `fillna(0)` | 4.2 | 0.0 | 3.9 | 0.0 | 2.025 |
| after `fillna(mean_rating)` | 4.2 | 4.05 | 3.9 | 4.05 | 4.05 |

**Homework:** the mean is one guess. When is the median or the mode a better one? See [Homework 1](#homework-1-fill-with-the-mean-the-median-or-the-mode).

**Why the business needs this:** a filled value is a guess. A good guess keeps the row in the report. A bad guess changes the answer.

### Fill our table, with care

*Category managers: fill what is safe to fill. And tell me what you filled.*

We fill into **new columns**. The original columns still show where the empty cells were.

```python
mean_rating = df['rating'].mean()
df['rating_filled'] = df['rating'].fillna(mean_rating)
df['category_filled'] = df['category'].fillna('Unknown')

cols = ['rating', 'rating_filled',
        'category', 'category_filled']
print(df[cols].isna().sum())
# rating             20
# rating_filled       0
# category           13
# category_filled     0
# dtype: int64
```

- `rating_filled`: the 20 empty cells now hold 4.11, the average rating.
- `category_filled`: 13 rows now sit in a category called `Unknown`.
- The two original columns are untouched: 20 and 13 empty cells.

**Should we fill the missing discounts with 0?** Look at what it does.

```python
d = df['calculated_discount']
print(d.mean().round(2))                # 49.57
print(d.fillna(0).mean().round(2))      # 48.97
```

- The average discount drops from 49.57% to 48.97%.
- Those 21 discounts are missing because a **price** is missing. Not because the discount was zero.
- Fill with 0 only when the business says: empty means zero.

**Drop, fill, or leave?** Decide first, then read the answer.

| The empty cell | What to do |
|---|---|
| No category, and we are counting sales | **Fill** with `'Unknown'`: the sale is real |
| No rating, and the report is about ratings | **Drop** the row, with `subset`: there is nothing to report |
| No price, and we are adding up revenue | **Leave it** and ask the source. Never invent a price |
| No rating, and a model needs a number in every row | **Fill** with the mean of the column |

Check yourself: what does `df.dropna()` do, with nothing in the brackets?

It removes every row that has at least one empty cell. The whole row, not only the cell. On our table that was 56 rows. Use `subset` to look at chosen columns only.

**Why the business needs this:** two analysts with the same data can report two different averages, only because one dropped and one filled. The choice belongs in the report.

**Block recap.** Find: `isna().sum()`. Remove rows: `dropna(subset=[...])`. Fill: `fillna(value)`. Every choice changes the answer, so say which one you made.

## 2. Reshaping: `pd.melt`

### `pd.melt`: from wide to long

*The reporting team: one chart with both prices of every product. The chart tool wants one price per row.*

This table is **wide**: one row per item, and one **column for each price**.

```python
s = pd.DataFrame({'item': ['Pen', 'Bag'],
                  'mrp': [100, 500],
                  'sale': [80, 350]})
print(s)
#   item  mrp  sale
# 0  Pen  100    80
# 1  Bag  500   350
```

- Two prices of the Pen sit side by side, in two columns.
- Like a marksheet: one row per student, one column per subject. Easy for a person to read.

**Why change it?** Ask this table a simple question: the average of each kind of price.

```python
print(s['mrp'].mean())    # 300.0   one line for this column
print(s['sale'].mean())   # 215.0   and one more for this one
```

- It works. But we typed **one line for each price column**. Twelve month columns would need twelve lines.
- The kind of price (`mrp`, `sale`) is hidden in the **column names**. A `groupby` can only group by **values in a column**, not by column names.

**The idea of melt:** move the column names into the table, as values. Then "which price" is a column, and one groupby answers for every kind.

A **long** table has one row per **price**: the item, which price it is, the amount. `pd.melt` turns wide into long. It **stacks** the price columns under each other.

| The part | What it means |
|---|---|
| `pd.melt(s,` | the wide table |
| `id_vars=['item']` | the column that stays: it says whose price it is |
| `value_vars=['mrp', 'sale']` | the columns to stack |

```python
long = pd.melt(s, id_vars=['item'],
               value_vars=['mrp', 'sale'])
print(long)
#   item variable  value
# 0  Pen      mrp    100
# 1  Bag      mrp    500
# 2  Pen     sale     80
# 3  Bag     sale    350
```

- 2 items × 2 prices = **4 rows**. Each price now has a row of its own.
- `variable` holds the old column name. `value` holds the number.
- The `mrp` column (100, 500) became rows 0 and 1. The `sale` column (80, 350) sits under it, as rows 2 and 3.

**Better names** for the two new columns: `var_name` and `value_name`.

```python
long = pd.melt(s, id_vars=['item'],
               value_vars=['mrp', 'sale'],
               var_name='price_type', value_name='price')
print(long)
#   item price_type  price
# 0  Pen        mrp    100
# 1  Bag        mrp    500
# 2  Pen       sale     80
# 3  Bag       sale    350
```

- The same table, with names that say what the columns hold.

**What do we gain?** "Which price" is now a **column**. So it can be a groupby key.

```python
print(long.groupby('price_type')['price'].mean())
# price_type
# mrp     300.0
# sale    215.0
# Name: price, dtype: float64
```

- One line compares the two kinds of price: 300 on average at mrp, 215 on sale.
- Charts work the same way: one column for the number, one column that says what it is. That is next class.

**Is long always better? No.** Each shape is good at different things.

| | Wide (before melt) | Long (after melt) |
|---|---|---|
| A person reads it | **Easy**: both prices of a product side by side | Harder: one product is spread over many rows |
| One answer per kind of price | One line for each column | **One groupby** for all kinds |
| A new kind of price arrives | A new column, so the code changes | **New rows**, the same code |
| mrp minus sale, per product | **One line**: two columns, subtract | Hard: the two numbers are in different rows |
| Size | **Small**: 2 rows | 4 rows, and each item name repeats |
| A chart of both prices | Awkward | **Ready** (next class) |

Keep the table **wide** to read it and to do arithmetic between columns. Make it **long** to group and to plot. `pivot_table` takes it back to wide.

Check yourself: only the column to keep is named, so every other column is stacked.

```python
x = pd.DataFrame({'item': ['Pen', 'Bag', 'Cap'],
                  'mrp': [100, 500, 300],
                  'sale': [80, 350, 250],
                  'online': [75, 340, 240]})
y = pd.melt(x, id_vars=['item'])
print(y.shape)                          # (9, 3)
```

3 items × 3 price columns = 9 rows. The columns are `item`, `variable`, `value`: 3 columns, however many were stacked.

| | item | variable | value |
|---|---|---|---|
| 0 | Pen | mrp | 100 |
| 1 | Bag | mrp | 500 |
| 2 | Cap | mrp | 300 |
| 3 | Pen | sale | 80 |
| 4 | Bag | sale | 350 |
| 5 | Cap | sale | 250 |
| 6 | Pen | online | 75 |
| 7 | Bag | online | 340 |
| 8 | Cap | online | 240 |

**Why the business needs this:** data arrives wide because people type it that way: one column per month, per price, per test. Tools that group and plot want it long.

### Melt the two prices of our table

*The reporting team: both prices of every order in one column, so one chart can show them.*

`df` has two price columns: `actual_price` and `discounted_price`. We stack them. We keep two columns as they are: the product id and the category.

```python
m = pd.melt(df, id_vars=['product_id', 'category'],
            value_vars=['actual_price', 'discounted_price'],
            var_name='price_type', value_name='price')
print(m.shape)
# (3474, 4)
print(m.iloc[[0, 1737]])
#       product_id               category        price_type   price
# 0     B07JW9H4J1  Computers&Accessories      actual_price  1099.0
# 1737  B07JW9H4J1  Computers&Accessories  discounted_price   399.0
```

- 1,737 × 2 prices = **3,474 rows**, and 4 columns.
- Row 0 and row 1737 are the **same order**: once with its actual price (₹1,099), once with its discounted price (₹399).

**Use it**: the average of each kind of price, in one line.

```python
print(m.groupby('price_type')['price'].mean().round(0))
# price_type
# actual_price        4962.0
# discounted_price    2765.0
# Name: price, dtype: float64
```

- Average actual price: about ₹4,962. Average discounted price: about ₹2,765.
- `mean` left the empty prices out, as always.

**Why the business needs this:** the long table is what a chart needs to draw two bars per category, one per kind of price. We draw it next class.

### Extra: readings taken every hour

**Extra.** One more use of `pd.melt`, from another business. Nothing after it depends on it.

*A quality manager at a medicine factory: show me how the temperature of each drug changes through the day.*

A lab notes the temperature and pressure of each drug **every hour**. The person typing adds **one new column per hour**. Easy to type, hard to analyse: the time is hidden in the column names.

```python
lab = pd.DataFrame({
    'drug': ['A', 'A', 'B', 'B'],
    'reading': ['Temperature', 'Pressure',
                'Temperature', 'Pressure'],
    '1:30': [23, 12, 17, 22],
    '2:30': [22, 13, 18, 22],
    '3:30': [21, 11, 17, 23]})
print(lab)
#   drug      reading  1:30  2:30  3:30
# 0    A  Temperature    23    22    21
# 1    A     Pressure    12    13    11
# 2    B  Temperature    17    18    17
# 3    B     Pressure    22    22    23
```

- 4 rows. Three time columns today; tomorrow there may be twelve.

We keep `drug` and `reading`. With no `value_vars`, **every other column** is stacked.

```python
d = pd.melt(lab, id_vars=['drug', 'reading'],
            var_name='time', value_name='value')
print(d.shape)
# (12, 4)
print(d)
#    drug      reading  time  value
# 0     A  Temperature  1:30     23
# 1     A     Pressure  1:30     12
# 2     B  Temperature  1:30     17
# 3     B     Pressure  1:30     22
# 4     A  Temperature  2:30     22
# 5     A     Pressure  2:30     13
# 6     B  Temperature  2:30     18
# 7     B     Pressure  2:30     22
# 8     A  Temperature  3:30     21
# 9     A     Pressure  3:30     11
# 10    B  Temperature  3:30     17
# 11    B     Pressure  3:30     23
```

- 4 × 3 = **12 rows**, all shown here. The time is now a normal column.
- To look at only the top of a long table, use `d.head(4)`: `head(n)` shows the first `n` rows. It does not change the table.
- Now "average temperature per drug" or "readings after 2:30" is one line of Pandas.

**Why the business needs this:** sensor logs, monthly sales sheets, attendance registers: all arrive with one column per time. Melt is the first step before any analysis.

**Block recap.** `pd.melt`: wide to long, the price columns become rows: `id_vars` stay, `value_vars` are stacked. The way back, `pivot_table`, is [homework](#homework-2-pivot_table-a-summary-as-a-grid).

## 3. `pd.cut`

### `pd.cut`: from numbers to bands

*The marketing team: customers shop by budget. Put every product in a price band: Low, Medium, High.*

A small table first: five items and their prices. We want a **new column** with the band of each item.

**The way we know: a function with `if` and `elif`, run on the price column with `.apply`.**

```python
items = pd.DataFrame({
    'item': ['Pen', 'Bag', 'Lamp', 'Shoes', 'Phone'],
    'price': [200, 500, 800, 1500, 3000]})

def label(price):
    if price <= 500:
        return 'Low'
    elif price <= 2000:
        return 'Medium'
    else:
        return 'High'

items['band'] = items['price'].apply(label)    # a new column
print(items)
#     item  price    band
# 0    Pen    200     Low
# 1    Bag    500     Low
# 2   Lamp    800  Medium
# 3  Shoes   1500  Medium
# 4  Phone   3000    High
print(label(np.nan))    # and an empty price?
# High
```

- The table has a new column, `band`: one label per row.
- The last line is the function alone, on an empty price.
- But every new band is one more `elif`. Change a limit, rewrite the function.
- **And an empty price gets the label High.** Every test with NaN is False, so it falls to `else`. A wrong label, with no warning.

**The tool: `pd.cut`.** Give it the edges and the names. No function.

| The part | What it means |
|---|---|
| `pd.cut(items['price'],` | the column to label |
| `bins=edges` | 4 edges make 3 bands |
| `labels=names` | one name per band |

```python
edges = [0, 500, 2000, 5000]         # the cut points
names = ['Low', 'Medium', 'High']    # band names
items['band_cut'] = pd.cut(items['price'],    # a new column
                           bins=edges, labels=names)
print(items)
#     item  price    band band_cut
# 0    Pen    200     Low      Low
# 1    Bag    500     Low      Low
# 2   Lamp    800  Medium   Medium
# 3  Shoes   1500  Medium   Medium
# 4  Phone   3000    High     High
```

- 500 sits exactly on an edge. It is **Low.** Each band **includes its right edge**: Low means "more than 0, up to 500".
- The new column `band_cut` says the same as `band`, row by row. No function was written.
- A new band is one more edge and one more name.

| Band | Starts just after | Goes up to, and includes |
|---|---|---|
| Low | 0 | 500 |
| Medium | 500 | 2000 |
| High | 2000 | 5000 |

**Outside the edges?** Three special values: 0, 6000, and an empty price.

```python
odd = pd.Series([0, 500, 6000, np.nan])
print(pd.cut(odd, bins=[0, 500, 2000, 5000],
             labels=['Low', 'Medium', 'High']).tolist())
# [nan, 'Low', nan, nan]
```

- **Only 500 gets a label.** 0 is not "more than 0". 6000 is above the last edge. Both get NaN.
- The empty price stays empty. That is the honest answer: no price, no band.

Check yourself:

```python
x = pd.Series([100, 150, 250])
print(pd.cut(x, bins=[0, 100, 200],
             labels=['A', 'B']).tolist())
# ['A', 'B', nan]
```

100 is on the right edge of band A, and the right edge belongs to the band. 150 is in B. 250 is above the last edge (200), so it gets no label.

**Why the business needs this:** "Under ₹500", "₹500 to ₹2,000": the budget filters on a shopping app are bands like these (an example). One line makes them, and one line changes them.

### Price bands for our products

*The marketing team: how much of what we sell is Low, Medium, High and Very High priced?*

First the range. The edges must cover it.

```python
print(df['actual_price'].min(), df['actual_price'].max())
# 39.0 139900.0
```

- The cheapest product costs ₹39. The costliest, ₹1,39,900.

So let the edges run from the smallest price to the largest: 39 to 139900.

```python
bins = [39, 5000, 20000, 50000, 139900]
labels = ['Low', 'Medium', 'High', 'Very High']
df['price_range'] = pd.cut(df['actual_price'],
                           bins=bins, labels=labels)
print(df['price_range'].value_counts())
# price_range
# Low          1374
# Medium        250
# High           83
# Very High      20
# Name: count, dtype: int64
print(df['price_range'].isna().sum())
# 10
```

- 8 prices are empty. But **10** rows have no band, **not 8**.
- Two products cost exactly ₹39, the first edge.
- The first band is "more than 39". So the two cheapest products in the store got no band.

**The fix**: start the first edge **below** the smallest value.

```python
bins = [0, 5000, 20000, 50000, 140000]
df['price_range'] = pd.cut(df['actual_price'],
                           bins=bins, labels=labels)
print(df['price_range'].value_counts())
# price_range
# Low          1376
# Medium        250
# High           83
# Very High      20
# Name: count, dtype: int64
print(df['price_range'].isna().sum())
# 8
```

- Low is now 1,376: the two ₹39 products are in.
- Only the 8 rows with no price have no band. That is right.
- Another fix: `include_lowest=True` lets the first band include its left edge.
- About four of every five rows are priced ₹5,000 or less.

**Your turn**: the same tool on the ratings.

```python
stars = pd.cut(df['rating'], bins=[0, 2, 3.5, 4.5, 5],
               labels=['Poor', 'Average',
                       'Good', 'Excellent'])
print(stars.value_counts())
# rating
# Good         1618
# Average        68
# Excellent      30
# Poor            1
# Name: count, dtype: int64
```

- Good (above 3.5, up to 4.5): 1,618 rows. Excellent: only 30. Poor: 1.
- Almost everything is "Good". The rating alone does not separate products well.

Check yourself: with `bins=[0, 10, 20, 30]`, which band gets the value **exactly 10**?

The band from 0 to 10. Each band includes its right edge and not its left edge. So 10 closes the first band; the second band starts just after 10.

**Why the business needs this:** one wrong edge silently dropped the two cheapest products. The check that caught it was one line: count the empty cells after the cut.

**Block recap.** `pd.cut(column, bins=edges, labels=names)`. Each band includes its right edge. A value outside the edges, or an empty one, gets NaN: always count the NaN after a cut.

## 4. Text: `.str.contains`

### `.str.contains`: search inside text

*The quality team: customers search for "durable". Which products say it in their description?*

Four small descriptions. One is empty.

**The way we know: Python's `in`, run on every value with `.apply`.**

```python
d = pd.Series(['Durable steel bottle', 'Soft cotton towel',
               'durable nylon bag', np.nan])

def has_word(text):
    return 'durable' in text

print(d.apply(has_word))
# TypeError: argument of type 'float' is not iterable
```

- **An error.** The empty cell is NaN, and NaN is a float. Python cannot search inside a float.
- One empty description stops the whole column.

**The tool: `.str.contains`.** In Class 6 `.str` cut text: `.str[:-2]`. It also searches.

| The part | What it means |
|---|---|
| `d.str` | the text tools, for every value |
| `.contains('durable')` | does this text have these letters in it? True or False |

```python
print(d.str.contains('durable'))
# 0    False
# 1    False
# 2     True
# 3      NaN
# dtype: object
```

- Row 0 says "Durable steel bottle", and the answer is **False.** Capital D. The search is exact about capitals unless you say otherwise.
- The empty cell gives NaN. No error.

Two switches fix both problems.

| The part | What it means |
|---|---|
| `case=False` | ignore capitals: Durable and durable both match |
| `na=False` | an empty cell counts as False |

```python
mask = d.str.contains('durable', case=False, na=False)
print(mask)
# 0     True
# 1    False
# 2     True
# 3    False
# dtype: bool
print(d[mask])
# 0    Durable steel bottle
# 2       durable nylon bag
# dtype: object
```

- A clean True/False mask. No NaN in it.
- Use it like any mask: `d[mask]` keeps the two durable products.

Check yourself:

```python
s = pd.Series(['cat', 'dog', np.nan])
print(s.str.contains('a').tolist())
# [True, False, nan]
```

`cat` has an a. `dog` does not. The empty cell has no text to search, so the answer stays empty. With `na=False` it would be False. (Careful: `'np.nan'` inside quotes is plain text, and that text does have an a.)

**Why the business needs this:** search boxes, complaint filters, "show me every product that mentions warranty": all of them are a text search over a column.

### Search the product descriptions

*The marketing team: how often does "durable" appear in our descriptions? I want those products in the "built to last" campaign.*

`about_product` is the description of each product. We search it twice: exact capitals, then any capitals.

```python
about = df['about_product']
print(about.str.contains('durable').sum())
# 185

df['contains_durable'] = about.str.contains(
    'durable', case=False, na=False)
print(df['contains_durable'].sum())
# 384
```

- 185 with a small d only. **384** when capitals are ignored: more than double.
- An exact search would have missed 199 rows.
- The mask is saved as a new column, `contains_durable`. True counts as 1, so `.sum()` counts the matches.

**A search finds letters, not meaning.** A safety team asks: which products mention **lead**, the metal?

```python
lead = about.str.contains('lead', case=False, na=False)
print(lead.sum(), df.loc[lead, 'product_id'].nunique())
# 18 12
```

- 18 rows, 12 different products. Twelve products with lead in them?

**Read the matches before you report the number.**

| What the description says | Products |
|---|---|
| "All **Lead**ing Brands", "industry-**lead**ing Bluetooth" | 4 |
| "the global **lead**er", "a **lead**er in" | 3 |
| "Type C Cable/**Lead**": a charging lead | 2 |
| "**Lead** a better life", "it will **lead** to water leakage" | 2 |
| "remove new age contaminants like **lead**,mercury & arsenic" | 1: the only one about the metal, and it removes it |

**Why the business needs this:** one careless search would have put a phone, a mouse and a steam iron on a "contains lead" list. The tool is fast; checking the matches is the analyst's job.

**Block recap.** `column.str.contains(word, case=False, na=False)` gives a mask. It matches letters anywhere in the text, so open a few matches before trusting the count.

### Extra: pull a piece out of a link

**Extra.** One more way to work with text. Nothing after it depends on it.

*The web analytics team: every product link carries a number after `qid=`. Put it in a column of its own.*

A link is text. `split` (Python, from the strings class) cuts text at a marker and gives back a list of pieces.

```python
link = 'shop.in/p/B07?qid=1672909124&s=electronics'

parts = link.split('qid=')
print(parts)
# ['shop.in/p/B07?', '1672909124&s=electronics']
print(parts[1].split('&'))
# ['1672909124', 's=electronics']
print(parts[1].split('&')[0])
# 1672909124
```

- Cut at `qid=`: two pieces. Piece 1 starts with the number.
- Cut that piece at `&`: the first part is the number alone.
- Two cuts: take what comes after `qid=`, then what comes before the next `&`.

**On every link**: put the two cuts in a function, and run it with `.apply` (last class).

```python
def extract_qid(link):
    after = link.split('qid=')[1]
    return after.split('&')[0]

df['product_qid'] = df['product_link'].apply(extract_qid)
print(df['product_qid'].head(3))
# 0    1672909124
# 1    1672895755
# 2    1672902996
# Name: product_qid, dtype: object
```

- A new column with the number from each link.
- It is still **text** (`object`): it came out of a string.
- All 1,737 links have `qid=`. A link without it would stop the function with an IndexError: real code checks first with an `if`.

**Why the business needs this:** ids, campaign names and search terms often hide inside links. Pulling them into a column is the first step before counting them.

## 5. Dates

### Dates: from text to real dates

*The operations team: on which day of the week do most orders come?*

Every order has a time. Look at how it is stored.

```python
print(df['order_timestamp'].head(2))
# 0    2023-01-01 00:00:00.000000000
# 1    2023-01-01 00:00:00.000000000
# Name: order_timestamp, dtype: object
print(df['order_timestamp'].str[:4].head(2))
# 0    2023
# 1    2023
# Name: order_timestamp, dtype: object
```

- `dtype: object`: the dates are **text**. To Pandas they are just characters.
- **The way we know: slice the text.** The first 4 characters give the year, `2023`. Still text.
- But "which day of the week was 1 January 2023?" is not written anywhere in the text. No slice can find it.

**The tool: `pd.to_datetime`.** It reads text as real dates. Three dates first.

| The part | What it means |
|---|---|
| `pd.to_datetime(d)` | read each text as a date |
| `datetime64` | the dtype of real dates |

```python
d = pd.Series(['2023-01-01', '2023-02-14', '2023-12-25'])
d = pd.to_datetime(d)
print(d)
# 0   2023-01-01
# 1   2023-02-14
# 2   2023-12-25
# dtype: datetime64[ns]
```

- They look the same. The dtype changed: `datetime64`.
- Now Pandas knows the calendar.

**`.dt` opens the date tools**, the way `.str` opens the text tools.

```python
print(d.dt.month.tolist())
# [1, 2, 12]
print(d.dt.day_name().tolist())
# ['Sunday', 'Tuesday', 'Monday']
print(d.max() - d.min())
# 358 days 00:00:00
```

- Month numbers: 1, 2, 12. Day names: Sunday, Tuesday, Monday. So 14 February 2023 was a Tuesday.
- Real dates can be subtracted: 358 days from the first to the last.

| You write | You get | For 14 February 2023 |
|---|---|---|
| `.dt.year` | the year, a number | 2023 |
| `.dt.month` | the month, 1 to 12 | 2 |
| `.dt.day` | the day of the month | 14 |
| `.dt.day_name()` | the day of the week, a word | Tuesday |
| `.dt.month_name()` | the month, a word | February |

Check yourself:

```python
x = pd.to_datetime(pd.Series(['2024-03-15']))
print(x.dt.month[0], x.dt.day[0])       # 3 15
```

The text is year-month-day. `.dt.month` is 3 (March, as a number) and `.dt.day` is 15.

**Why the business needs this:** sales by weekday, by month, by festival week: none of it is possible while the date is text.

### Which day brings the most orders?

*The operations team: I plan delivery staff by weekday. Which day is the busiest?*

Three lines: make the column real dates, then add a day name and a month number.

```python
df['order_timestamp'] = pd.to_datetime(df['order_timestamp'])

df['day_name'] = df['order_timestamp'].dt.day_name()
df['month'] = df['order_timestamp'].dt.month
print(df['day_name'].value_counts())
# day_name
# Sunday       256
# Monday       255
# Saturday     250
# Friday       249
# Tuesday      245
# Wednesday    242
# Thursday     240
# Name: count, dtype: int64
```

- Sunday: 256 rows. Thursday: 240, the fewest.
- The days are close to each other. This is practice data: its dates are spread evenly over 2023.
- In a real store the gap is larger: weekends and sale days stand out.

**A check before we report it.** `df` has 1,737 rows, but the store took 1,465 orders: the merge repeated some (last class). The question was about **orders**. So count on `orders` itself.

```python
when = pd.to_datetime(orders['order_timestamp'])
print(len(df), len(orders))
# 1737 1465
print(when.dt.day_name().value_counts().head(3))
# order_timestamp
# Sunday       213
# Wednesday    212
# Monday       208
# Name: count, dtype: int64
```

- Sunday is still first: 213 of the 1,465 orders. The other days have 208 to 212.
- The same winner, with smaller numbers. **Count orders on the orders table.**
- Count the rows of a merged table only when a row is the thing you mean.

Check yourself: `df['when']` holds real dates. Which line gives the **day of the week as a word**, like Sunday?

`df['when'].dt.day_name()`. `.dt.day` gives the day of the month as a number (1 to 31). `.dt.month_name()` gives January, February. `.str` is for text, and a real date is not text.

**Why the business needs this:** staff rosters, delivery slots and sale calendars are planned by weekday and month (an example: a store adds riders on its busiest day). The date column is where that plan starts.

**Block recap.** `pd.to_datetime(column)` turns text into real dates. Then `.dt.year`, `.dt.month`, `.dt.day`, `.dt.day_name()` pull out the parts, ready for `value_counts` or `groupby`.

### Extra: dates the way a report wants them

**Extra.** Date formats and week numbers. Nothing after it depends on it.

*The sales head: in my slides, write "January 2023". Not "2023-01-01 00:00:00".*

`.dt.strftime(pattern)` writes a date as text, in the pattern you give.

| Code | Meaning | For 14 February 2023 |
|---|---|---|
| `%d` | day, two digits | 14 |
| `%m` | month, as a number | 02 |
| `%b` | month, short name | Feb |
| `%B` | month, full name | February |
| `%Y` | year, four digits | 2023 |
| `%y` | year, two digits | 23 |

```python
print(d.dt.strftime('%d %b %Y').tolist())
# ['01 Jan 2023', '14 Feb 2023', '25 Dec 2023']
print(d.dt.strftime('%d/%m/%y').tolist())
# ['01/01/23', '14/02/23', '25/12/23']
```

- Same three dates, two styles.
- The result is **text** again. Good for a label. Not for date maths.

**On our table**: a month label for each order.

```python
df['month_year'] = df['order_timestamp'].dt.strftime('%B %Y')
print(df['month_year'].unique()[:3])
# ['January 2023' 'February 2023' 'March 2023']
```

- Each row now has a month label a manager can read.
- `.unique()` (Class 6) shows the different labels: the first three here.

**Week numbers**: `.dt.isocalendar().week`. Careful with the first days of a year.

```python
print(d.dt.isocalendar().week.tolist())
# [52, 7, 52]
```

- 1 January 2023 is the first day of the year, and it is in **week 52.** In this calendar a week starts on Monday. 1 January 2023 was a Sunday, so it closes the last week of 2022.
- 14 February is in week 7.

**Why the business needs this:** the numbers are for the analysis; the labels are for the people who read it. A date in the reader's format saves a question in the meeting.

## 6. Saving: `to_csv`

### `to_csv`: save the clean table

*The analytics team: send the clean table to the pricing team. They should not redo our work.*

`read_csv` brings a file into Pandas. `to_csv` writes a table out to a file. One switch matters: `index=False`. See it on the small table `t` from section 1.

```python
t.to_csv('t.csv')
print(pd.read_csv('t.csv').columns.tolist())
# ['Unnamed: 0', 'item', 'rating', 'city']

t.to_csv('t.csv', index=False)
print(pd.read_csv('t.csv').columns.tolist())
# ['item', 'rating', 'city']
```

- `t` has 3 columns. **4** come back from the first file. Without `index=False` the row labels 0, 1, 2, 3 are saved too, as a column with no name.
- With `index=False` only the real columns are saved.

**Our table.**

| The part | What it means |
|---|---|
| `'clean_amazon_data.csv'` | the name of the new file |
| `index=False` | do not save the row labels |

```python
df.to_csv('clean_amazon_data.csv', index=False)

check = pd.read_csv('clean_amazon_data.csv')
print(len(check))
# 1737
print(check['order_timestamp'].dtype)
# object
```

- All 1,737 rows are in the file. In Colab it appears in the Files panel on the left: download it from there.
- A CSV holds plain text. The dates came back as `object`: after reading the file, run `pd.to_datetime` again.

**Why the business needs this:** cleaning is done once and shared. The next analyst starts from the clean file, not from the two raw ones.

## Extra: `.apply` on groups, your own function for each group

This part is optional. On the class page it opens from the button at the bottom of the Path.

*The pricing team: in rupees, not percent: how much does a customer save on average in each category?*

When no ready summary fits, write a function that takes **one group** (a small table) and gives back one answer.

| The part | What it means |
|---|---|
| `def avg_price_diff(group):` | `group` is the small table of one category |
| `group['actual_price'].mean()` | an average inside that group |
| `df.groupby('category')[[...]]` | select the two price columns first |
| `prices.apply(avg_price_diff)` | run the function once per group |

```python
def avg_price_diff(group):
    avg_actual = group['actual_price'].mean()
    avg_discounted = group['discounted_price'].mean()
    return avg_actual - avg_discounted

prices = df.groupby('category')[['actual_price',
                                 'discounted_price']]
print(prices.apply(avg_price_diff).round(0))
# category
# Car&Motorbike            1661.0
# Computers&Accessories     741.0
# Electronics              4144.0
# Health&PersonalCare      1001.0
# Home&Kitchen             1858.0
# HomeImprovement           462.0
# MusicalInstruments        709.0
# OfficeProducts             66.0
# Toys&Games                  0.0
# dtype: float64
```

**What we calculate, in plain words:** for one category, the average price on the label, minus the average price the customer pays. The gap is the **rupees saved** on an average row.

| Category | Average price on the label | Average price paid | The gap: rupees saved |
|---|---|---|---|
| Electronics | ₹9,695 | ₹5,551 | ₹4,144 |
| Home&Kitchen | ₹4,188 | ₹2,330 | ₹1,858 |
| Computers&Accessories | ₹1,427 | ₹686 | ₹741 |
| OfficeProducts | ₹367 | ₹302 | ₹66 |

**What it tells us about the data:**

- A percent hides the size of the money. Computers&Accessories has the deepest discount in percent (55.4%), but the customer keeps only about ₹741.
- In Electronics the prices are high, so even a smaller percent is about ₹4,144 in the customer's pocket.
- So the pricing team now knows where the discount money goes: mostly to Electronics.

**Why the business needs this:** "how much money do customers save here?" is a different question from "what percent off?". A custom function per group answers exactly the question asked.

A third thing you can do after a groupby: run your own function per group, with `.apply`.

## Homework: study these two parts on your own

These two parts were **not taught in class**. Read them, run each block in Colab, and answer the "Check yourself" questions. The code for Homework 1 is in [`code/07_homework_fill.py`](code/07_homework_fill.py); Homework 2 is the last part of [`code/03_melt_pivot.py`](code/03_melt_pivot.py). On the class page they are the steps after the Recap. Run them after the class cells: they use `df`, `long` and `m`.

### Homework 1: fill with the mean, the median or the mode?

*The data team: two products have no rating count, and 13 have no category. Which value do we write in?*

In class we filled the empty ratings with the **mean**. The mean is not always a good guess. Two more choices: the **median** for numbers, the **mode** for text.

**The median: the middle value.** Sort the values. Take the one in the middle. Half the values are below it, half above.

```python
p = pd.Series([100, 120, 110, 130, 5000, np.nan])
print(p.mean())
# 1092.0
print(p.median())    # the middle value
# 120.0
```

- The mean is **1092**. No price is anywhere near 1092. One huge value pulled it up.
- The median is **120**: sorted, the values are 100, 110, 120, 130, 5000, and 120 is in the middle.
- Like `mean()`, `median()` leaves the empty cell out.

| | 1st | 2nd | 3rd | 4th | 5th |
|---|---|---|---|---|---|
| the five prices, sorted | 100 | 110 | **120** (the median) | 130 | 5000 (drags the mean to 1092) |

**Fill the empty cell both ways** and look at the last value.

```python
print(p.fillna(p.mean()).tolist())      # fill with the mean
# [100.0, 120.0, 110.0, 130.0, 5000.0, 1092.0]
print(p.fillna(p.median()).tolist())    # fill with the median
# [100.0, 120.0, 110.0, 130.0, 5000.0, 120.0]
```

- Filled with the mean, the missing price becomes 1092: a price no product has.
- Filled with the median it becomes 120: it looks like the others.
- **The rule:** when a few values are very large or very small, fill with the **median**.

**On our table.** `rating_count` says how many people rated a product. Two cells are empty.

```python
rc = df['rating_count']
print(rc.isna().sum())
# 2
print(rc.mean().round(0), rc.median())
# 19282.0 6537.0
print((rc > rc.mean()).sum(), len(rc))    # rows above the mean
# 418 1737
```

- Mean: 19,282. Median: 6,537. Three times apart.
- A few products have lakhs of ratings (the largest has 4,26,973). They pull the mean up.
- Only 418 of the 1,737 rows are above the mean. So the mean is **not** a typical product. The median is.

So we fill `rating_count` with the median. We keep the result in a new name, and do not change `df`.

```python
rc_filled = rc.fillna(rc.median())    # fill with the median
print(rc_filled.isna().sum())
# 0

print(df['rating'].mean().round(2), df['rating'].median())
# 4.11 4.1
```

- No empty cell is left in `rc_filled`.
- The last line is the `rating` column: mean 4.11, median 4.1. Almost the same, because ratings stay between 1 and 5: no huge values. That is why the mean was fine for the ratings in class.

**The mode: the most common value.** Text has no mean and no median. It has a most common value.

| The part | What it means |
|---|---|
| `c.mode()` | the most common value. A Series: two values can tie |
| `[0]` | the first value of that Series |
| `c.fillna(...)` | write it into the empty cells |

```python
c = pd.Series(['Pune', 'Goa', np.nan, 'Goa'])
print(c.mode())       # the most common value
# 0    Goa
# dtype: object
print(c.mode()[0])    # take the word out
# Goa
print(c.fillna(c.mode()[0]).tolist())
# ['Pune', 'Goa', 'Goa', 'Goa']
```

- `mode()` gives a Series with one row: Goa. `[0]` takes the word out of it.
- The empty city is now Goa, the city seen most often.

**On our table:** the 13 rows with no category.

```python
top = df['category'].mode()[0]    # the most common category
print(top)
# Computers&Accessories

filled = df['category'].fillna(top)
print(filled.value_counts().head(2))
# category
# Computers&Accessories    660
# Electronics              595
# Name: count, dtype: int64
```

- **660** = 647 + 13. All 13 rows were put into Computers&Accessories.
- **Is that a good idea? Here, no.** We have just said that 13 products are computer accessories. We do not know that.
- Every count and every average of that category has moved, on a guess. In class we wrote `Unknown`: honest, and visible in a report.
- The mode is fine when one value is almost the whole column and a wrong guess costs little. For example, a `country` column that says India in 98 rows out of 100.

**Which fill, when?**

| The column | Fill with |
|---|---|
| Numbers that stay close together (ratings from 1 to 5) | the **mean**. The median is almost the same |
| Numbers with a few huge values (prices, rating counts, salaries) | the **median** |
| Text or a category, and one value is clearly the most common | the **mode** |
| Text or a category, and a wrong guess would mislead | a word such as **Unknown** |
| Many cells are empty, or nobody knows why | **nothing**. Leave them, or drop those rows for that one question |

Check yourself: a small company has nine people who earn about ₹30,000 a month, and the owner earns ₹20,00,000. One salary is empty. Which fill gives a typical salary: the mean, zero, the median, or the largest salary?

The median. The owner's salary pulls the mean far above what anyone else earns. The middle value stays near ₹30,000.

Check yourself: what does this print?

```python
s = pd.Series([1, 2, 2, np.nan, 9])
print(s.fillna(s.median()).tolist())
# [1.0, 2.0, 2.0, 2.0, 9.0]
```

The four filled values, sorted, are 1, 2, 2, 9. With an even count the median is the average of the two middle values: (2 + 2) / 2 = 2. The mean would be 3.5.

**Why the business needs this:** a filled value is a guess that every later average will include. The mean, the median and the mode are three different guesses. Pick the one that looks like a real row.

### Homework 2: `pivot_table`, a summary as a grid

*The sales head: orders of each city, Saturday against Sunday, in one small grid.*

A `groupby` gives one answer per group, in a list. A **pivot table** gives the answers as a **grid**: one key down the side, another key across the top.

```python
w2 = pd.DataFrame({
    'city': ['Goa', 'Pune', 'Goa', 'Pune', 'Goa', 'Pune'],
    'day': ['Sat', 'Sat', 'Sun', 'Sun', 'Sat', 'Sun'],
    'orders': [5, 10, 15, 30, 10, 20]})
print(w2)
#    city  day  orders
# 0   Goa  Sat       5
# 1  Pune  Sat      10
# 2   Goa  Sun      15
# 3  Pune  Sun      30
# 4   Goa  Sat      10
# 5  Pune  Sun      20
```

- Six rows. Two cities, two days.

| The part | What it means |
|---|---|
| `index='city'` | the rows of the grid |
| `columns='day'` | the columns of the grid |
| `values='orders'` | the numbers to combine |
| `aggfunc='sum'` | how to combine them: sum, mean, count |

```python
grid = w2.pivot_table(index='city', columns='day',
                      values='orders', aggfunc='sum')
print(grid)
# day   Sat  Sun
# city
# Goa    15   15
# Pune   10   50
```

- Pune, Sun: **50.** Every row with Pune and Sun lands in one cell, and `sum` adds them: 30 + 20.
- Goa, Sat: 5 + 10 = 15.

**No `aggfunc`?** Then it takes the **mean**.

```python
print(w2.pivot_table(index='city', columns='day',
                     values='orders'))
# day    Sat   Sun
# city
# Goa    7.5  15.0
# Pune  10.0  25.0
```

- Pune, Sun: (30 + 20) / 2 = 25.0. Always say which summary you want.

**It is the reverse of melt.** Our `long` price table, back to wide:

```python
wide = long.pivot_table(index='item', columns='price_type',
                        values='price')
print(wide)
# price_type    mrp   sale
# item
# Bag         500.0  350.0
# Pen         100.0   80.0
```

- One row per item, one column per kind of price: the wide table again.
- `melt`: columns become rows. `pivot_table`: rows become columns.

Check yourself: same table `w2`. What is in the cell Goa, Sat?

```python
print(w2.pivot_table(index='city', columns='day',
                     values='orders',
                     aggfunc='count'))
# day   Sat  Sun
# city
# Goa     2    1
# Pune    1    2
```

2. `count` says how many rows landed in the cell: Goa has two Saturday rows (5 and 10). Their sum is 15 and their mean is 7.5, but we asked for the count.

**Why the business needs this:** a manager reads a grid faster than a list: cities down the side, days across the top. Every monthly report in a company looks like this.

### Homework 2, on our table: a price grid for the pricing team

*The pricing team: for each category: the average actual price and the average discounted price, side by side.*

We have the long table `m`: one row per price. The grid we want:

- **rows**: the categories.
- **columns**: the two kinds of price.
- **cells**: the average price.

```python
pt = pd.pivot_table(m, index='category',
                    columns='price_type',
                    values='price', aggfunc='mean')
print(pt.round(0))
# price_type             actual_price  discounted_price
# category
# Car&Motorbike                4000.0            2339.0
# Computers&Accessories        1427.0             686.0
# Electronics                  9695.0            5551.0
# Health&PersonalCare          1900.0             899.0
# Home&Kitchen                 4188.0            2330.0
# HomeImprovement               799.0             337.0
# MusicalInstruments           1347.0             638.0
# OfficeProducts                367.0             302.0
# Toys&Games                    150.0             150.0
```

- Electronics has the highest average actual price: about ₹9,695 before the discount, ₹5,551 after.
- OfficeProducts: ₹367 and ₹302. Small prices, small discounts.
- Read only the four large categories. The other five have 1 or 2 rows each.
- `pd.pivot_table(m, ...)` and `m.pivot_table(...)` are the same thing, written two ways.
- The result is a **DataFrame**, with the categories as its labels: `pt.loc['Electronics']` works.

Check yourself: what is the role of `values` in `df.pivot_table()`?

It names the column whose numbers are combined in the cells. `index` gives the rows, `columns` gives the columns, `aggfunc` says how to combine. `values` says **what** to combine.

**Why the business needs this:** the pricing team now sees in one grid where discounts cost the most money: in Electronics the average price drops by about ₹4,144.

**In one line.** `pivot_table`: long to wide, with a summary in each cell: `index`, `columns`, `values`, `aggfunc`. It is the reverse of `pd.melt`.

## Recap

- A groupby on one column gives a **Series**; on a list of columns, or with several functions, a **DataFrame**. The groups are the labels.
- Empty cells: find with `isna().sum()`, remove rows with `dropna`, fill with `fillna`. Each choice changes the answer.
- `pd.melt` makes a wide table long, so one groupby or one chart can use every kind of price.
- `pd.cut` turns numbers into bands. Count the NaN after it.
- `.str.contains` searches text; `pd.to_datetime` and `.dt` open up dates.
- `to_csv(name, index=False)` saves the result.

**Homework, two parts to study on your own:** [fill with the mean, the median or the mode?](#homework-1-fill-with-the-mean-the-median-or-the-mode) and [`pivot_table`](#homework-2-pivot_table-a-summary-as-a-grid).

## Which tool answered each question?

| Who asked | The question | The tool |
|---|---|---|
| The data team | Where are the empty cells in our table, and how many? | `isna()` and `.sum()` |
| The customer experience team | A ratings report, with no empty rating in it | `dropna` |
| Category managers | 13 rows have no category. Keep them, and mark them | `fillna` |
| The reporting team | Both prices in one column, ready for a chart | `pd.melt` |
| The pricing team | For each category: the average actual price and discounted price, side by side | `pivot_table` (homework) |
| The marketing team | Put every product in a price band: Low, Medium, High, Very High | `pd.cut` |
| The quality team | Which products say "durable" in their description? | `.str.contains` |
| The operations team | On which day of the week do most orders come? | `pd.to_datetime` and `.dt` |
| The analytics team | Save the clean table, to share it | `to_csv` |

## The business questions, answered

| The question | Our answer |
|---|---|
| Where are the empty cells? | Six columns have them: rating 20, category 13, discounted price 13, actual price 8, rating count 2, and 21 in the discount we calculated. |
| A ratings report with no empty rating | `dropna(subset=['rating'])`: 1,717 rows. A plain `dropna()` would have removed 56. |
| The 13 rows with no category | Kept, in a category called Unknown, in a new column. |
| Both prices in one column | A long table of 3,474 rows: each order once per kind of price. |
| Average prices per category, side by side | **Homework.** A grid from `pivot_table`. Electronics: about ₹9,695 before the discount, ₹5,551 after. |
| Price bands | Low 1,376, Medium 250, High 83, Very High 20. Eight rows have no price, so no band. |
| Products that say "durable" | 384, when capitals are ignored. Only 185 with an exact search. |
| The busiest day | Sunday, by a hair: 213 of the 1,465 orders. The days are almost equal in this practice data. |
| The clean table, saved | `clean_amazon_data.csv`, 1,737 rows, without the row labels. |

**Next class:** we stop reading tables and start drawing them. Charts: counts, spreads, and two columns against each other.
