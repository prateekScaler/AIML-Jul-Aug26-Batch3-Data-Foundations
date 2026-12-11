# Class 10 · Amazon Sales Data Analysis 2 Continued

The tenth class of Data Foundations, and the third class on the online store. Class 9 stopped after `pd.cut`. Tonight opens with a homework check: **which value to fill** an empty cell with (the mean, the median or the mode). Then **`pivot_table`**, a summary as a grid (also homework). Then we **finish** the Class 9 page: searching text and reading dates. Saving the table with `to_csv` is on this page but was not reached in class: it opens the next class.

We start with three quick questions on Class 9. Then we bring back our table in one cell and go on from there.

By the end of the class we should be able to answer these:

| Who asks | The question |
|---|---|
| The city managers | Orders per city and per day, as one small grid |
| The pricing team | Per category: the average actual and discounted price, side by side |
| The quality team | Which products say "durable" in their description? |
| The operations team | On which day of the week do most orders come? |
| The analytics team | Save the clean table, to share it |
| The data team | Two rating counts are empty. Fill them with the mean or the median? |
| Category managers | 13 rows have no category. Fill them with the most common one? |

The tool for each question is in [Which tool answered each question?](#which-tool-answered-each-question). The answers are in [The business questions, answered](#the-business-questions-answered).

**By the end of this class you can:**

- Say when to use `pd.melt`, and turn a long table into a grid with `pivot_table`: `index`, `columns`, `values`, `aggfunc`.
- Search text with `.str.contains`, with `case=False` and `na=False`, and read the matches before trusting the count.
- Turn text into real dates with `pd.to_datetime`, and pull out the day, the month or the day name with `.dt`.
- Save a table with `to_csv(name, index=False)`, and know that dates come back as text (next class).
- Choose the fill for an empty cell: the mean, the median, the mode, or a word such as Unknown, and say why.

## How to use this folder

| File | What it is |
|---|---|
| [`index.html`](index.html) | The interactive class page. **Step by step** shows a little at a time (press → or Next). **Show everything** gives the whole class on one page. |
| [`code/`](code/) | Every example from the class as a runnable file, in order. |
| [Homework](#homework-for-this-class) | The four homework tasks and the practice questions to do after this class, each with a check. |
| [`PRACTICE.md`](PRACTICE.md) | 14 practice questions on new business data, from warm-up to a Challenge band, each with an explained answer. |
| [`Data-Foundations-Class-10-Amazon-Sales-Data-Analysis-2-Continued.ipynb`](Data-Foundations-Class-10-Amazon-Sales-Data-Analysis-2-Continued.ipynb) | The same examples as one notebook. Upload it to [Google Colab](https://colab.research.google.com/) and run the cells, nothing to install. |

Run the code in Google Colab. Every file in `code/` needs the two data files: the download lines are at the top of each file, and in [Our table, in one cell](#our-table-in-one-cell) below.

Two parts are marked **Extra**. They show one more use of a tool. Nothing after them depends on them.

---

## Homework for this class

Do these in Google Colab, in this order. Each one has a check, so you know when you are right. Try it yourself first; open the solution only if you are stuck.

| # | Homework | Where | Check |
|---|---|---|---|
| 1 | Melt our own table: the two price columns into one column `price`, with `price_type` beside it. Call it `m`. | [`pd.melt`, once more](#pdmelt-once-more-the-long-tables-we-need) | `m.shape` is `(3474, 4)` |
| 2 | A price grid for the pricing team: per category, the average actual and discounted price, side by side, with `pivot_table` on `m`. | [Homework: a price grid](#homework-a-price-grid-for-the-pricing-team) | Electronics: about ₹9,695 and ₹5,551 |
| 3 | Search the product descriptions for "durable", then for "lead", and read the matches. | [Homework: search the product descriptions](#homework-search-the-product-descriptions) | 185, then 384; lead: 18 rows, 12 products |
| 4 | Which day brings the most orders? Count by day name, first on `df`, then on `orders`. | [Homework: which day brings the most orders?](#homework-which-day-brings-the-most-orders) | Sunday: 256 rows; 213 of the 1,465 orders |
| 5 | Practice questions 1 to 4 and 6 to 14 in [`PRACTICE.md`](PRACTICE.md). Question 5 uses `to_csv`: leave it for after the next class. | [`PRACTICE.md`](PRACTICE.md) | each question has its answer |

The same homework is on the [class page](index.html): its steps are marked **Homework**, and each solution opens with a **Stuck? Show the solution** button.

**Not taught yet:** [saving with `to_csv`](#to_csv-save-the-clean-table). It opens the next class. Read it if you like, but it is not homework.

---

## Class 9 in three questions, and a homework check

Read the code, say the answer, then open it.

**1.** Two ratings are empty. One line fills them with 0, the other drops those rows. What does this print?

```python
t = pd.DataFrame({'item': ['Pen', 'Bag', 'Cap', 'Mug'],
                  'rating': [4.0, np.nan, 3.0, np.nan]})
a = t['rating'].fillna(0).mean()
b = t.dropna()['rating'].mean()
print(a, b)
```

<details><summary>Answer</summary>

```text
1.75 3.5
```

`fillna(0)` writes two zeros, so the mean is (4 + 0 + 3 + 0) / 4 = 1.75. `dropna()` removes the two rows, so the mean is (4 + 3) / 2 = 3.5. A zero is a rating, the worst one. An empty cell is not.

</details>

**Homework check: which fill?** Say the fill for each column, then open the answer.

| The column | Example values |
|---|---|
| Numbers that stay close together | ratings: 4.1, 4.3, 3.9, *empty* |
| Numbers with a few huge values | prices: ₹100, ₹120, ₹110, ₹5,000, *empty* |
| Text, and one value is clearly the most common | cities: Pune, Goa, Goa, Goa, *empty* |
| Text, and a wrong guess would mislead | products: Laptop, Phone, Cable, *empty* |
| Many cells are empty, or nobody knows why | ratings: *empty*, *empty*, 4.0, *empty* |

<details><summary>Answer</summary>

| The column | Fill with |
|---|---|
| Numbers that stay close together | the **mean**: 4.1. The median is also 4.1 |
| Numbers with a few huge values | the **median**: ₹115. The mean, ₹1,332.5, is no real price |
| Text, and one value is clearly the most common | the **mode**: Goa |
| Text, and a wrong guess would mislead | a word such as **Unknown**. No value is more common |
| Many cells are empty, or nobody knows why | **nothing**. Leave them, or drop those rows for that one question |

</details>

**2.** A small company: nine people earn about ₹30,000 a month, and the owner earns ₹20,00,000. One salary is empty. Which fill gives a typical salary?

<details><summary>Answer</summary>

**The median.** The owner's salary pulls the mean far above what anyone else earns. The middle value stays near ₹30,000.

</details>

**3.** A wide table: one row per item, one column per price. What does this print?

```python
s = pd.DataFrame({'item': ['Pen', 'Bag'],
                  'mrp': [100, 500],
                  'sale': [80, 350]})
long = pd.melt(s, id_vars=['item'],
               value_vars=['mrp', 'sale'])
print(long.shape)
```

<details><summary>Answer</summary>

```text
(4, 3)
```

`melt` stacks the two price columns under each other: 2 items × 2 prices = 4 rows. The columns are `item`, `variable` (which price) and `value` (the price).

</details>

## Our table, in one cell

*The analytics team: same store, same data. Bring back the table we built in Class 8.*

A new Colab session starts empty. This cell downloads the two files again. Lines that start with `!` are commands for Colab, not Python.

```python
url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
url += "assets/000/101/214/original/amazon_data4.zip"
!wget -q $url
!unzip -o -q amazon_data4.zip
```

And this cell repeats Class 8 in a few lines: **merge** the two files, make the **prices numbers**, add the **discount** column.

```python
import numpy as np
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
- Remember Class 8: 1,465 orders became 1,737 rows, because some ids repeat. So today we say **rows**, not products or orders.
- Nothing new here. Every line is from Class 8.

**Why the business needs this:** real analysis runs over many days. The first cell of each day rebuilds the table, so everyone starts from the same place.

---

## 1. `pd.melt` and `pivot_table`

### `pd.melt`, once more: the long tables we need

*The pricing team: last class you made the prices long. Today I want them back as a grid. Start from the long table.*

`pivot_table` works on a **long** table. So first, a quick look at the long table from Class 9: two items, two prices.

```python
s = pd.DataFrame({'item': ['Pen', 'Bag'],
                  'mrp': [100, 500],
                  'sale': [80, 350]})
long = pd.melt(s, id_vars=['item'],          # columns to keep
               value_vars=['mrp', 'sale'],   # columns to stack
               var_name='price_type',        # name for old headers
               value_name='price')           # name for the numbers
print(long)
#   item price_type  price
# 0  Pen        mrp    100
# 1  Bag        mrp    500
# 2  Pen       sale     80
# 3  Bag       sale    350
```

- Each item now appears **once per kind of price**: `mrp` and `sale`.
- The kind of price is now a value in a column, so we can group by it.

**Homework: melt our own table.** Turn the two price columns of `df` (`actual_price`, `discounted_price`) into one column `price`, with `price_type` beside it. Keep `product_id` and `category`. Call it `m`.

Check: `m.shape` should be **(3474, 4)**. Why 3,474?

<details><summary>Answer</summary>

```python
m = pd.melt(df, id_vars=['product_id', 'category'],
            value_vars=['actual_price', 'discounted_price'],
            var_name='price_type', value_name='price')
print(m.shape)
# (3474, 4)
```

3,474 = 1,737 × 2. Every row appears once for each kind of price.

</details>

**Why the business needs this:** a long table is easy to group and to chart, but hard to read. The next tool turns it back into a grid a person can read.

### Melt or pivot? The meaning, then three questions

Two tools, two directions. Say them in plain words.

| | `melt` | `pivot_table` |
|---|---|---|
| In one line | **column names become values** | **values become column names** |
| Direction | wide → long | long → wide, a grid |
| Example | Jan, Feb, Mar columns become one `month` column | one `month` column becomes Jan, Feb, Mar columns |
| Good for | the computer: `groupby`, charts | people: a grid in a report |
| The words in the question | "one column per month / per price" | "X down the side, Y across the top" |

**The same idea in three fields.** Wide has one column per key; long has one row per key.

| Field | Wide (one column per …) | Long (one row per …) |
|---|---|---|
| Cricket: runs | `player`, `M1`, `M2` | `player`, `match`, `runs` |
| Weather: temperature | `city`, `Mon`, `Tue` | `city`, `day`, `temp` |
| Hospital: blood sugar | `patient`, `visit1`, `visit2` | `patient`, `visit`, `sugar` |

`melt` goes left to right in this table. `pivot_table` goes right to left.

**The syntax, side by side.** One small sales sheet, there and back.

```python
sheet = pd.DataFrame({'city': ['Goa', 'Pune'],
                      'Jan': [50, 80], 'Feb': [70, 60]})

sheet_long = pd.melt(sheet,
    id_vars=['city'],            # keep as it is
    value_vars=['Jan', 'Feb'],   # columns to stack
    var_name='month',            # names go here
    value_name='sales')          # numbers go here
print(sheet_long)
#    city month  sales
# 0   Goa   Jan     50
# 1  Pune   Jan     80
# 2   Goa   Feb     70
# 3  Pune   Feb     60
```

The month **names** Jan and Feb became **values** in one column, `month`.

```python
sheet_grid = sheet_long.pivot_table(
    index='city',                # down the side
    columns='month',             # across the top
    values='sales',              # numbers in the cells
    aggfunc='sum')               # how to combine
print(sheet_grid)
# month  Feb  Jan
# city
# Goa     70   50
# Pune    60   80
```

The **values** of `month` became **column names** again. Feb comes before Jan: `pivot_table` sorts the column names A to Z.

| Argument | Tool | What it does |
|---|---|---|
| `id_vars` | melt | the columns that stay as they are |
| `value_vars` | melt | the columns to stack into rows |
| `index` | pivot | the rows of the grid |
| `columns` | pivot | the columns of the grid |
| `values` / `aggfunc` | pivot | what fills each cell, and how to combine |

Ask one thing: is what I want to group by **stuck in the column names**? Then melt. Do I want it **across the top** for a person to read? Then pivot.

**1.** A sales sheet has one row per city and one column per month: Jan, Feb, Mar. You want the total sales of each month with **one** `groupby`. Which tool first?

<details><summary>Answer</summary>

**`melt`.** The months are stuck in the column names. A `groupby` needs them as values in one column. `melt` makes a `month` column, then `groupby('month')` works.

</details>

**2.** Exam results come as one row per student per subject: `student`, `subject`, `marks`. The class teacher wants **one row per student**, with the subjects **across the top**. Which tool?

<details><summary>Answer</summary>

**`pivot_table`.** "Students down the side, subjects across the top": the values of `subject` become column names. `index='student', columns='subject', values='marks'`.

</details>

**3.** A gym app stores steps with one row per member and one column per day: `Mon`, `Tue`. A line chart of steps over the days needs **one** column `day` and **one** column `steps`. Which tool?

<details><summary>Answer</summary>

**`melt`.** The days are stuck in the column names `Mon` and `Tue`. `melt` turns them into values of one column, `day`, next to one column of numbers, `steps`.

</details>

`melt`: column names become values, for the computer. `pivot_table`: values become column names, for people. One undoes the other.

### `pivot_table`: a summary as a grid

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

**It is the reverse of melt.** First, where `long` came from: the wide table `s`, melted.

```python
s = pd.DataFrame({'item': ['Pen', 'Bag'],      # wide: one column per price
                  'mrp': [100, 500],
                  'sale': [80, 350]})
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

Two items, two prices: 4 rows. Now turn `long` back into a wide table: items down the side, the kinds of price across the top.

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

**Check yourself:** which sentence about `melt` and `pivot_table` is true?

- A. `melt` turns the values of a column into column names
- B. `pivot_table` makes a table longer
- C. `melt` combines numbers with `aggfunc`
- D. `pivot_table` turns the values of one column into column names

<details><summary>Answer</summary>

**D.** `columns='month'` takes the values Jan, Feb and makes them column names. A is the other way round: `melt` turns column names into values. B: `pivot_table` makes a table wider, a grid. C: `aggfunc` belongs to `pivot_table`; `melt` never combines numbers.

</details>

### Homework: a price grid for the pricing team

*The pricing team: for each category: the average actual price and the average discounted price, side by side.*

**Do it yourself first.** Open the solution only if you are stuck.

- **Step 1.** Melt `df` into `m`: the homework from *`pd.melt`, once more*. Check: `(3474, 4)`.
- **Step 2.** `pd.pivot_table(m, ...)` with **rows**: the categories, **columns**: the two kinds of price, **cells**: the average price.
- **Check**: Electronics should be about ₹9,695 before the discount and ₹5,551 after.

<details><summary>Stuck? Show the solution</summary>

```python
m = pd.melt(df, id_vars=['product_id', 'category'],     # the homework: try it first
            value_vars=['actual_price', 'discounted_price'],
            var_name='price_type', value_name='price')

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

- Electronics: about ₹9,695 before the discount, ₹5,551 after.
- OfficeProducts: ₹367 and ₹302. Small prices, small discounts.
- Read only the four large categories. The other five have 1 or 2 rows each.

**Shortcut.** `pivot_table` can also take the two price columns straight from `df`, with no melt. Same grid:

```python
pt2 = df.pivot_table(index='category',
                     values=['actual_price', 'discounted_price'],
                     aggfunc='mean')
print(pt2.round(0).head(3))
#                        actual_price  discounted_price
# category
# Car&Motorbike                4000.0            2339.0
# Computers&Accessories        1427.0             686.0
# Electronics                  9695.0            5551.0
```

</details>

**Why the business needs this:** the pricing team sees in one grid where discounts cost the most money: in Electronics the average price drops by about ₹4,144.

**In one line.** `pivot_table`: long to wide, with a summary in each cell: `index`, `columns`, `values`, `aggfunc`. It is the reverse of `pd.melt`.

---

## 2. Text: `.str.contains`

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

### Homework: search the product descriptions

*The marketing team: how often does "durable" appear in our descriptions? I want those products in the "built to last" campaign.*

**Do it yourself first.** Open the solution only if you are stuck.

- **Step 1.** Count the descriptions (`about_product`) that contain `durable`, exactly as written. Check: **185**.
- **Step 2.** Count again, ignoring capitals and empty cells. Save the mask as a new column `contains_durable`. Check: **384**.
- **Step 3.** A safety team asks: which products mention **lead**, the metal? Count the rows and the different products. Check: **18** rows, **12** products.
- **Step 4.** Open those 12 descriptions. How many are really about lead, the metal?

<details><summary>Stuck? Show the solution</summary>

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

**Read the matches before you report the number.** We opened the descriptions of the 12 products that matched. Each row below is one way the letters "lead" appear; the right column says how many of those 12 products use "lead" that way. The five numbers add up to 12.

| What the description says | How many of the 12 products |
|---|---|
| "All **Lead**ing Brands", "industry-**lead**ing Bluetooth" | 4 |
| "the global **lead**er", "a **lead**er in" | 3 |
| "Type C Cable/**Lead**": a charging lead | 2 |
| "**Lead** a better life", "it will **lead** to water leakage" | 2 |
| "remove new age contaminants like **lead**,mercury & arsenic" | 1: a water purifier. It is about the metal, but it takes lead **out** of the water. So it does not contain lead either |

So the answer to "which products contain lead?" is **none**, not 12. The only product about the metal is a water purifier that removes it.

</details>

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

**On every link**: put the two cuts in a function, and run it with `.apply` (Class 8).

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

---

## 3. Dates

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
x = pd.to_datetime(pd.Series(['2024-03-10']))
print(x.dt.month[0], x.dt.day[0])       # 3 10
```

The text starts with a four-digit year, so Pandas reads it as **year-month-day**: month 3 (March), day 10. `10 3` would be the Indian way of reading "10/03": day first.

**Why `[0]`?** `x` is a Series with one date. `x.dt.month` gives a **Series** too: one month for each row.

```python
x = pd.to_datetime(pd.Series(['2024-03-10']))

print(x.dt.month)       # a Series: one month per row
# 0    3
# dtype: int32
print(x.dt.month[0])    # the value in row 0
# 3
```

- Without `[0]`: the whole Series. The row label 0, the month 3, and its type.
- With `[0]`: only the value in row 0, the number 3. On our table, with 1,737 rows, we keep the whole Series.

**How does Pandas know which number is the month?**

| The text | How Pandas reads it |
|---|---|
| `2024-03-10`: a four-digit year first | always **year-month-day**: 10 March. Our order times look like this |
| `10/03/2024`: the year at the end | it has to guess. By default it reads **month first** (the US way): 3 October |
| `10/03/2024` with `dayfirst=True` | **day first** (the Indian way): 10 March |

```python
a = pd.to_datetime(pd.Series(['10/03/2024']))
print(a.dt.month[0], a.dt.day[0])   # month first
# 10 3

b = pd.to_datetime(pd.Series(['10/03/2024']), dayfirst=True)
print(b.dt.month[0], b.dt.day[0])   # day first
# 3 10
```

- The same text, two different dates. Pandas gives no warning.
- So when the year is at the end, tell Pandas: `dayfirst=True`. Then check one date you know.

**What if one column mixes formats?** Three rows, three ways of writing a date.

```python
mixed = pd.Series(['2024-03-10', '15/03/2024', '20-03-2024'])
md = pd.to_datetime(mixed)
# ValueError: time data "15/03/2024" doesn't match format "%Y-%m-%d", at position 1.
```

Pandas takes the format of the **first** row (year-month-day) and expects every row to follow it. Row 1 does not, so it stops.

**Two ways out.** First, **find** the odd rows: `errors='coerce'` turns every date that does not fit into `NaT`, the empty cell for dates.

```python
md = pd.to_datetime(mixed, format='%Y-%m-%d', errors='coerce')   # odd rows become NaT
print(mixed[md.isna()].tolist())
# ['15/03/2024', '20-03-2024']
```

Second, if you know they are all day first: `format='mixed'` reads **each row on its own**.

```python
md = pd.to_datetime(mixed, format='mixed', dayfirst=True)   # each row on its own
print(md.dt.day.tolist(), md.dt.month.tolist())
# [10, 15, 20] [3, 3, 3]
```

`'mixed'` guesses row by row, so check a few dates you know. Finding the odd rows first is the safer habit.

**Why the business needs this:** sales by weekday, by month, by festival week: none of it is possible while the date is text.

Check yourself: `df['when']` holds real dates. Which line gives the **day of the week as a word**, like Sunday?

`df['when'].dt.day_name()`. `.dt.day` gives the day of the month as a number (1 to 31). `.dt.month_name()` gives January, February. `.str` is for text, and a real date is not text.

### Homework: which day brings the most orders?

*The operations team: I plan delivery staff by weekday. Which day is the busiest?*

**Do it yourself first.** Open the solution only if you are stuck.

- **Step 1.** Turn `order_timestamp` into real dates. Add two columns: `day_name` (like Sunday) and `month` (a number).
- **Step 2.** Count the rows of `df` for each day name. Check: **Sunday** comes first, with **256**.
- **Step 3.** `df` has 1,737 rows, but the store took 1,465 orders: the merge repeated some. Count on `orders` itself. Is Sunday still first?

<details><summary>Stuck? Show the solution</summary>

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

**A check before we report it.** `df` has 1,737 rows, but the store took 1,465 orders: the merge repeated some (Class 8). The question was about **orders**. So count on `orders` itself.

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

</details>

**Why the business needs this:** staff rosters, delivery slots and sale calendars are planned by weekday and month (an example: a store adds riders on its busiest day). The date column is where that plan starts.

**Block recap.** `pd.to_datetime(column)` turns text into real dates. Then `.dt.year`, `.dt.month`, `.dt.day`, `.dt.day_name()` pull out the parts, ready for `value_counts` or `groupby`.

### Extra: dates the way a report wants them

**Extra.** Date formats. Nothing after it depends on it.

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

**Why the business needs this:** the numbers are for the analysis; the labels are for the people who read it. A date in the reader's format saves a question in the meeting.

---

## 4. Saving: `to_csv`

### `to_csv`: save the clean table

**Not taught in class yet.** We start the next class with this part.

*The analytics team: send the clean table to the pricing team. They should not redo our work.*

`read_csv` brings a file into Pandas. `to_csv` writes a table out to a file. One switch matters: `index=False`. See it on a tiny table `t`.

```python
t = pd.DataFrame({'item': ['Pen', 'Bag'],
                  'rating': [4.2, 3.9]})

t.to_csv('t.csv')
print(pd.read_csv('t.csv').columns.tolist())
# ['Unnamed: 0', 'item', 'rating']

t.to_csv('t.csv', index=False)
print(pd.read_csv('t.csv').columns.tolist())
# ['item', 'rating']
```

- `t` has 2 columns. **3** come back from the first file. Without `index=False` the row labels 0 and 1 are saved too, as a column with no name.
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

---

## 5. Fill in Pandas

The homework check at the top said which fill fits which column. Here it is in code.

**In Pandas**: three of the rows above, one line each.

```python
p = pd.Series([100, 120, 110, 5000, np.nan])
print(p.mean(), p.median())
# 1332.5 115.0
print(p.fillna(p.median()).tolist())       # numbers: the median
# [100.0, 120.0, 110.0, 5000.0, 115.0]

c = pd.Series(['Pune', 'Goa', 'Goa', 'Goa', np.nan])
print(c.fillna(c.mode()[0]).tolist())      # text: the mode
# ['Pune', 'Goa', 'Goa', 'Goa', 'Goa']

k = pd.Series(['Laptop', 'Phone', 'Cable', np.nan])
print(k.fillna('Unknown').tolist())        # no safe guess
# ['Laptop', 'Phone', 'Cable', 'Unknown']
```

- The mean, 1332.5, is pulled up by 5000. The median, 115, looks like a real price.
- `mode()` gives a Series, because two values can tie. `[0]` takes the first one.

**On our table**: `rating_count` has a few products with lakhs of ratings.

```python
rc = df['rating_count']
print(rc.mean().round(0), rc.median())
# 19282.0 6537.0
rc_filled = rc.fillna(rc.median())   # a few huge counts: the median
print(rc_filled.isna().sum())
# 0
```

- Mean 19,282, median 6,537: three times apart. So the median.
- And `category`? The mode would put all 13 rows into Computers&Accessories (647 becomes 660), on a guess. Class 9 wrote **Unknown**: honest, and visible in a report.

**Why the business needs this:** a filled value is a guess that every later average will include. Pick the one that looks like a real row.

---

## Recap

- `pivot_table` turns a long table into a grid: `index` down the side, `columns` across the top, `values` in the cells, `aggfunc` to combine.
- `.str.contains` searches text. Add `case=False` to ignore capitals and `na=False` for empty cells.
- `pd.to_datetime` turns text into real dates; `.dt` then gives the day, the month or the day name.
- `to_csv(name, index=False)` saves the table. Dates come back as text: convert them again after reading.
- An empty cell: the **mean** for numbers that stay close, the **median** when a few huge values pull the mean, the **mode** for categories, or a word like Unknown when a guess would mislead.

## Which tool answered each question?

| Who asked | The question | The tool |
|---|---|---|
| The quality team | Which products say "durable" in their description? | `.str.contains` |
| The operations team | On which day of the week do most orders come? | `pd.to_datetime` and `.dt` |
| The analytics team | Save the clean table, to share it | `to_csv` |
| The data team | Two rating counts are empty. Fill them with the mean or the median? | `fillna` with the **median** |
| Category managers | 13 rows have no category. Fill them with the most common one? | `mode()`, and know when not to |
| The city managers | Orders per city and per day, as one small grid | `pivot_table` |
| The pricing team | Per category: the average actual and discounted price, side by side | `pd.melt`, then `pivot_table` |

## The business questions, answered

| The question | Our answer |
|---|---|
| Products that say "durable" | 384 rows when capitals are ignored. Only 185 with an exact search. |
| The busiest day | Sunday, by a hair: 213 of the 1,465 orders. The days are almost equal in this practice data. |
| The clean table, saved | `clean_amazon_data.csv`, 1,737 rows, without the row labels. |
| Two empty rating counts | The **median**, 6,537. The mean, 19,282, is pulled up by a few products with huge counts. |
| 13 rows with no category | Not the mode. It would add 13 guesses to Computers&Accessories (647 becomes 660). Unknown is the honest label. |
| Orders per city and per day | A 2 × 2 grid: Goa 15 and 15, Pune 10 and 50. |
| Average prices per category | Electronics: about ₹9,695 before the discount, ₹5,551 after. OfficeProducts: ₹367 and ₹302. |

**Practice:** [`PRACTICE.md`](PRACTICE.md), 14 questions on a movie-ticket app.

**Next class:** we stop reading tables and start drawing them. Charts: counts, spreads, and two columns against each other.

