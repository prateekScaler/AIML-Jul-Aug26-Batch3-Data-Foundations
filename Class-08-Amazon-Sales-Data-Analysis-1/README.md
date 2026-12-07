# Class 8 · Amazon Sales Data Analysis 1

The eighth class of Data Foundations: a new case. The food delivery case is finished. From today we are the **data team of an online store**. The same Pandas, a new business.

The data comes in **two files**: one about **orders**, one about **products**. That is how real companies keep data: each kind of thing in its own table. Today we join the two tables, clean the prices, and ask questions **per category**.

By the end of the class we should be able to answer these:

| Who asks | The question |
|---|---|
| The analytics team | Orders are in one file, product details in another. Put them in one table |
| Category managers | Keep every order, even when a product detail is missing |
| The pricing team | Prices are text like `₹1,099`. Make them numbers |
| The pricing team | What discount does each product give, in percent? |
| Category managers | Which categories give the biggest discounts? |
| Category managers | How many products stand behind each average? |
| The customer experience team | Which categories are rated 4 or above on average? |

The tool for each question is in [Which tool answered each question?](#which-tool-answered-each-question). The answers are in [The business questions, answered](#the-business-questions-answered).

**By the end of this class you can:**

- Join two tables on a shared column with `pd.merge`, and choose the join: `inner`, `left`, `right` or `outer`.
- Check a key for repeats before a merge, and say why a merge can add rows.
- Run your own function with `.apply`: on every value of a column, on every row (`axis=1`), or on whole columns.
- Ask a question per group with `groupby`: `mean`, `sum`, `count`, or several with `.agg`.
- Keep only some groups, with a mask or with `.filter`, and run your own function per group.

## How to use this folder

| File | What it is |
|---|---|
| [`index.html`](index.html) | The interactive class page. **Step by step** shows a little at a time (press → or Next). **Show everything** gives the whole class on one page. |
| [`code/`](code/) | Every example from the class as a runnable file, in order. |
| [`PRACTICE.md`](PRACTICE.md) | 24 practice questions on new business data, from warm-up to a Challenge band, each with an explained answer. |
| [`Data-Foundations-Class-08-Amazon-Sales-Data-Analysis-1.ipynb`](Data-Foundations-Class-08-Amazon-Sales-Data-Analysis-1.ipynb) | The same examples as one notebook. Upload it to [Google Colab](https://colab.research.google.com/) and run the cells, nothing to install. |

Run the code in Google Colab. Every file in `code/` needs the two data files: the download lines are at the top of each file, and in section 1 below.

---

## Before we start: a short recap

Every example starts with this line:

```python
import pandas as pd
```

### A condition inside `loc` changes many rows

```python
t = pd.DataFrame({'item': ['Pen', 'Bag', 'Cap'],
                  'stock': [0, 12, 3]})
t['status'] = 'ok'
t.loc[t['stock'] < 5, 'status'] = 'low'
print(t)
#   item  stock status
# 0  Pen      0    low
# 1  Bag     12     ok
# 2  Cap      3    low
print((t['status'] == 'low').sum())     # 2
```

- Every row starts as `ok`.
- Then, **where** the stock is below 5, the status is **set** to `low`: Pen (0) and Cap (3). Two rows.

### `drop_duplicates`: you decide what "the same" means

```python
t = pd.DataFrame({'item': ['Pen', 'Bag', 'Pen', 'Pen'],
                  'city': ['Pune', 'Pune', 'Delhi', 'Pune']})
print(len(t.drop_duplicates()),
      len(t.drop_duplicates(subset=['item'])))
# 3 2
```

- Only the last row repeats an earlier row in **every** column (Pen, Pune): 3 rows are left.
- Looking only at `item`, every later Pen is a repeat: 2 rows are left, one Pen and one Bag.

### Summaries: `count`, `sum`, `mean`, and `.agg` for several at once

```python
t = pd.DataFrame({'item': ['Pen', 'Bag', 'Cap', 'Mug'],
                  'price': [100, 500, 300, None]})
print(t['price'].count(), t['price'].sum(), t['price'].mean())
# 3 900.0 300.0
```

- One price is missing. `count()` counts only the **filled** cells: 3.
- `mean()` adds the filled cells (900) and divides by **3**, not by 4. The empty cell is left out.

```python
t = pd.DataFrame({'item': ['Pen', 'Bag', 'Cap'],
                  'price': [100, 500, 300],
                  'sold': [5, 2, 9]})
nums = t[['price', 'sold']]
print(nums.agg(['sum', 'mean', 'max']))
#       price       sold
# sum   900.0  16.000000
# mean  300.0   5.333333
# max   500.0   9.000000
```

- `.agg([...])` takes a **list of function names**: one row per function, one column per column.

### `sort_values`: put the rows in order

```python
print(t.sort_values(by='price', ascending=False))
#   item  price  sold
# 1  Bag    500     2
# 2  Cap    300     9
# 0  Pen    100     5
```

- Without `ascending=False` the smallest comes first. Whole rows move, and each row keeps its label.

```python
t = pd.DataFrame({'item': ['Pen', 'Bag', 'Cap', 'Mug'],
                  'price': [300, 600, 300, 20],
                  'sold': [9, 2, 5, 7]})
top = t.sort_values(by=['price', 'sold'],
                    ascending=[False, False])
print(top)
#   item  price  sold
# 1  Bag    600     2
# 0  Pen    300     9
# 2  Cap    300     5
# 3  Mug     20     7
```

- Two columns: first by `price`. Pen and Cap tie at 300, so the second column, `sold`, decides.

## 1. The data: two files

### Two files

*The analytics team: here is last year's data. Orders in one file, the product catalogue in another.*

In Colab, this cell downloads the data and unpacks it into two CSV files. Lines that start with `!` are commands for Colab, not Python.

```python
url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
url += "assets/000/101/214/original/amazon_data4.zip"
!wget -q $url
!unzip -o -q amazon_data4.zip
```

| The part | What it means |
|---|---|
| `pd.read_csv('orders.csv')` | read the orders file into a table |
| `pd.read_csv('products.csv')` | read the product file into a second table |
| `.shape` | (rows, columns) of a table |

```python
import pandas as pd

orders = pd.read_csv('orders.csv')
products = pd.read_csv('products.csv')
print(orders.shape, products.shape)
# (1465, 7) (1465, 10)
```

- `orders`: 1,465 rows and 7 columns. `products`: 1,465 rows and 10 columns.
- Small files this time. The ideas today are new; the data stays easy to check.

A few columns of each:

```python
print(orders[['product_id', 'order_timestamp']].head(3))
#    product_id                order_timestamp
# 0  B07JW9H4J1  2023-01-01 00:00:00.000000000
# 1  B098NS6PVG  2023-01-01 05:58:01.967213114
# 2  B096MSW6CT  2023-01-01 11:56:03.934426229
print(products[['product_id', 'category',
                'actual_price', 'rating']].head(3))
#    product_id               category actual_price  rating
# 0  B07JW9H4J1  Computers&Accessories       ₹1,099     4.2
# 1  B098NS6PVG  Computers&Accessories         ₹349     4.0
# 2  B096MSW6CT  Computers&Accessories       ₹1,899     3.9
```

- `orders` says **what was ordered and when**. It has no price and no category.
- `products` says **what each product is**: its category, price and rating.
- **Both have `product_id`.** That shared column is how we will connect them.

**Why the business needs this:** an order alone cannot answer "which category sells with big discounts?". The answer needs facts from both files.

### A first look at the product file: `info()`

*The analytics team: before any number: is the catalogue clean?*

The first command on any new table: `info()`. It shows the type of each column and how many cells are filled.

```python
products.info()
# <class 'pandas.core.frame.DataFrame'>
# RangeIndex: 1465 entries, 0 to 1464
# Data columns (total 10 columns):
#  #   Column            Non-Null Count  Dtype
# ---  ------            --------------  -----
#  0   product_id        1465 non-null   object
#  1   product_name      1465 non-null   object
#  2   category          1455 non-null   object
#  3   discounted_price  1453 non-null   object
#  4   actual_price      1457 non-null   object
#  5   rating            1449 non-null   float64
#  6   rating_count      1463 non-null   float64
#  7   about_product     1465 non-null   object
#  8   img_link          1465 non-null   object
#  9   product_link      1465 non-null   object
# dtypes: float64(2), object(8)
# memory usage: 114.6+ KB
```

- The two prices, `actual_price` and `discounted_price`, are `object`: **text**, like `₹1,099`. We clean them today.
- `rating` and `rating_count` are already numbers.
- A few cells are empty: `category` has 1,455 filled out of 1,465, so 10 products have no category.

**AI moment.** Ask Gemini in Colab to look at the table with you. Then check what it says against `info()`.

> Here is the output of products.info() and products.head(). List 3 problems in this data that I should fix before analysing it.

**Why the business needs this:** five seconds with `info()` saves an hour: we now know which columns need cleaning and where data is missing.

## 2. Merging: `pd.merge`

### `pd.merge`: join two tables on a shared column

*The analytics team: for each order, show me the product's name.*

Two small tables first. `o`: three orders. `p`: three products. Look at the `product_id` column of each.

```python
o = pd.DataFrame({'product_id': ['P1', 'P2', 'P3'],
                  'qty': [2, 1, 5]})
p = pd.DataFrame({'product_id': ['P1', 'P2', 'P4'],
                  'name': ['Cable', 'Mouse', 'Lamp']})
```

- P1 and P2 are in both tables. P3 is only in the orders. P4 is only in the products.

**First idea:** `pd.concat` with `axis=1`, from last class. It puts the tables side by side.

```python
print(pd.concat([o, p], axis=1))
#   product_id  qty product_id   name
# 0         P1    2         P1  Cable
# 1         P2    1         P2  Mouse
# 2         P3    5         P4   Lamp
```

- Rows 0 and 1 look right, but only **by luck**: the ids happen to be in the same order.
- **Row 2 is wrong**: the order is for **P3**, and the name beside it is the Lamp, which is **P4**.
- `concat` joins **by position**: row 2 with row 2. It never looks at the id.
- **No error, no warning.** A wrong table that looks right: on 1,465 rows nobody would notice.

`pd.merge` matches rows **by the value in a shared column**, the **key**.

| The part | What it means |
|---|---|
| `pd.merge(o, p, ...)` | the left table, then the right table |
| `on='product_id'` | the key: the column both tables share |
| `how='inner'` | which rows to keep: only keys found in **both** |

```python
print(pd.merge(o, p, on='product_id', how='inner'))
#   product_id  qty   name
# 0         P1    2  Cable
# 1         P2    1  Mouse
```

- Two rows: P1 and P2. Each order now has its product name beside it.
- P3 (no product) and P4 (no order) are left out.

**Why the business needs this:** facts live in different tables. A merge brings the product's details to each order, matched by its id, never by luck of position.

### A left join: keep every row of the left table

*Category managers: do not lose an order just because its product is missing from the catalogue.*

`how='left'`: keep **every row of the left table** (`o`). Add the product details where the key is found.

```python
print(pd.merge(o, p, on='product_id', how='left'))
#   product_id  qty   name
# 0         P1    2  Cable
# 1         P2    1  Mouse
# 2         P3    5    NaN
```

- All 3 orders stay. P3 has no match, so its `name` is **NaN**: an empty cell.
- P4 is still left out: it is only in the right table.

**Why the business needs this:** an order is money already earned. If its product record is missing, we want to see that gap, not silently drop the order.

### Outer, right, and the four joins together

*The analytics team: show me everything: orders without a product, and products nobody ordered.*

`how='outer'` keeps every key from **either** table.

```python
print(pd.merge(o, p, on='product_id', how='outer'))
#   product_id  qty   name
# 0         P1  2.0  Cable
# 1         P2  1.0  Mouse
# 2         P3  5.0    NaN
# 3         P4  NaN   Lamp
```

- 4 rows: P1, P2, P3 and P4. Where a side has no match, its columns are NaN.
- `qty` now shows `2.0`: a column that holds NaN becomes a float column.

`how='right'` keeps every row of the **right** table (`p`).

```python
print(pd.merge(o, p, on='product_id', how='right'))
#   product_id  qty   name
# 0         P1  2.0  Cable
# 1         P2  1.0  Mouse
# 2         P4  NaN   Lamp
```

The four joins, side by side:

| `how=` | Which keys are kept | On our small tables |
|---|---|---|
| `'inner'` | only keys in **both** tables | P1, P2: 2 rows |
| `'left'` | **every** key of the left table | P1, P2, P3: 3 rows |
| `'right'` | **every** key of the right table | P1, P2, P4: 3 rows |
| `'outer'` | every key of **either** table | P1, P2, P3, P4: 4 rows |

A picture to keep in mind (the class page draws it): two circles of product ids that overlap. The left circle is `o` (P1, P2, P3). The right circle is `p` (P1, P2, P4). The overlap holds P1 and P2.

- `inner` keeps only the overlap.
- `left` keeps the whole left circle.
- `right` keeps the whole right circle.
- `outer` keeps both circles.

Check yourself:

```python
a = pd.DataFrame({'id': [1, 2, 3],
                  'x': ['a', 'b', 'c']})
b = pd.DataFrame({'id': [2, 3, 4],
                  'y': ['p', 'q', 'r']})
m = pd.merge(a, b, on='id', how='left')
print(len(m), m['y'].count())     # 3 2
```

- A left join keeps all 3 rows of `a`.
- Ids 2 and 3 find a match. Id 1 does not, so its `y` is NaN. `count()` skips the empty cell: 2.

**Why the business needs this:** choosing the join is choosing which rows you are willing to lose. Decide that before you merge.

**Block recap.** `pd.merge(left, right, on=key, how=...)` matches rows by a key. `inner`: both. `left` / `right`: all of one side. `outer`: everything. No match means NaN.

### Which join for our case? A left join

*Category managers: one table: every order, with its product's category, price and rating.*

Our left table is `orders`: we want **every order**. The right table, `products`, adds the details. So: `how='left'`.

| The part | What it means |
|---|---|
| `pd.merge(orders, products, ...)` | `orders` is the left table, `products` the right |
| `on='product_id'` | the key both files share |
| `how='left'` | keep every order |
| `df = ...` | keep the merged table |

```python
df = pd.merge(orders, products, on='product_id', how='left')
print(df.shape)
# (1737, 16)
print(df[['product_id', 'category', 'actual_price']].head(3))
#    product_id               category actual_price
# 0  B07JW9H4J1  Computers&Accessories       ₹1,099
# 1  B07JW9H4J1  Computers&Accessories       ₹1,099
# 2  B07JW9H4J1  Computers&Accessories       ₹1,099
```

- **16 columns**: 7 + 10, but the key `product_id` appears only once.
- Each order row now carries its category and price. This table, `df`, is what we analyse for the rest of the class.
- Look at the rows: **1,737**, not 1,465. The next step explains why.

If the key has a **different name** in each table, name both: `left_on` and `right_on`. The join type is still `how`.

```python
# if products called its key 'id'
pd.merge(orders, products,
         left_on='product_id', right_on='id',
         how='left')
```

- **No `how` in the line?** Then Pandas uses `how='inner'`. That is the default.
- Always write `how`. Then nobody has to guess which rows were dropped.

**Why the business needs this:** from now on one table answers the questions: which categories, at what price, with what rating.

### Why 1,737 rows? A key that repeats

*A careful analyst: we had 1,465 orders. Why does the merged table have 1,737 rows?*

A merge pairs each order row with **every** product row that has the **same key**. One pair is one row of the result.

| Order rows for P1 | Product rows for P1 | Rows after the merge |
|---|---|---|
| 1 | 1 | 1 × 1 = 1 |
| 2 (ordered twice) | 1 | 2 × 1 = 2: one row per order, fine |
| 1 | 2 (listed twice, by mistake) | 1 × 2 = 2: one order became two rows |
| 2 | 2 | 2 × 2 = 4 |

The last case in code: P1 is ordered twice **and** listed twice.

```python
o2 = pd.DataFrame({'product_id': ['P1', 'P1'],
                   'qty': [2, 3]})
p2 = pd.DataFrame({'product_id': ['P1', 'P1'],
                   'name': ['Cable', 'Cable 1m']})
print(pd.merge(o2, p2, on='product_id', how='left'))
#   product_id  qty      name
# 0         P1    2     Cable
# 1         P1    2  Cable 1m
# 2         P1    3     Cable
# 3         P1    3  Cable 1m
```

- **4 rows**: 2 × 2. Each of the 2 orders is paired with **both** product rows.
- We had 2 orders. The table now says 4.
- **The rule:** an id that appears **a** times on the left and **b** times on the right gives **a × b** rows.

Now our files. `duplicated()` is from last class: True for a value that repeats an earlier one.

```python
print(orders['product_id'].duplicated().sum())      # 114
print(products['product_id'].duplicated().sum())    # 114
```

- 114 rows of `orders` and 114 rows of `products` repeat an earlier `product_id`.
- So some ids are in **both** files more than once. Those are the ids that multiply.

How 1,465 becomes 1,737:

| A product id appears | How many ids | Rows after the merge |
|---|---|---|
| once in each file | 1,259 | 1 × 1 = 1 row each: 1,259 |
| twice in each file | 70 | 2 × 2 = 4 rows each: 280 |
| three times in each file | 22 | 3 × 3 = 9 rows each: 198 |
| **in all** | 1,351 ids | 1,259 + 280 + 198 = **1,737** |

- Look back at the first three rows of `df`: the same product three times. That is one of the repeated ids.
- We keep `df` as it is today. The habit to keep: **before a merge, check the key for repeats.**

**Why the business needs this:** a merge that quietly adds rows inflates every count and total after it. One line before the merge catches it.

## 3. `.apply`: run your own function

### `.apply` on a column: every value, one at a time

*Marketing: the review titles must be in capital letters for a banner.*

**Recall NumPy:** a function with `if` works on **one** number. `np.vectorize` ran it on **every element** of an array. **Pandas has this built in:** `.apply`. Same function, no wrapping.

```python
import numpy as np

def tag(r):
    if r >= 4:
        return 'good'
    return 'ok'

arr = np.array([4.5, 3.2, 4.0])
print(np.vectorize(tag)(arr))    # NumPy
# ['good' 'ok' 'good']

s = pd.Series([4.5, 3.2, 4.0])
print(s.apply(tag))              # Pandas
# 0    good
# 1      ok
# 2    good
# dtype: object
```

- The **same function**, the same answers. One value in, one value out, for every value.
- With an array we first wrapped the function: `np.vectorize(tag)`. With a Series we just ask: `s.apply(tag)`.
- The same warning holds: **convenient, not fast**. It is still one call per value.

So the plan: Pandas has many ready tools. When none fits, write a small Python function for **one value**, and let `.apply` run it on **every value**.

| The part | What it means |
|---|---|
| `def shout(t):` | our function: it takes one value |
| `return t.upper()` | and gives back one value |
| `titles.apply(shout)` | run `shout` on each value of the column. No brackets after `shout`: we hand over the function itself |

```python
titles = pd.Series(['good', 'value for money', 'bad'])

def shout(t):
    return t.upper()

print(titles.apply(shout))
# 0               GOOD
# 1    VALUE FOR MONEY
# 2                BAD
# dtype: object
```

- Three calls: `shout('good')`, `shout('value for money')`, `shout('bad')`. The three answers come back as a new Series.
- The original `titles` is not changed.

A short way to write a one-line function is `lambda`. This line does the same:

```python
print(titles.apply(lambda t: t.upper()))
# 0               GOOD
# 1    VALUE FOR MONEY
# 2                BAD
# dtype: object
```

Read `lambda t:` as "a function that takes `t` and gives back...".

Check yourself:

```python
s = pd.Series([2, 5, 10])

def double(x):
    return x * 2

print(s.apply(double).sum())      # 34
```

`double` runs on each value: 2, 5, 10 become 4, 10, 20. Then `.sum()` adds them: 34.

**Why the business needs this:** every business has its own rules: a price format, a label, a score. `.apply` runs any rule you can write in Python on a whole column.

### Clean the prices with `.apply`

*The pricing team: what is the average price of what we sell? The prices are text: `₹1,099`.*

**Last class's way first:** cut the text with `.str[...]`, then `pd.to_numeric(..., errors='coerce')`.

```python
p = products['actual_price']
cut = p.str[1:]            # drop the first character, the ₹
nums = pd.to_numeric(cut, errors='coerce')
print(cut.head(3))
# 0    1,099
# 1      349
# 2    1,899
# Name: actual_price, dtype: object
print(nums.head(3))
# 0      NaN
# 1    349.0
# 2      NaN
# Name: actual_price, dtype: float64
print(p.count(), nums.count())
# 1457 529
```

- The ₹ is gone, but the comma is still there. `1,099` is not a number, so `errors='coerce'` turns it into NaN **without a word**.
- **1,457 prices went in. Only 529 numbers came out.** Every price of ₹1,000 or more is lost: 928 of them.
- **The flaw:** a slice cuts by **position**. The ₹ is always first. The comma is in the middle, at a different place each time.

We need a rule that says **what** to remove, not **where**. That is a small Python function for **one** price. Then `.apply` runs it on the column.

| The part | What it means |
|---|---|
| `str(price)` | make sure it is text |
| `.replace('₹', '')` | remove the rupee sign |
| `.replace(',', '')` | remove the comma |
| `float(price)` | turn the text `'1099'` into the number `1099.0` |

```python
def to_number(price):
    price = str(price).replace('₹', '').replace(',', '')
    return float(price)

print(to_number('₹1,099'))        # 1099.0
```

`'₹1,099'` becomes `'1,099'`, then `'1099'`, then `1099.0`. A number.

Now the two price columns of `df`:

```python
df['actual_price'] = df['actual_price'].apply(to_number)
df['discounted_price'] = df['discounted_price'].apply(to_number)
print(df[['actual_price', 'discounted_price']].head(3))
#    actual_price  discounted_price
# 0        1099.0             399.0
# 1        1099.0             399.0
# 2        1099.0             399.0
print(df['actual_price'].mean().round(1))     # 4961.6
```

- The function runs once on every cell of the column.
- Both price columns are numbers now. We assign the result back to the same column name to keep it.
- **The average actual price is about ₹4,962.**
- Run this cell **once**. If you see an error later, start again from the merge.

**Why the business needs this:** as text, a price cannot be averaged, sorted or compared. One small function and one `.apply` make the whole column usable.

### `axis`: which way do we travel?

*The pricing team: one number for each product, made from two of its columns. Which way must Pandas go through the table?*

**`axis` is a direction of travel.** It does not mean "rows" or "columns".

- `axis=0`: travel **down**, from row to row.
- `axis=1`: travel **across**, from column to column.

```python
t = pd.DataFrame({'mon': [1, 2], 'tue': [10, 20]})
print(t.sum(axis=0))
# mon     3
# tue    30
# dtype: int64
print(t.sum(axis=1))
# 0    11
# 1    22
# dtype: int64
```

- `axis=0`: down each column. One total per **column**: mon 3, tue 30.
- `axis=1`: across each row. One total per **row**: 11 and 22.
- **The catch:** with `axis=1` the travel is **along the columns**, but the answers come **one per row**. So do not ask "rows or columns?". Ask: **"down or across?"**

Read it the same way everywhere:

| The code | Travel | What you get |
|---|---|---|
| `t.sum(axis=0)` | down each column | one total per column |
| `t.sum(axis=1)` | across each row | one total per row |
| `pd.concat([a, b], axis=0)` | down | `b` goes below `a`: more rows |
| `pd.concat([a, b], axis=1)` | across | `b` goes beside `a`: more columns |
| `t.apply(f, axis=1)` | across | `f` gets one row at a time: one answer per row |

**Why the business needs this:** a discount uses two columns of the same product. That is a trip **across** one row: `axis=1`.

### `.apply` with `axis=1`: a function that needs the whole row

*The pricing team: how many percent off is each product? That needs two columns: the actual price and the discounted price.*

A discount needs **two values from the same row**. So the function takes a whole **row**. `axis=1`: travel **across**. `.apply` hands the function **one row at a time**.

| The part | What it means |
|---|---|
| `def discount_percent(row):` | `row` is one row of the table (a Series) |
| `row['actual_price']` | take one value from that row, by column name |
| `tiny.apply(..., axis=1)` | `axis=1`: across. The function is called once for each row |

```python
tiny = pd.DataFrame({'actual_price': [1000.0, 500.0],
                     'discounted_price': [800.0, 250.0]})

def discount_percent(row):
    saved = row['actual_price'] - row['discounted_price']
    return saved / row['actual_price'] * 100

print(tiny.apply(discount_percent, axis=1))
# 0    20.0
# 1    50.0
# dtype: float64
```

- Row 0: saved 200 out of 1000: 20%. Row 1: saved 250 out of 500: 50%.
- One answer per row, as a Series.

On the real table, saved as a new column:

```python
df['calculated_discount'] = df.apply(discount_percent, axis=1)
print(df[['actual_price', 'discounted_price',
          'calculated_discount']].head(3))
#    actual_price  discounted_price  calculated_discount
# 0        1099.0             399.0            63.694268
# 1        1099.0             399.0            63.694268
# 2        1099.0             399.0            63.694268
print(df['calculated_discount'].mean().round(1))    # 49.6
```

- The first product: ₹1,099 down to ₹399. That is about 63.7% off.
- Across all rows the average discount is **49.6%**: on this store a "normal" price is half the printed one.

Check yourself: what does `.apply()` with `axis=1` do?

It calls the function **once per row**, and passes the whole row as a Series. Inside the function, `row['actual_price']` picks a value by column name. Without `axis=1`, `.apply` on a table goes column by column.

**Why the business needs this:** many business numbers combine several facts about one item: price and cost, votes and rating. A row function computes them for every item.

### AI moment: "show me 3 ways"

*A curious analyst: the row-by-row version works. Is there a simpler or faster way?*

**AI moment.** In Pandas there is almost always more than one way. Ask for alternatives, then **run them and compare** the results yourself.

> I calculated a discount percentage with df.apply(discount_percent, axis=1). Show me 3 other ways to get the same result in Pandas. For each, one line on when to prefer it.

One answer it will give is the **column maths** you already know from NumPy:

```python
fast = ((df['actual_price'] - df['discounted_price'])
        / df['actual_price'] * 100)
print(fast.head(3))
# 0    63.694268
# 1    63.694268
# 2    63.694268
# dtype: float64
print(fast.mean().round(1))       # 49.6
```

- The same numbers: 63.694268 for the first rows, 49.6 on average.
- Maths on whole columns is **shorter and much faster** than a row function. Prefer it when the rule is plain arithmetic.
- Keep `.apply` for rules that need Python: `if` / `else`, text handling, several steps.

**Why the business needs this:** an assistant can list options in seconds. Deciding which one is right, by running and comparing, stays your job.

### `.apply` on whole columns, with several functions

*The customer experience team: the best rating, and the smallest number of ratings, in one small table.*

Without `axis=1`, `.apply` on a table hands each **whole column** to the function. Give it a list of functions and it runs each one on each column.

| The part | What it means |
|---|---|
| `def max_rating(series):` | the function takes a whole column (a Series) |
| `products[['rating', 'rating_count']]` | the two columns we ask about |
| `cols.apply([max_rating, min_rating_count])` | run each function on each column |

```python
def max_rating(series):
    return series.max()

def min_rating_count(series):
    return series.min()

cols = products[['rating', 'rating_count']]
print(cols.apply([max_rating, min_rating_count]))
#                   rating  rating_count
# max_rating           5.0      426973.0
# min_rating_count     2.0           2.0
```

- One row per function, one column per column: a 2 by 2 table.
- Read a cell: the row `max_rating` under `rating` is the best rating, 5.0. The row `min_rating_count` under `rating_count` is the fewest ratings, 2.
- It is the same idea as `.agg(['max', 'min'])` from last class, with our own functions.

**Why the business needs this:** when a ready summary does not exist, your own function can be the summary.

**Block recap.** `.apply(f)` on a column: `f` gets one value at a time. On a table with `axis=1`: one row at a time. On a table without it: one column at a time.

## 4. `groupby`

### `groupby`: split, apply, combine

*Category managers: not one total for the whole store. One total **per category**.*

`groupby` does three things, in this order:

1. **Split**: put the rows with the same key together, in groups.
2. **Apply**: work out one answer for each group (a sum, an average, a count).
3. **Combine**: put the answers in one small table, one row per group.

```python
t = pd.DataFrame({'key': ['A', 'B', 'C', 'A', 'B', 'C'],
                  'value': [1, 2, 3, 4, 5, 6]})

print(t.groupby('key')['value'].sum())
# key
# A    5
# B    7
# C    9
# Name: value, dtype: int64
```

| Step | A | B | C |
|---|---|---|---|
| 1. Split: the values of each group | 1, 4 | 2, 5 | 3, 6 |
| 2. Apply: the sum of each group | 5 | 7 | 9 |

- A: 1 + 4 = 5. B: 2 + 5 = 7. C: 3 + 6 = 9.
- Step 3, combine: the keys A, B, C became the labels of the result. One row per group.

**Why the business needs this:** a manager never asks about "all rows". The questions are per category, per city, per month. That is a groupby.

### Reading a groupby line, piece by piece

*Category managers: the average discount of each category, on five products.*

Read the line from left to right: it is the three steps.

| The part | What it means |
|---|---|
| `s.groupby('category')` | 1. split: one group per category |
| `['discount']` | 2. from each group, take this column |
| `.mean()` | 3. one average per group, then combine |

```python
s = pd.DataFrame({
    'category': ['Books', 'Toys', 'Books', 'Toys', 'Books'],
    'discount': [10, 30, 20, 50, 30]})

print(s.groupby('category')['discount'].mean())
# category
# Books    20.0
# Toys     40.0
# Name: discount, dtype: float64
```

- Books: (10 + 20 + 30) / 3 = 20. Toys: (30 + 50) / 2 = 40.
- The column you group **by** goes inside `groupby( )`. The column you want an answer **about** goes in the square brackets.

Check yourself:

```python
q = pd.DataFrame({
    'city': ['Pune', 'Delhi', 'Pune', 'Delhi', 'Pune'],
    'sales': [10, 40, 30, 20, 50]})
print(q.groupby('city')['sales'].sum())
# city
# Delhi    60
# Pune     90
# Name: sales, dtype: int64
```

Split by city: Delhi has 40 and 20, Pune has 10, 30 and 50. Then `sum()` of each group: 60 and 90.

**Why the business needs this:** the line reads like the question: "group by category, take the discount, average it".

### On the real data: the average discount of each category

*Category managers: which categories give the biggest discounts?*

```python
by_cat = df.groupby('category')['calculated_discount'].mean()
print(by_cat.round(1))
# category
# Car&Motorbike            41.5
# Computers&Accessories    55.4
# Electronics              52.2
# Health&PersonalCare      52.7
# Home&Kitchen             40.2
# HomeImprovement          57.9
# MusicalInstruments       45.8
# OfficeProducts           12.8
# Toys&Games                0.0
# Name: calculated_discount, dtype: float64
```

- Nine categories, nine averages, from one line.
- The three big ones: **Computers&Accessories 55.4%**, **Electronics 52.2%**, **Home&Kitchen 40.2%**.
- `OfficeProducts` is far lower: 12.8%. And `Toys&Games` shows 0.0. Can we trust that? Next step.

**Why the business needs this:** a store-wide average (49.6%) hides the story. Per category, the pricing team sees where discounts are deep and where they are small.

### How many rows stand behind each average?

*Category managers: Toys&Games gives 0% discount? Before I act on that: how many products is it?*

`.agg([...])` gives several answers per group at once. Add `count` next to `mean`.

| The part | What it means |
|---|---|
| `df.groupby('category')` | 1. one group per category |
| `['calculated_discount']` | 2. the column we ask about |
| `.agg(['mean', 'count'])` | 3. two answers per group: the average, and how many values it is made of |

```python
print(df.groupby('category')['calculated_discount']
        .agg(['mean', 'count']).round(1))
#                        mean  count
# category
# Car&Motorbike          41.5      1
# Computers&Accessories  55.4    641
# Electronics            52.2    586
# Health&PersonalCare    52.7      1
# Home&Kitchen           40.2    439
# HomeImprovement        57.9      2
# MusicalInstruments     45.8      2
# OfficeProducts         12.8     30
# Toys&Games              0.0      1
```

- **One.** The "0% for Toys&Games" is a single product. Five categories have only 1 or 2 rows.
- Only four categories have enough rows to compare: Computers&Accessories (641), Electronics (586), Home&Kitchen (439), OfficeProducts (30).
- So the real finding: **OfficeProducts discounts are small (12.8%); the three big categories are at 40% to 55%.**

You can also group by **two** columns with a list: `df.groupby(['category', 'product_name'])` makes one group per pair.

Check yourself:

```python
q = pd.DataFrame({
    'city': ['Pune', 'Delhi', 'Pune', 'Delhi', 'Pune'],
    'sales': [10, 40, 30, 20, 50]})
print(q.groupby('city')['sales'].count())
# city
# Delhi    2
# Pune     3
# Name: sales, dtype: int64
```

`count()` says how many values each group has: Delhi appears twice, Pune three times. It does not add the sales.

**Why the business needs this:** an average of one product is not a trend. Always put the count next to the average before you decide anything.

### What does a groupby give back: a Series or a DataFrame?

*The analytics team: I want to sort the result, or take its top row. What kind of thing is it?*

```python
r = pd.DataFrame({
    'region': ['North', 'South', 'North', 'South'],
    'score': [85, 90, 92, 95],
    'sales': [200, 250, 210, 260]})

print(r.groupby('region')['score'].mean())
# region
# North    88.5
# South    92.5
# Name: score, dtype: float64
print(r.groupby('region')[['score', 'sales']].mean())
#         score  sales
# region
# North    88.5  205.0
# South    92.5  255.0
```

| You ask about | You write | What comes back |
|---|---|---|
| one column | `['score']` | a **Series**: one labelled list |
| two columns (a list in the brackets) | `[['score', 'sales']]` | a **DataFrame**: a small table |

- Either way the group names (`North`, `South`) are the **labels**. So `.loc['North']` and `sort_values` work on the result.
- Several functions in `.agg` also give a DataFrame, as in the step before.

**Why the business needs this:** the result of a groupby is itself a small table you can sort, filter and merge. Knowing its shape tells you what you can do next.

**Block recap.** `groupby(key)[column].function()`: split by the key, take a column, one answer per group. `mean`, `sum`, `count`, or several with `.agg`. The keys become the labels.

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
| `.filter(...)` | keep or drop each whole group |
| `lambda g: len(g) >= 30` | the test: `g` is one group (a small table). True means keep its rows |

```python
big = df.groupby('category').filter(lambda g: len(g) >= 30)
print(len(df), len(big))          # 1737 1717
print(big['category'].nunique())  # 4
```

- Four categories pass. Their rows stay: 1,717 of the 1,737.
- The result is a normal table of rows, not a summary. The small categories are simply gone from it.

**Why the business needs this:** comparing a category of 600 products with a category of 1 is not fair. Filter the groups first, then compare.

### `.apply` on groups: your own function for each group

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

- Electronics: about ₹4,144 off on average. The prices there are high, so the rupee saving is high.
- OfficeProducts: about ₹66. Small prices and small discounts.
- Percent and rupees tell different stories: Computers&Accessories has the deepest discount in percent (55.4%) but saves only about ₹741.

**Why the business needs this:** "how much money do customers save here?" is a different question from "what percent off?". A custom function per group answers exactly the question asked.

**Block recap.** After a groupby you can: summarise (`mean`, `count`, `.agg`), keep some groups (a mask, or `.filter`), or run your own function per group (`.apply`).

## Recap

- `pd.merge(left, right, on=key, how=...)` joins two tables by a key: `inner`, `left`, `right`, `outer`.
- A left join keeps every row of the left table; no match gives NaN. A key that repeats multiplies rows.
- `.apply(f)` runs your own function: on each value of a column, or on each row with `axis=1`.
- Plain arithmetic on columns is simpler and faster than a row function.
- `groupby`: split by a key, apply a summary, combine: one row per group.
- Put the `count` next to every average. Filter small groups before comparing.

## Which tool answered each question?

| Who asked | The question | The tool |
|---|---|---|
| The analytics team | Orders are in one file, product details in another. Put them in one table | `pd.merge` |
| Category managers | Keep every order, even when a product detail is missing | a left join: `how='left'` |
| The pricing team | Prices are text like `₹1,099`. Make them numbers | `.apply` on a column |
| The pricing team | What discount does each product give, in percent? | `.apply` with `axis=1` |
| Category managers | Which categories give the biggest discounts? | `groupby` and `mean` |
| Category managers | How many products stand behind each average? | `count`, `.agg` |
| The customer experience team | Which categories are rated 4 or above on average? | filtering the groups |

## The business questions, answered

| The question | Our answer |
|---|---|
| One table of orders with product details | A left merge on `product_id`: 16 columns. It has 1,737 rows, because 114 ids repeat in both files. |
| Prices as numbers | Cleaned with `.apply`; the average actual price is about ₹4,962. |
| The discount of each product | A row function with `axis=1`; 49.6% on average. |
| Which categories give the biggest discounts? | Among the categories with enough rows: Computers&Accessories 55.4%, Electronics 52.2%, Home&Kitchen 40.2%, OfficeProducts 12.8%. |
| How many rows behind each average? | Five of the nine categories have only 1 or 2 rows. Four can be compared. |
| Categories rated 4 or above | Seven of nine; all four large categories are above 4. |

**Next class:** the empty cells in this data (missing values), reshaping tables, and working with text and dates.
