# Class 6 · Food Delivery Data Exploration and Analysis 5

The sixth class of Data Foundations: Pandas, from the start. We build a Series and a DataFrame by hand, open the real Zomato file, pick rows with `iloc` and `loc`, clean columns and build new ones, and start counting values.

We are the data team of a food delivery app. Until now we had 10 restaurants in NumPy arrays. Today we open the whole city's file in Pandas. Every tool today answers a question the business asks:

| Who asks | The question | The tool |
|---|---|---|
| The analyst | Names, votes and ratings in one table | a Series, a DataFrame |
| The manager | Open the whole city's file and take a first look | `read_csv`, `head`, `tail` |
| The support team | Find a restaurant: by its position, or by its name | `iloc`, `loc`, `set_index` |
| The data team | I changed the table. Did the change stick? | `inplace` |
| The manager | What is in each column? What is a typical restaurant? | `info`, `describe` |
| Marketing | The average rating and the average cost for two, city-wide | cleaning columns: `rename`, `.str`, `pd.to_numeric` |
| The product team | A "Top rated" flag on every listing | a True / False column |
| The expansion team | Which areas have the most listings? | `unique`, `value_counts` |

The answers are collected at the end, in [The business questions, answered](#the-business-questions-answered).

**By the end of this class you can:**

- Build a Series and a DataFrame, and say what they add to a NumPy array.
- Load a CSV file and take a first look with `head`, `tail`, `info` and `describe`.
- Pick rows by position with `iloc` and by label with `loc`, and say why a change did or did not stick.
- Rename columns, clean text columns into numbers, and build new columns.
- Count the different values in a column with `unique`, `nunique` and `value_counts`.

## How to use this folder

| File | What it is |
|---|---|
| [`index.html`](index.html) | The interactive class page. **Step by step** shows a little at a time (press → or Next). **Show everything** gives the whole class on one page. |
| [`code/`](code/) | Every example from the class as a runnable file, in order. |
| [`PRACTICE.md`](PRACTICE.md) | 22 practice questions on new business data, from warm-up to a Challenge band, each with an explained answer. |
| [`Data-Foundations-Class-06-Food-Delivery-Data-Exploration-5.ipynb`](Data-Foundations-Class-06-Food-Delivery-Data-Exploration-5.ipynb) | The same examples as one notebook. Upload it to [Google Colab](https://colab.research.google.com/) and run the cells, nothing to install. |

Run the code in Google Colab. Files `02` to `05` in `code/` need the Zomato file: the download lines are at the top of each file, and in section 2 below.

---

## Before we start: a short recap

- **Joining arrays (last class).** `np.concatenate` glues arrays together into one bigger array. You say where the second one goes: `axis=0` is **below** (more rows), `axis=1` is **beside** (more columns). Pandas uses the same `axis` today.

```python
mon = np.array([10, 20])
tue = np.array([30, 40])
print(np.concatenate((mon, tue)))          # 1. end to end
# [10 20 30 40]

a = np.array([[1, 2],
              [3, 4]])
c = np.array([[7, 8]])
b = np.array([[5],
              [6]])
print(np.concatenate((a, c), axis=0))      # 2. below: a new row
# [[1 2]
#  [3 4]
#  [7 8]]
print(np.concatenate((a, b), axis=1))      # 3. beside: a new column
# [[1 2 5]
#  [3 4 6]]
```

  It is useful when data arrives in pieces: each day's orders as a separate array (glue them end to end), new restaurants that join (rows below), a ratings column from another team (a column beside). The sides that touch must match: below needs the same number of columns, beside the same number of rows.
- **Why Pandas: one type only.** A NumPy array holds one type. Put a restaurant's name in it and the votes turn into text: `775` becomes `'775'`, and the maths stops.
- **Why Pandas: no names.** In NumPy nothing has a name. You must remember that the votes are "column 1".
- **What Pandas adds on top of NumPy:** names for columns and labels for rows, a different type for each column, missing values, and reading files such as CSV. The maths is not faster than NumPy: each column **is** a NumPy array inside.
- **The name.** From **panel data**, an economics term for tables that follow the same people or firms over time, and a play on **"Python data analysis"**. Wes McKinney began it in 2008 at AQR Capital, a finance firm ([Wikipedia](https://en.wikipedia.org/wiki/Pandas_(software)); [his own account](https://opensource.posit.co/resources/videos/2024-04-25_why-he-created-pandas-the-future-of-data-systems-wes-mckinney-the-data-scientist-show-086/)). Not the animal.

## 1. Series and DataFrame

Every example starts with these two lines:

```python
import numpy as np
import pandas as pd
```

### Why Pandas? One row of real data breaks NumPy

*The analyst: one restaurant, three facts: its name, its votes, its rating. Keep them together.*

```python
row = np.array(['Jalsa', 775, 4.1])
print(row)
# ['Jalsa' '775' '4.1']
print(row.dtype)
# <U32
```

- **One type only.** With a name in the array, everything becomes text (`<U32`). No average, no sum.
- **No names.** Which one is the votes? You must remember "position 1".

Today's road: a NumPy array you know, then one labelled column (a **Series**), then a whole table (a **DataFrame**).

**Why the business needs this:** a restaurant is a name, numbers and text together. A tool that keeps only one type cannot hold a business table.

### A Series: one column with labels

*A restaurant owner: how many votes does Jalsa have? I do not know its position.*

A **Series** is a NumPy array with a **label on every value**.

```python
votes = np.array([775, 787, 918])
names = ['Jalsa', 'Spice Elephant', 'San Churro Cafe']

votes_s = pd.Series(votes, index=names, name='votes')
print(votes_s)
# Jalsa              775
# Spice Elephant     787
# San Churro Cafe    918
# Name: votes, dtype: int64
print(votes_s['Jalsa'])     # 775
print(votes_s.max())        # 918
```

- A Series has three parts: the **index** (the labels on the left), the **values** (a NumPy array inside) and a **name**.
- We ask by label and get the value next to it: `votes_s['Jalsa']` is 775.
- Under the values you see the name (`votes`) and the type (`int64`), as in NumPy. NumPy maths still works: the largest is 918.

**Why the business needs this:** people ask by name, "how is Jalsa doing?", not by position. Labels let the code read like the question.

### Two Series side by side make a DataFrame

*The manager: votes in one list and ratings in another is no use. One sheet, please.*

`pd.concat` joins, like `np.concatenate`, with the same `axis`: `axis=1` is **beside**.

```python
ratings_s = pd.Series([4.1, 4.1, 3.8], index=names, name='rating')

sheet = pd.concat([votes_s, ratings_s], axis=1)
print(sheet)
#                  votes  rating
# Jalsa              775     4.1
# Spice Elephant     787     4.1
# San Churro Cafe    918     3.8
print(sheet.shape)          # (3, 2)
```

- A table with two named columns: a **DataFrame**. One labelled column is a Series; several of them, side by side, are a DataFrame.
- Pandas matched the rows **by label**: Jalsa with Jalsa. Not by position.
- The votes stayed whole numbers and the ratings stayed decimals: **a type per column**. In NumPy the votes became `775.`

**Why the business needs this:** every fact about a restaurant sits in one row, and each fact keeps its own type. That is the manager's sheet.

### A DataFrame from a dictionary

*The manager: five restaurants: name, votes, rating and cost for two, typed in quickly.*

The usual way to type a small table is a **dictionary**. Each **key** is a column name; each **list** is that column.

```python
small = pd.DataFrame({
    'name': ['Jalsa', 'Spice Elephant', 'San Churro Cafe',
             'Addhuri Udupi Bhojana', 'Grand Village'],
    'votes': [775, 787, 918, 88, 166],
    'rating': [4.1, 4.1, 3.8, 3.7, 3.8],
    'cost': [800, 800, 800, 300, 600]})
print(small)
#                     name  votes  rating  cost
# 0                  Jalsa    775     4.1   800
# 1         Spice Elephant    787     4.1   800
# 2        San Churro Cafe    918     3.8   800
# 3  Addhuri Udupi Bhojana     88     3.7   300
# 4          Grand Village    166     3.8   600
```

- 5 rows, one per restaurant, and 4 named columns.
- We gave no labels, so Pandas numbered the rows itself: the index is `0` to `4`.
- Text, whole numbers and decimals in one table: something NumPy could not do.

**Why the business needs this:** this is the sheet the manager asked for, in code. Every later question (filter, sort, average) starts from a DataFrame.

### One column of a DataFrame is a Series

*The manager: the average votes of these five places.*

`small['votes']`: the column name inside square brackets takes that one column out.

```python
print(small.shape)              # (5, 4)
print(small['votes'])
# 0    775
# 1    787
# 2    918
# 3     88
# 4    166
# Name: votes, dtype: int64
print(small['votes'].mean())    # 546.8
```

- `small.shape` is `(5, 4)`: rows first, then columns, as in NumPy.
- One column is a **Series**: the same index 0 to 4, and its name is the column name.
- So the maths you know works on it: the average is 546.8.

**Why the business needs this:** `small['votes'].mean()` reads like the question itself. No "column 1" to remember.

**Block recap.** A **Series** is one labelled column. A **DataFrame** is a table of them, each with its own type. Ask by name: `s['Jalsa']`, `small['votes']`.

## 2. The real file

### The real file: every Zomato listing in Bangalore

*The manager: five rows are a toy. Open the whole city.*

Real data comes in files. In Colab, this cell downloads our file and unpacks it. Lines that start with `!` are commands for Colab, not Python.

```python
url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
url += "assets/000/100/375/original/zomato_dataset.zip"
!wget -q $url
!unzip -o -q zomato_dataset.zip
```

It leaves `zomato_dataset.csv` in Colab (about 485 MB). A **CSV** is a table saved as text: one line per row, commas between the columns. `pd.read_csv` reads it into a DataFrame. (For Excel files there is `pd.read_excel`.)

```python
df = pd.read_csv('zomato_dataset.csv')
print(df.shape)       # (23193, 17)
```

**23,193 rows**, one per restaurant listing, and **17 columns**. Rows first, as in NumPy. Our 10 practice restaurants were the first 10 rows of this file.

**Why the business needs this:** one line loads the whole city. From here every question runs on real data, not on a sample of 10.

### A first look: `head` and `tail`

*The manager: show me what is in the file. Not all 23,193 rows.*

- `df.head()` shows the first 5 rows; `df.head(3)` the first 3. `df.tail()` shows the last rows.
- In Colab, a table on the **last line of a cell** is drawn as a neat table, without `print`. `df.head(3)` there shows all 17 columns, and you scroll sideways.
- In these notes we pick a few columns first, so the output fits on the page.

```python
print(df[['name', 'rate', 'votes']].head(3))
#               name   rate  votes
# 0            Jalsa  4.1/5    775
# 1   Spice Elephant  4.1/5    787
# 2  San Churro Cafe  3.8/5    918
print(df[['name', 'location', 'approx_cost(for two people)']].head(3))
#               name      location approx_cost(for two people)
# 0            Jalsa  Banashankari                     '800.0'
# 1   Spice Elephant  Banashankari                     '800.0'
# 2  San Churro Cafe  Banashankari                     '800.0'
print(df[['name', 'rate', 'votes']].tail(2))
#                                                     name    rate  votes
# 23191                                            Bhagini  2.5 /5     81
# 23192  Chime - Sheraton Grand Bengaluru Whitefield Ho...  4.3 /5    236
```

- The columns we will use: `name`, `rate`, `votes`, `location`, `approx_cost(for two people)`.
- Look closely: `rate` is `4.1/5` and the cost is `'800.0'`, with quote marks. **Text, not numbers.** We clean both today.
- Counting starts at 0, so the last of 23,193 rows has the index **23192**. `tail` is a quick check that the file loaded to the end.

**Why the business needs this:** on a big file, printing everything is slow and unreadable. Five rows are enough to see the columns and spot dirty values.

### The same ideas, in NumPy and in Pandas

*The analyst: I spent five classes on NumPy. How much of it carries over?* Most of it. Each row is an idea you already know.

| The idea | NumPy (you know this) | Pandas |
|---|---|---|
| Make it | `np.array([...])` | `pd.Series([...])`, `pd.DataFrame({...})`, `pd.read_csv('file.csv')` |
| Size | `a.shape` | `df.shape`: `(23193, 17)` |
| By position | `a[0]`, `a[1:4]` | `df.iloc[0]`, `df.iloc[1:4]` |
| By name | not possible: no names | `df['votes']`, `df.loc['Jalsa']` |
| Filter with a mask | `a[a > 500]` | `df[df['votes'] > 500]` |
| Aggregate | `a.mean()`, `a.max()` | `df['votes'].mean()`, `df['votes'].max()` |

Two new words: **`iloc`** = by **position** (i for integer), like NumPy. **`loc`** = by **label**, the names NumPy never had. Section 3 is about them.

The table, run on the first five votes (NumPy) and on the real file (Pandas):

```python
a = np.array([775, 787, 918, 88, 166])    # the first five votes

print(a[1:4])                             # [787 918  88]
print(df[['name', 'votes']].iloc[1:4])
#                     name  votes
# 1         Spice Elephant    787
# 2        San Churro Cafe    918
# 3  Addhuri Udupi Bhojana     88

print(a[a > 500])                         # [775 787 918]
print(df[df['votes'] > 500].shape)        # (6654, 17)

print(a.mean(), a.max())                  # 546.8 918
print(df['votes'].mean().round(2), df['votes'].max())
# 601.07 16832
```

The mask works the same way: `df['votes'] > 500` makes True / False by column name, and `df[mask]` keeps the rows where it is True. **6,654 listings** have more than 500 votes.

**Why the business needs this:** nothing learned so far is wasted. Pandas is NumPy with names, so the same questions get shorter and clearer.

## 3. Rows: `iloc` and `loc`

We go back to the small table first, then try each tool on the real file.

### `iloc`: rows by position

*The support team: a customer complains about "the first restaurant in your list". Pull up that row.*

`.iloc[...]` picks rows by **position**, exactly like NumPy: counting starts at 0, and a slice leaves out its end.

```python
print(small.iloc[0])
# name      Jalsa
# votes       775
# rating      4.1
# cost        800
# Name: 0, dtype: object
print(small.iloc[1:4])
#                     name  votes  rating  cost
# 1         Spice Elephant    787     4.1   800
# 2        San Churro Cafe    918     3.8   800
# 3  Addhuri Udupi Bhojana     88     3.7   300
```

- `iloc[0]`: **one row**. It comes out as a Series, standing up: the column names became its labels.
- `iloc[1:4]`: rows 1, 2, 3. The end is left out, as in NumPy. Several rows stay a DataFrame.
- `df.iloc[0:1]`, a slice, keeps one row as a DataFrame.

The same on the real file, with a step: every third listing, for a quick sample.

```python
print(df[['name', 'votes']].iloc[1:9:3])
#              name  votes
# 1  Spice Elephant    787
# 4   Grand Village    166
# 7  Penthouse Cafe    324
```

**Why the business needs this:** "the first", "the last five", "every third": questions about **order** are answered by position.

### `set_index`: make the names the row labels

*The support team: nobody says "restaurant number 3". We look restaurants up by name.*

Right now the row labels are 0, 1, 2, ... `set_index('name')` makes the **name column the index**.

```python
small_named = small.set_index('name')
print(small_named)
#                        votes  rating  cost
# name
# Jalsa                    775     4.1   800
# Spice Elephant           787     4.1   800
# San Churro Cafe          918     3.8   800
# Addhuri Udupi Bhojana     88     3.7   300
# Grand Village            166     3.8   600
print(small_named.shape)    # (5, 3)
print(small.shape)          # (5, 4)
```

- `small_named` has **3** columns. `name` is no longer a column: it moved to the left and became the row labels.
- `small` itself did not change: `set_index` gave back a **new** table. Remember this for the `inplace` step.

**Why the business needs this:** with names as labels, a lookup reads like the request: "show me Jalsa".

### `loc`: rows by label

*The support team: the owner of Jalsa is on the phone. Show me Jalsa's row.*

`.loc[...]` picks rows by the **label you see in the index**. A list of labels picks several.

```python
print(small_named.loc['Jalsa'])
# votes     775.0
# rating      4.1
# cost      800.0
# Name: Jalsa, dtype: float64
print(small_named.loc[['Jalsa', 'Grand Village']])
#                votes  rating  cost
# name
# Jalsa            775     4.1   800
# Grand Village    166     3.8   600
```

- `loc['Jalsa']`: one row, as a Series. 775 shows as `775.0` because this row holds only numbers, and a Series has one type.
- A **list** of labels gives those rows, as a DataFrame. The outer brackets belong to `loc`; the inner ones are the list.

On the real file:

```python
df_explicit = df.set_index('name')
print(df_explicit.loc['Jalsa'].shape)     # (11, 16)
print(df_explicit.loc['Jalsa'][['location', 'listed_in(type)']])
#            location listed_in(type)
# name
# Jalsa  Banashankari          Buffet
# Jalsa  Banashankari        Delivery
# Jalsa  Banashankari        Dine-out
# Jalsa  Banashankari          Buffet
# Jalsa  Banashankari        Delivery
# Jalsa  Banashankari        Dine-out
# Jalsa  Marathahalli        Delivery
# Jalsa  Banashankari          Buffet
# Jalsa  Banashankari        Delivery
# Jalsa  Banashankari        Dine-out
# Jalsa  Marathahalli        Delivery
```

- **11 rows.** Labels may repeat, and `loc` returns every match. (16 columns, because `name` is now the index.)
- Why 11? The file has one row per **listing**: the same Jalsa appears under Buffet, Delivery and Dine-out, and it has a second outlet in Marathahalli.
- So "one row = one restaurant" is **not** true in this file. Keep that in mind before counting anything.

**Why the business needs this:** a name is how the business talks. And the surprise matters: counting rows would count Jalsa 11 times.

### Position or label? `iloc` never changes

*A new analyst: after we made the names the labels, does "the first row" still work?*

```python
print(small_named.iloc[0]['votes'])    # 775.0
print(small_named.loc[0])
# KeyError: 0
```

- `iloc[0]` works: the first row is still the first row, whatever its label.
- `loc[0]` fails with a **KeyError**: there is no row **labelled** 0 any more. The labels are names.

Every row has two addresses. Its position never changes: that is `iloc`. Its label is whatever we set: that is `loc`.

| | `iloc` | `loc` |
|---|---|---|
| Finds a row by | its **position**: 0, 1, 2, ... | its **label** in the index |
| After `set_index('name')` | works as before | needs a name: `loc['Jalsa']` |
| Think of | seat number in a hall | the name on the ticket |

Check yourself: a DataFrame `menu` has the dish names as its index: Dosa, Idli, Vada, in that order. The Vada row is `menu.loc['Vada']` by label, or `menu.iloc[2]` by position (the third row is position 2; there is no position 3).

**Why the business needs this:** mixing the two up is the most common Pandas mistake, in code and in interviews. Position: `iloc`. Label: `loc`.

### `reset_index` and `inplace`: did my change stick?

*The data team: I put the names back as a normal column. Why does my table look the same as before?*

- `reset_index()` undoes `set_index`: the labels go back to 0, 1, 2, ... and `name` is a column again.
- But most Pandas methods **give back a new table** and leave the old one alone.

```python
small_named.reset_index()
print(small_named.shape)                 # (5, 3)

small_named.reset_index(inplace=True)
print(small_named.shape)                 # (5, 4)
```

- The first line made a new table and nobody kept it. `small_named` is untouched: still `(5, 3)`.
- `inplace=True` changes the table **itself**: now it is `(5, 4)`, with `name` as a column again.

**Three ways to write a change. Two stick, one is lost:**

| You write | What happens |
|---|---|
| `t = t.reset_index()` | The new table is kept under the same name. The usual way. |
| `t.reset_index(inplace=True)` | `t` itself changes. The line gives back nothing, so do not write `t = ` in front of it. |
| `t.reset_index()` | On its own: a new table is made and nobody keeps it. **The change is lost.** |

`reset_index(drop=True)` throws the old labels away instead of making them a column:

```python
by_name = small.set_index('name')
print(by_name.reset_index(drop=True))
#    votes  rating  cost
# 0    775     4.1   800
# 1    787     4.1   800
# 2    918     3.8   800
# 3     88     3.7   300
# 4    166     3.8   600
```

Check yourself:

```python
t = pd.DataFrame({'dish': ['Dosa', 'Idli'],
                  'price': [80, 40]})
t.set_index('dish')
print(t.shape)        # (2, 2)
```

`t.set_index('dish')` made a new table, and the line did not keep it. `t` still has both columns. To keep the change: `t = t.set_index('dish')`, or add `inplace=True`.

**Why the business needs this:** a cleaning step that silently did not happen gives wrong numbers later, with no error. Always check: did I keep the result?

**Block recap.** `iloc`: by position, like NumPy. `loc`: by label. `set_index` chooses the labels. A change sticks only if you **assign it back** or use `inplace=True`.

## 4. Columns

All of this section runs on the real file, `df`.

### `info()`: what is in each column?

*The manager: before any average: which of the 17 columns are numbers?*

`df.info()` lists every column: its name, how many values are filled in, and its type.

```python
df.info()
# <class 'pandas.core.frame.DataFrame'>
# RangeIndex: 23193 entries, 0 to 23192
# Data columns (total 17 columns):
#  #   Column                       Non-Null Count  Dtype
# ---  ------                       --------------  -----
#  0   url                          23193 non-null  object
#  1   address                      23193 non-null  object
#  2   name                         23193 non-null  object
#  3   online_order                 23193 non-null  object
#  4   book_table                   23193 non-null  object
#  5   rate                         23193 non-null  object
#  6   votes                        23193 non-null  int64
#  7   phone                        23193 non-null  object
#  8   location                     23193 non-null  object
#  9   rest_type                    23193 non-null  object
#  10  dish_liked                   23193 non-null  object
#  11  cuisines                     23193 non-null  object
#  12  approx_cost(for two people)  23193 non-null  object
#  13  reviews_list                 23193 non-null  object
#  14  menu_item                    23193 non-null  object
#  15  listed_in(type)              23193 non-null  object
#  16  listed_in(city)              23193 non-null  object
# dtypes: int64(1), object(16)
# memory usage: 3.0+ MB
```

- **Only `votes`** is a number (`int64`). The other 16 say `object`, which here means **text**.
- So the rating (`rate`) and the cost are text. No average is possible yet.
- **Non-Null Count** is 23,193 everywhere: no empty cells in this file.
- In Colab, text columns show as `object`. Newer versions of Pandas show `str`. Same meaning.

**Why the business needs this:** one command tells you which columns are ready for maths and which need cleaning first. Run it on every new file.

### `describe()`: a summary of the numbers

*The manager: how many votes does a typical restaurant get?*

`df.describe()` gives the count, average, spread, smallest, largest and the quarter marks of every **numeric** column.

```python
print(df.describe())
#               votes
# count  23193.000000
# mean     601.074462
# std     1114.854301
# min        0.000000
# 25%      101.000000
# 50%      221.000000
# 75%      586.000000
# max    16832.000000
```

- Only `votes` is here: it is the only numeric column. `rate` and the cost are text, so they are left out.
- **50%** is the middle value (the median): half of the listings have 221 votes or fewer.
- The average is 601, far above the middle. A few very popular places (the largest has 16,832 votes) pull the average up.

**Why the business needs this:** "a typical restaurant has about 220 votes", not 601. When the average and the middle are far apart, a few giants are in the data. And two columns the business cares about, the rating and the cost, are missing here: the next steps fix that.

### Taking columns out: one, or several

*Marketing: I need only the name and the rating, not all 17 columns.*

`df['rate']`: one name, one column. `df[['name', 'rate']]`: a **list** of names, several columns.

```python
print(df['rate'].head(3))
# 0    4.1/5
# 1    4.1/5
# 2    3.8/5
# Name: rate, dtype: object
print(df[['name', 'rate']].head(3))
#               name   rate
# 0            Jalsa  4.1/5
# 1   Spice Elephant  4.1/5
# 2  San Churro Cafe  3.8/5
```

- One name gives a **Series**. A list of names gives a **DataFrame**, even if the list has one name.
- The ratings look like `4.1/5`: text.
- A shortcut: `df.rate` (dot) is the same as `df['rate']`. It fails for names with spaces or brackets, like `approx_cost(for two people)`. **Square brackets always work.**

**Why the business needs this:** reports and models need a few columns, not all of them. Picking columns by name keeps the code readable.

### `rename`: names you can type

*The analyst: who wants to type `approx_cost(for two people)` twenty times?*

`df.rename(columns={old: new})` takes a dictionary: **old name : new name**. Columns you do not mention keep their names.

```python
df = df.rename(columns={
    'approx_cost(for two people)': 'cost_for_two',
    'votes': 'Total_Votes',
    'rate': 'Ratings'})
print(df[['name', 'Ratings', 'cost_for_two']].head(2))
#              name Ratings cost_for_two
# 0           Jalsa   4.1/5      '800.0'
# 1  Spice Elephant   4.1/5      '800.0'
```

- Three columns have clear names now. The data is unchanged: the cost still has its quote marks.
- `rename` gives back a new table, like `set_index`. The line starts with `df = ` to keep it.

**Why the business needs this:** short, clear names mean fewer typing mistakes, and code a teammate can read.

### A new column: the rating without `/5`

*Marketing: what is the average rating in the city? The ratings say "4.1/5".*

- For one Python string you know the slice: `'4.1/5'[:-2]` drops the last two characters and keeps `'4.1'`.
- `.str` does a string job on **every row** of a text column, with no loop.
- Assigning to a column name that does not exist yet **creates** the column.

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
- One bad value in 23,193 stops the whole conversion, as in Class 2.

`pd.to_numeric(column, errors='coerce')`: convert what you can; where you cannot, put **NaN** ("not a number": an empty cell).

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

**Why the business needs this:** real files always hold a few broken values. "Convert what you can, mark the rest as missing" keeps the analysis moving, and `NEW` restaurants rightly have no rating yet.

### Your turn: clean the cost for two

*The manager: and the average cost for two, in the whole city? In Class 2 we got ₹625 for 10 restaurants.*

The cost is text with quote marks inside: `'800.0'`. In Class 2 we used `np.char.strip`. On a Pandas column it is `.str.strip("'")`.

Three lines: strip the quote marks, convert to numbers, then make a new column with the cost for **one** person. Try it before you read on.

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
- `df['cost_for_two'] / 2`: maths on a whole column, element by element, as in NumPy. The result is saved as a new column.
- **The average cost for two is about ₹756** (the middle value is ₹600: see the summary at the end of this section).

**Why the business needs this:** with the cost as a number, the app can sort by price, filter "under ₹500" and show a cost per person. As text, none of that works.

### A True / False column: "Top rated"

*The product team: put a "Top rated" badge on every listing rated above 4.*

A comparison on a column gives True or False for every row: the **mask** you know from NumPy. Save it as a column.

```python
df['is_good'] = df['only_rating'] > 4
print(df[['name', 'only_rating', 'is_good']].head(3))
#               name  only_rating  is_good
# 0            Jalsa          4.1     True
# 1   Spice Elephant          4.1     True
# 2  San Churro Cafe          3.8    False
print(df['is_good'].sum())      # 8889
print(df.shape)                 # (23193, 20)
```

- True counts as 1 and False as 0, so the sum counts the True values.
- **8,889 listings** are rated above 4: about 38% of the file.
- For example, a "Rated 4.0+" filter or a "Top rated" badge on a food app is a column like this one behind the screen.

**Why the business needs this:** a yes / no column turns a rule into something the app can filter, count and show as a badge.

### `describe()` again, after cleaning

Earlier, `describe()` showed only the votes. Now the rating and the cost are numbers, so they are in the summary too.

```python
print(df.describe())
#         Total_Votes  cost_for_two   only_rating  cost_for_one
# count  23193.000000  23193.000000  23046.000000  23193.000000
# mean     601.074462    755.904368      3.904383    377.952184
# std     1114.854301    521.448320      0.426365    260.724160
# min        0.000000     40.000000      1.800000     20.000000
# 25%      101.000000    400.000000      3.800000    200.000000
# 50%      221.000000    600.000000      4.000000    300.000000
# 75%      586.000000   1000.000000      4.200000    500.000000
# max    16832.000000   6000.000000      4.900000   3000.000000
```

- `only_rating` has a count of 23,046: the 147 `NEW` listings are empty and are not counted.
- The middle cost for two is ₹600, below the average of about ₹756: a few costly places pull the average up, as with the votes.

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

**Block recap.** Look first (`info`, `describe`). Then, per column: take it out, rename it, clean the text (`.str`), convert (`pd.to_numeric`), and build new columns from it.

## 5. Counting values

**This last section is the start of the next topic. If the class does not reach it, it will be finished in the next class.**

### `unique` and `nunique`: which areas do we serve?

*The expansion team: in how many areas of Bangalore do we have listings? Which ones?*

- The `location` column has 23,193 values, but the same area repeats many times.
- `.unique()` gives each value **once**. `.nunique()` gives **how many** different values there are.

```python
print(df['location'].unique()[:4])
# ['Banashankari' 'Basavanagudi' 'Jayanagar' 'Kumaraswamy Layout']
print(df['location'].nunique())       # 88
```

- `unique()` gives a NumPy array of the different areas; we print the first 4 with a slice.
- **88 areas.** `describe()` could not tell us this: it only summarises numbers.

**Why the business needs this:** "where do we operate?" is a question about different values, not about rows.

### `value_counts`: how many listings in each area?

*The expansion team: where should the next delivery hub go? Show me the busiest areas.*

`.value_counts()` counts how many times each value appears, **largest first**. The result is a Series: the areas are its labels.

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

- Koramangala 5th Block has the most listings: 1,783. Then BTM, Indiranagar, HSR and Jayanagar.
- Remember Jalsa: these are **listings**, not restaurants. One restaurant can be counted several times. Removing the repeats is next class.

Check yourself:

```python
s = pd.Series(['BTM', 'HSR', 'BTM', 'BTM', 'HSR'])
print(s.value_counts()['BTM'], s.nunique())     # 3 2
```

`value_counts()` counts each value: BTM appears 3 times. `nunique()` counts the different values: BTM and HSR, 2.

**Why the business needs this:** where demand is concentrated decides where riders, hubs and offers go.

**Block recap.** `unique()`: the different values. `nunique()`: how many. `value_counts()`: how often each one appears, largest first.

## Recap

- A **Series** is one labelled column; a **DataFrame** is a table of them, with a type per column.
- `pd.read_csv` loads a file; `head`, `tail`, `info`, `describe` give the first look.
- `iloc`: rows by position. `loc`: rows by label. `set_index` chooses the labels.
- A change sticks only if you assign it back or use `inplace=True`.
- Columns: `df['col']`, `rename`, `.str` to clean text, `pd.to_numeric(..., errors='coerce')` to convert, and new columns by assignment.
- `unique`, `nunique`, `value_counts` count the different values.

## The business questions, answered

| The question | Our answer |
|---|---|
| Names, votes and ratings in one table | A DataFrame: each column keeps its own type. |
| How big is the city's file? | 23,193 listings, 17 columns. |
| Find Jalsa | `loc['Jalsa']` finds 11 rows: the file has one row per listing, not per restaurant. |
| A typical restaurant's votes | About 220 (the middle value). The average, 601, is pulled up by a few giants. |
| The average rating | 3.9, after cleaning `4.1/5` and setting 147 `NEW` listings aside. |
| The average cost for two | About ₹756 (middle value ₹600). |
| "Top rated" listings | 8,889 are rated above 4: about 38%. |
| The busiest areas | 88 areas; Koramangala 5th Block leads with 1,783 listings. |

**Next class:** rows and columns together with `iloc` and `loc`, changing values, the repeated listings (duplicates), and sorting.
