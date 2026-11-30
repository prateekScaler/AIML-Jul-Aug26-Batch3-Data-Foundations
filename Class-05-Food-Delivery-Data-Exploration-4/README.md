# Class 5 · Food Delivery Data Exploration and Analysis 4

The fifth class of Data Foundations. It starts with the broadcasting rule in simple words, finishes two tools from Class 4 (`np.tile` and `np.vectorize`), then cuts and joins arrays (splitting and stacking) and takes a first look at Pandas.

We are the data team of a food delivery app. Every tool today answers a question the business asks:

| Who asks | The question | The tool |
|---|---|---|
| Pricing | Will one fee or discount list fit a whole menu table? | the broadcasting rule |
| New outlets | A copy of the menu for every outlet | `np.tile` |
| Marketing | Tag and discount restaurants with our own Python rule | `np.vectorize` |
| The data science team | Keep some restaurants aside to test a model | `np.split` |
| The manager | New restaurants joined; a new column arrived | `np.vstack`, `np.hstack` |
| The analyst | Data with names and mixed types: the real Zomato file | Pandas: why it exists, and NumPy against Pandas |

The answers are collected at the end, in [The business questions, answered](#the-business-questions-answered).

**By the end of this class you can:**

- Say whether two shapes broadcast, using one rule, and explain why a pair fails.
- Make real copies with `np.tile`, and run your own function on every element with `np.vectorize`.
- Split an array into parts or at positions, and stack arrays as new rows or new columns.
- Say why Pandas exists, load the Zomato file, and do in Pandas what you already do in NumPy.

## How to use this folder

| File | What it is |
|---|---|
| [`index.html`](index.html) | The interactive class page. **Step by step** shows a little at a time (press → or Next). **Show everything** gives the whole class on one page. |
| [`code/`](code/) | Every example from the class as a runnable file, in order. |
| [`PRACTICE.md`](PRACTICE.md) | 20 practice questions on new business data, from warm-up to a Challenge band, each with an explained answer. |
| [`Data-Foundations-Class-05-Food-Delivery-Data-Exploration-4.ipynb`](Data-Foundations-Class-05-Food-Delivery-Data-Exploration-4.ipynb) | The same examples as one notebook. Upload it to [Google Colab](https://colab.research.google.com/) and run the cells, nothing to install. |

---

## 1. The broadcasting rule, in simple words

**Broadcasting**: NumPy can add, subtract or multiply two arrays of different shapes by stretching the smaller one. Why: one fee or discount reaches every price in one line.

**The rule, in three lines:**

1. Write the two shapes one under the other, **lined up at the right end**.
2. Check each pair: the two numbers must be **equal, or one of them must be 1**. A missing number counts as 1.
3. **A 1 stretches** to match the other. Anything else is an error.

**One number fits anything.** *A ₹20 packing fee on three dishes:*

```python
prices = np.array([100, 200, 300])
print(prices + 20)        # [120 220 320]
```

**A table and a row.** *Two outlets, three dishes, one packaging charge per dish:*

```python
menu = np.array([[250, 40, 60],
                 [230, 45, 65]])
packing = np.array([10, 5, 15])
print(menu + packing)
# [[260  45  75]
#  [240  50  80]]
```

What the numbers mean: `menu` is `(2, 3)`, 2 rows (one per outlet) and 3 columns (one per dish). `packing` is `(3,)`, 3 numbers (one per dish) and no rows.

| | rows (outlets) | columns (dishes) |
|---|---|---|
| `menu (2, 3)` | 2 | 3 |
| `packing (3,)` | none: counts as 1 | 3 |
| check | 1 stretches to 2 ✓ | 3 = 3 ✓ |

Both checks pass, so the packing row is used for both outlets and the result is `(2, 3)`: 2 outlets × 3 dishes.

**A column and a row.** *A sale preview, three dishes at 10%, 20% and 50% off:*

**Why these shapes?** The data does not arrive like this: we choose the shapes, because we want a table with one row per dish and one column per discount. With two flat arrays, `(3,)` and `(3,)`, the multiplication is element by element, and each dish meets only one discount:

```python
p = np.array([100, 200, 400])
d = np.array([0.9, 0.8, 0.5])
print(p * d)                                         # [ 90. 160. 200.]
print(p.reshape(-1, 1).shape, d.reshape(1, -1).shape)  # (3, 1) (1, 3)
```

`reshape(-1, 1)` stands the prices up as a column (one row per dish); `reshape(1, -1)` lays the discounts across (one column per discount). Then every dish meets every discount:

```python
prices = np.array([[100], [200], [400]])   # (3, 1): 1 column, stretches right
off = np.array([[0.9, 0.8, 0.5]])          # (1, 3): 1 row, stretches down
print(prices * off)
# [[ 90.  80.  50.]
#  [180. 160. 100.]
#  [360. 320. 200.]]
```

**When it fails, and why.** Compare the shapes one pair at a time, starting from the right. Each pair has to pass **one** of two checks:

1. **Are the two numbers equal?** If so, the pair fits.
2. **Is one of them 1?** If so, the 1 stretches to match the other number. A missing number counts as 1.

If a pair passes neither check, the operation fails. NumPy won't stretch a 2 into a 3 because it can't tell which values to repeat, and it never pads with zeros.

**Example 1: `(2, 3)` and `(3,)`**

| Pair | Equal? | One is 1? | Result |
|---|---|---|---|
| 3 and 3 | Yes | (not needed) | ✓ Fits |
| 2 and *(missing)* | No | Yes, missing counts as 1 | ✓ The 1 stretches to 2 |

Both pairs pass, so it **works**.

**Example 2: `(2, 3)` and `(2,)`**

| Pair | Equal? | One is 1? | Result |
|---|---|---|---|
| 3 and 2 | No | No | ✗ Fails |

The first pair fails both checks, so it **fails**. More cases:

| The case | Shapes | Fits? |
|---|---|---|
| ₹30 fee on every bill | `(3, 2)` and one number | yes: `(3, 2)` |
| Packaging per dish, 2 outlets | `(2, 3)` and `(3,)` | yes: `(2, 3)` |
| One fee per outlet, as a column | `(2, 3)` and `(2, 1)` | yes: `(2, 3)` |
| Prices × discounts | `(3, 1)` and `(1, 3)` | yes: `(3, 3)` |
| Packaging for only 2 dishes | `(2, 3)` and `(1, 2)` | no: 3 vs 2 |
| One fee per outlet, written flat | `(2, 3)` and `(2,)` | no: 3 vs 2; write it as `(2, 1)` |

## 2. `np.tile`: real copies (carried over from Class 4)

*Three new outlets open with the same menu. Each needs its own copy, because outlet 2 will charge ₹260 for biryani.*

Why not broadcasting? In `menu + fee`, NumPy never builds the 3 rows: it reuses the one menu row for the sum. There is no table of 3 outlets to keep or edit. `np.tile` makes real copies:


```python
menu = np.array([250, 40, 60])
outlets = np.tile(menu, (3, 1))   # 3 times down, 1 time across
outlets[2, 0] = 260
print(outlets)
# [[250  40  60]
#  [250  40  60]
#  [260  40  60]]
```

| | Broadcasting | `np.tile` |
|---|---|---|
| The repeat | stretched for one operation | real copies, stored |
| Memory | nothing extra | the full table |
| Use when | you only need the result | you will keep or edit the repeated table |

**What goes in the brackets.** `np.tile(menu, (rows, columns))`: the first number is how many times to copy **down**, the second how many times **across**.

| You write | Result | Shape |
|---|---|---|
| `np.tile(menu, (2, 1))` | `[[250 40 60] [250 40 60]]`: two rows | `(2, 3)` |
| `np.tile(menu, (1, 2))` | `[[250 40 60 250 40 60]]`: one long row | `(1, 6)` |
| `np.tile(menu, (4, 1))` | one row per outlet, 4 outlets | `(4, 3)` |

## 3. `np.vectorize`: your own rule on every element (carried over from Class 4)

*Marketing: tag every restaurant "High" (4.0 and above) or "Low". We wrote the rule as a Python function.*

```python
def categorize_rating(rating):
    if rating >= 4.0:
        return "High"
    else:
        return "Low"

print(categorize_rating(4.6))     # High
categorize_rating(ratings)
# ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()
```

`ratings >= 4.0` gives ten True/False values, and `if` needs exactly one.

**Why the name?** In maths, a **vector** is a list of numbers, like our 10 ratings: a 1D array. To **vectorize** a function is to make a function written for one number work on a whole vector at once. `votes * ratings` is already a vectorized operation; `np.vectorize` gives your own function the same look. It wraps the function so it runs once per element:

```python
tag = np.vectorize(categorize_rating)
print(tag(ratings))
# ['High' 'High' 'Low' 'Low' 'Low' 'Low' 'High' 'High' 'High' 'High']
```

It works with two inputs too, paired by position. *10% off at every restaurant rated 4.0 or more:*

```python
def discount_cost(rate, cost):
    if rate >= 4.0:
        return cost * 0.9
    else:
        return cost

new_cost = np.vectorize(discount_cost)
print(new_cost(ratings, costs))
# [720. 720. 800. 300. 600. 600. 540. 630. 495. 450.]
```

**Convenient, not fast.** NumPy's documentation says `np.vectorize` is "provided primarily for convenience, not for performance": inside, it is a Python loop ([NumPy docs](https://numpy.org/doc/stable/reference/generated/numpy.vectorize.html)). Copy our 10 restaurants 1 lakh times with `np.tile(ratings, (100_000, 1))` (10 lakh ratings): the same discount with `np.where(big_r >= 4.0, big_c * 0.9, big_c)` gave the same answer in 0.0013 s against 0.115 s for `np.vectorize` (one run; your times will differ). For a quick rule, `np.vectorize` is fine; for a rule that runs on every order, every day, use array operations.

## 4. Splitting: `np.split`

*The data science team wants to predict votes. They train on some restaurants and keep the rest aside, unseen, to test the prediction honestly.* This is a **train / test split**.

```python
votes = np.array([775, 787, 918, 88, 166, 286, 2556, 324, 504, 402])
print(np.split(votes, 2))
# [array([775, 787, 918,  88, 166]), array([ 286, 2556,  324,  504,  402])]

np.split(votes, 3)
# ValueError: array split does not result in an equal division

train, test = np.split(votes, [8])   # cut before position 8: 80% and 20%
print(train)    # [ 775  787  918   88  166  286 2556  324]
print(test)     # [504 402]
```

A number means equal parts (or an error); a list means cut positions: `[2, 5]` makes three parts, 0-1, 2-4 and 5 onwards.

**Tables.** `np.hsplit(t, 2)` cuts the columns (same as `axis=1`), `np.vsplit(t, 2)` cuts the rows (same as `axis=0`). The number is how many **equal pieces** you want: `np.hsplit(week, 2)` cuts 4 columns into 2 pieces of 2; `np.hsplit(week, 4)` gives 4 pieces of shape `(2, 1)`; `np.hsplit(week, 3)` is an error (4 columns cannot make 3 equal pieces). **h** is for horizontal, **v** for vertical: the letter says where the pieces end up. `hsplit` leaves them side by side (left and right); `vsplit` leaves them one above the other (top and bottom). They undo `hstack` and `vstack`. Every piece has the same number of dimensions as the array it was cut from: cut a 2D table, get 2D pieces (for example `(3, 1)`, not `(3,)`); cut a 1D array, get 1D pieces. *Orders of 2 outlets over 4 days:*

```python
week = np.array([[42, 38, 45, 50],
                 [30, 28, 33, 29]])
np.hsplit(week, 2)   # days 0-1, then days 2-3
np.vsplit(week, 2)   # outlet 0, then outlet 1
```

## 5. Stacking: `np.vstack`, `np.hstack`, `np.concatenate`

*A new restaurant joined: 350 votes, ₹450 for two.*

```python
old = np.array([[775, 800],
                [787, 800]])
new = np.array([[350, 450]])
print(np.vstack([old, new]))
# [[775 800]
#  [787 800]
#  [350 450]]
```

**Stacking adds rows, not dimensions.** Orders of 3 dishes, one 1D array per day:

```python
mon = np.array([12, 30, 8])
tue = np.array([15, 28, 10])
wed = np.array([11, 35, 9])
print(np.vstack([mon, tue]))               # [[12 30  8]
                                           #  [15 28 10]]   (2, 3)
print(np.vstack([mon, tue, wed]).shape)    # (3, 3): three rows, still 2D
week = np.vstack([mon, tue])
print(np.vstack([week, wed]).shape)        # (3, 3): a 2D table plus one 1D row
```

*Ratings arrived for the first three restaurants:*

With plain 1D arrays, `hstack` joins them end to end, because a 1D array has no columns:

```python
print(np.hstack([np.array([775, 787, 918]), np.array([4.1, 4.1, 3.8])]))
# [775.  787.  918.    4.1   4.1   3.8]   one line of 6
```

To get a table, give it columns, shape `(3, 1)`:

```python
votes3 = np.array([[775], [787], [918]])
rating3 = np.array([[4.1], [4.1], [3.8]])
print(np.hstack([votes3, rating3]))
# [[775.    4.1]
#  [787.    4.1]
#  [918.    3.8]]
```

| | `np.vstack` | `np.hstack` | `np.concatenate` |
|---|---|---|---|
| adds | rows (underneath) | columns (to the right) | either: you choose `axis` |
| must match | the number of columns | the number of rows | every other dimension |

### `np.concatenate`: one function, you choose the direction

`np.concatenate` joins arrays like `vstack` and `hstack`, but you say the direction with `axis`. The arrays go in together, inside their own round brackets.

- `np.concatenate((a, b), axis=0)` joins **below**: more rows. The same as `np.vstack`. The columns must match.
- `np.concatenate((a, b), axis=1)` joins **beside**: more columns. The same as `np.hstack`. The rows must match.

*The manager: one team sent 2 more restaurants; another sent the ratings.*

```python
table = np.array([[775, 800],
                  [787, 800]])
more = np.array([[918, 800],
                 [88, 300]])
rating = np.array([[4.1], [4.1]])
print(np.concatenate((table, more), axis=0))    # more goes below: 4 rows, 2 columns
# [[775 800]
#  [787 800]
#  [918 800]
#  [ 88 300]]
print(np.concatenate((table, rating), axis=1))  # rating goes beside: 2 rows, 3 columns
# [[775.  800.    4.1]
#  [787.  800.    4.1]]
```

`np.concatenate((a, b), axis=1)` with `a = [[1, 2]]`, `b = [[3, 4]]` gives `[[1 2 3 4]]`; with `axis=0` it gives `[[1 2] [3 4]]`.

## 6. Pandas

### Why Pandas? NumPy is not enough for business data

*The analyst: our real data is a table of restaurant names (text), votes (numbers), locations and ratings like "4.1/5". Can NumPy hold it?* Two things we hit with NumPy in our own case:

- **One type only.** In Class 3, putting votes and costs in one table turned the votes into `775.`; a restaurant's name could not sit in that table at all.
- **No names.** To find Jalsa we had to remember "position 0", and the columns had no names.

**Pandas** is built on NumPy (each column is a NumPy array inside) and adds what business tables need: column names and row labels, a different type per column, missing values, and reading files such as CSV and Excel.

**Why "pandas"?** From **panel data**, an economics term for tables that follow the same people or firms over time, and a play on **"Python data analysis"**. Wes McKinney began it in 2008 while working at AQR Capital, a finance firm ([Wikipedia](https://en.wikipedia.org/wiki/Pandas_(software)); [his own account](https://opensource.posit.co/resources/videos/2024-04-25_why-he-created-pandas-the-future-of-data-systems-wes-mckinney-the-data-scientist-show-086/)). Not the animal.

### The real Zomato file

In Colab:

```python
url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
url += "assets/000/100/375/original/zomato_dataset.zip"
!wget $url
!unzip zomato_dataset.zip
import pandas as pd
df = pd.read_csv('zomato_dataset.csv')
print(df.shape)                                   # (23193, 17)
print(df[['name', 'votes', 'location']].head(3))
#               name  votes      location
# 0            Jalsa    775  Banashankari
# 1   Spice Elephant    787  Banashankari
# 2  San Churro Cafe    918  Banashankari
```

23,193 restaurant listings and 17 columns. The first rows are our 10 restaurants: every class so far used a slice of this file.

### The same ideas, in NumPy and in Pandas

| The idea | NumPy (you know this) | Pandas |
|---|---|---|
| Make it | `np.array([...])` | `pd.Series([...])`, `pd.DataFrame({...})`, `pd.read_csv('file.csv')` |
| Size | `a.shape` | `df.shape`: `(23193, 17)` |
| By position | `a[0]`, `a[1:4]`, `a[r, c]` | `df.iloc[0]`, `df.iloc[1:4]`, `df.iloc[r, c]` |
| By name | not possible: no names | `df['votes']`, `df.loc[0, 'name']` |
| Filter with a mask | `a[a > 500]` | `df[df['votes'] > 500]` |
| Aggregate | `a.mean()`, `a.sum(axis=0)` | `df['votes'].mean()`, `df.mean(numeric_only=True)` |
| Sort | `np.sort(a)`, `np.argsort(a)` | `df.sort_values('votes')`: whole rows stay together |
| If-else labels | `np.where(a > 500, 'Popular', 'New')` | the same: `np.where(df['votes'] > 500, 'Popular', 'New')` |

`iloc` = by **position** (i for integer), like NumPy. `loc` = by **label**, the names NumPy never had. On the real file:

```python
votes = df['votes'].values      # the NumPy array inside
print(votes[:5])                         # [775 787 918  88 166]
print(df.iloc[0, 2], df.loc[0, 'name'])  # Jalsa Jalsa
print((df['votes'] > 500).sum())         # 6654
print(round(df['votes'].mean(), 2))      # 601.07
```

6,654 of the 23,193 listings have more than 500 votes. The three most-voted rows are the same restaurant (Byg Brewski Brewing Company) three times: the file lists a restaurant once per listing type, a cleaning question for next class.

### A DataFrame by hand

```python
s = pd.Series([775, 787, 918],
              index=['Jalsa', 'Spice Elephant', 'San Churro Cafe'],
              name='votes')
print(s['Jalsa'])     # 775

df5 = pd.DataFrame({
    'name': ['Jalsa', 'Spice Elephant', 'San Churro Cafe',
             'Addhuri Udupi Bhojana', 'Grand Village'],
    'votes': [775, 787, 918, 88, 166],
    'rating': [4.1, 4.1, 3.8, 3.7, 3.8],
    'cost': [800, 800, 800, 300, 600]})
print(df5.shape)              # (5, 4)
print(df5['votes'].mean())    # 546.8
```

## Recap

- **The broadcasting rule:** line the shapes up at the right; each pair equal, or one is 1; a 1 stretches; anything else is an error.
- `np.tile` makes real copies; `np.vectorize` runs your own function on every element (convenient, not fast).
- `np.split` cuts into equal parts or at positions (train / test); `hsplit` cuts columns, `vsplit` rows.
- `np.vstack` adds rows, `np.hstack` adds columns, `np.concatenate` either with `axis`.
- Pandas is NumPy with names and a type per column: `iloc` by position, `loc` and `df['col']` by name; masks, `mean` and sorting work as in NumPy.

## The business questions, answered

| The question | Our answer |
|---|---|
| Will a fee list fit the menu? | Line up the shapes from the right: equal or 1 in every pair. `(2, 3)` + `(3,)` fits; `(2,)` does not. |
| A menu copy per outlet | `np.tile(menu, (3, 1))`: real rows, one edited. |
| Tag and discount with our rule | `np.vectorize`: 6 places "High"; ₹720 instead of ₹800 at the 4.1 places. |
| Keep restaurants aside to test | `np.split(votes, [8])`: 8 to train, 2 to test. |
| New restaurants, a new column | `np.vstack` adds the row; `np.hstack` adds the rating column. |
| Data with names | Pandas: the real file is `(23193, 17)`; 6,654 listings have more than 500 votes; the average is 601.07. |

**Next class:** more Pandas on the Zomato file: `head`, `info`, `describe`, rows with `iloc` and `loc`, and the repeated listings.
