# Class 6 · Practice

22 questions on today's Pandas tools, all on new data: the product list of a grocery delivery app. Each starts with the question someone in the business is asking. The bands go from warm-up to a **Challenge** band that joins several tools in one answer.

For each one: read the code, say the answer aloud, and only then open it. Every answer here was checked by running the code on the Pandas version that Colab has. You need `import numpy as np` and `import pandas as pd` at the top.

In real work a table comes from a file, with `pd.read_csv`. Here the tables are small, so you type them.

Many questions use the product list below. **Run this cell once, before the questions.** No question changes `items`: a question that changes a table types its own small one.

```python
items = pd.DataFrame({
    'product': ['Milk', 'Curd', 'Bread', 'Rice', 'Oats', 'Apple'],
    'category': ['Dairy', 'Dairy', 'Bakery', 'Grains', 'Grains', 'Fruits'],
    'price': ['Rs 30', 'Rs 40', 'Rs 50', 'Rs 90', 'Rs 150', 'Rs 120'],
    'stock': [40, 0, 25, 10, 30, 15],
    'rating': ['4.5/5', '4.0/5', '3.5/5', '4.2/5', 'NEW', '4.8/5']})
```

The price and the rating are text, as they often are in a real file.

## Warm-up: Series and DataFrame

### 1. Ask by label

*A customer wants Bread. The support team asks: how many packs do we have? And how many packs in all?*

What does this print?

```python
units = np.array([40, 25, 10])
stock = pd.Series(units, index=['Milk', 'Bread', 'Rice'], name='stock')
print(stock['Bread'])
print(stock.sum())
```

<details><summary>Answer</summary>

```text
25
75
```

The index holds the product names, so we ask by name and get the value next to it. Inside, a Series is a NumPy array, so `sum()` works: 40 + 25 + 10.

</details>

### 2. Maths keeps the labels

*The warehouse lead asks: after today's sales, how many packs of each product are left?*

What does this print?

```python
names = ['Milk', 'Bread', 'Rice']
stock = pd.Series([40, 25, 10], index=names)
sold = pd.Series([15, 5, 10], index=names)
print(stock - sold)
```

<details><summary>Answer</summary>

```text
Milk     25
Bread    20
Rice      0
dtype: int64
```

The subtraction runs value by value, as in NumPy, and the answer keeps the labels. Pandas matches Milk with Milk, Bread with Bread. Rice is sold out: 0.

</details>

### 3. Two Series, one sheet

*The manager asks: prices are in one list and stock in another. Put them in one sheet.*

What does this print?

```python
names = ['Milk', 'Bread', 'Rice', 'Apple']
price = pd.Series([30, 50, 90, 120], index=names, name='price')
stock = pd.Series([40, 25, 10, 15], index=names, name='stock')
sheet = pd.concat([price, stock], axis=1)
print(sheet.shape)
print(sheet['stock']['Rice'])
```

<details><summary>Answer</summary>

```text
(4, 2)
10
```

`axis=1` joins beside: each Series becomes one column, and its name becomes the column name. 4 products, 2 columns. `sheet['stock']` is one column, a Series, so we can ask it for `Rice` by label.

</details>

### 4. How big is the table?

*The category manager asks: how many products are on the list, and how many facts do we keep about each?*

What does this print?

```python
print(items.shape)
print(len(items))
```

<details><summary>Answer</summary>

```text
(6, 5)
6
```

Each list in the dictionary has 6 values: 6 rows. The dictionary has 5 keys: 5 columns. Rows come first, as in NumPy. `len` counts the rows.

</details>

### 5. A first look

*A new analyst asks: show me the end of the product list, not all of it.*

What does this print?

```python
print(items.tail(2))
print(items.head(3).shape)
```

<details><summary>Answer</summary>

```text
  product category   price  stock rating
4    Oats   Grains  Rs 150     30    NEW
5   Apple   Fruits  Rs 120     15  4.8/5
(3, 5)
```

`tail(2)` gives the last 2 rows. They keep their own labels, 4 and 5: the labels are not counted again from 0. `head(3)` gives the first 3 rows with all 5 columns.

</details>

## Core: rows with iloc and loc

### 6. Rows by position

*The quality team asks: check every second product, starting from the second one. And which product is last on the list?*

What does this print?

```python
print(items.iloc[1:6:2])
print(items.iloc[-1]['product'])
```

<details><summary>Answer</summary>

```text
  product category   price  stock rating
1    Curd    Dairy   Rs 40      0  4.0/5
3    Rice   Grains   Rs 90     10  4.2/5
5   Apple   Fruits  Rs 120     15  4.8/5
Apple
```

`iloc` works by position, like NumPy. `1:6:2` starts at position 1 and jumps 2 each time: positions 1, 3 and 5. `-1` is the last row. One row is a Series, and `['product']` takes one value out of it.

</details>

### 7. Names as labels

*A customer asks about Rice. The support team asks: how many packs are in stock?*

What does this print?

```python
by_name = items.set_index('product')
print(by_name.shape)
print(by_name.loc['Rice']['stock'])
```

<details><summary>Answer</summary>

```text
(6, 4)
10
```

`set_index` moves `product` out of the columns and makes it the row labels: 4 columns are left. `loc['Rice']` finds the row with that label, and `['stock']` takes one value from it.

</details>

### 8. Several labels

*The app team asks: show Apple and Milk together for a "Fresh picks" banner. Apple goes first.*

What does this print?

```python
by_name = items.set_index('product')
print(by_name.loc[['Apple', 'Milk']])
```

<details><summary>Answer</summary>

```text
        category   price  stock rating
product
Apple     Fruits  Rs 120     15  4.8/5
Milk       Dairy   Rs 30     40  4.5/5
```

A list of labels gives those rows, as a DataFrame. The rows come in the order of our list, Apple first, not in the order of the table. The outer brackets belong to `loc`; the inner ones are the list.

</details>

### 9. A label in small letters

*A support agent types the product name in small letters. Does the lookup still work?*

What happens?

```python
by_name = items.set_index('product')
print(by_name.loc['milk']['stock'])
```

<details><summary>Answer</summary>

```text
KeyError: 'milk'
```

A label must match exactly. The index has `Milk`, with a capital M. No row has the label `milk`, so `loc` stops with a KeyError. A KeyError from `loc` means: no such label.

</details>

### 10. Did the change stick?

*The data team asks: I changed the cart table twice. Which change stayed?*

What does this print?

```python
cart = pd.DataFrame({'product': ['Milk', 'Bread', 'Rice'],
                     'qty': [2, 1, 5]})
cart.set_index('product', inplace=True)
cart.reset_index(drop=True)
print(cart.shape)
print(cart.loc['Rice']['qty'])
```

<details><summary>Answer</summary>

```text
(3, 1)
5
```

The first change has `inplace=True`, so `cart` itself changed: `product` became the labels and one column is left. The second line made a new table and nobody kept it, so nothing happened to `cart`. The labels are still names, and `loc['Rice']` works. To keep the second change: `cart = cart.reset_index(drop=True)`.

</details>

## Core: columns

### 11. One column, or several

*The marketing team asks: I need only the product and its stock, not the whole table.*

What does this print?

```python
print(items['stock'].shape)
print(items[['product', 'stock']].shape)
print(items[['stock']].shape)
```

<details><summary>Answer</summary>

```text
(6,)
(6, 2)
(6, 1)
```

One name gives a Series: one-dimensional, `(6,)`. A list of names gives a DataFrame. A list with one name is still a DataFrame, with 1 column.

</details>

### 12. Names the team uses

*The analyst asks: the finance team says "item" and "units". Can the table use their names?*

What does this print?

```python
t = items.rename(columns={'product': 'item', 'stock': 'units'})
print(t[['item', 'units', 'price']].head(2))
```

<details><summary>Answer</summary>

```text
   item  units  price
0  Milk     40  Rs 30
1  Curd      0  Rs 40
```

The dictionary says old name, then new name. `price` is not in it, so it keeps its name. `rename` gave back a new table and we kept it as `t`. `items` still has the old names.

</details>

### 13. Cut the text

*The marketing team asks: cut the "/5" off the ratings. Are they numbers now?*

What does this print?

```python
score = items['rating'].str[:3]
print(score[0], score[4])
print(score[0] + score[1])
```

<details><summary>Answer</summary>

```text
4.5 NEW
4.54.0
```

`.str[:3]` keeps the first 3 characters of every row: `'4.5/5'` becomes `'4.5'`. `'NEW'` has 3 characters, so it stays whole. `score[0]` asks for the row with label 0. And the values are still text: `+` joins `'4.5'` and `'4.0'` into `'4.54.0'`. Convert before any maths.

</details>

### 14. One bad value

*The offers team asks: what is the average discount, on the products that have one? The sheet has the discounts as text.*

What does this print?

```python
offers = pd.DataFrame({'product': ['Milk', 'Bread', 'Rice', 'Apple'],
                       'discount': ['10%', '5%', 'none', '15%']})
clean = offers['discount'].str.strip('%')
off = pd.to_numeric(clean, errors='coerce')
print(off)
print(off.mean())
```

<details><summary>Answer</summary>

```text
0    10.0
1     5.0
2     NaN
3    15.0
Name: discount, dtype: float64
10.0
```

`.str.strip('%')` removes the `%` from the ends of every value. `'none'` cannot become a number; with `errors='coerce'` it becomes NaN, an empty cell, and nothing stops. `mean()` skips the NaN: (10 + 5 + 15) / 3 = 10. It does not divide by 4.

</details>

### 15. New columns

*The finance team asks: what is the stock on our shelf worth? And how many products are running low, with fewer than 5 packs left?*

What does this print?

```python
shelf = pd.DataFrame({'product': ['Milk', 'Bread', 'Rice', 'Apple'],
                      'price': [30, 50, 90, 120],
                      'stock': [10, 4, 2, 5]})
shelf['value'] = shelf['price'] * shelf['stock']
shelf['low'] = shelf['stock'] < 5
print(shelf.shape)
print(shelf['value'].sum(), shelf['low'].sum())
```

<details><summary>Answer</summary>

```text
(4, 5)
1280 2
```

Assigning to a new name adds a column: 3 columns become 5. `value` is price times stock, row by row: 300, 200, 180, 600, in total 1280. `low` is True or False for every row. True counts as 1, so the sum counts the True values: Bread (4) and Rice (2). Apple has exactly 5, and 5 is not fewer than 5.

</details>

## Core: counting values

*These tools come at the end of the class. Try this band after the class has covered counting values.*

### 16. Which values, and how many

*The packaging team asks: which pack sizes (in grams) do we sell, and how many different sizes are there?*

What does this print?

```python
grams = pd.Series([500, 1000, 500, 250, 1000])
print(grams.unique())
print(grams.nunique())
```

<details><summary>Answer</summary>

```text
[ 500 1000  250]
3
```

`unique()` gives each value once, in the order it first appears: 500, then 1000, then 250. It does not sort. `nunique()` counts them: 3 sizes, from 5 products.

</details>

### 17. How often

*The operations team asks: which category gets the most orders? Here are today's six orders, by category.*

What does this print?

```python
orders = pd.Series(['Dairy', 'Fruits', 'Dairy',
                    'Bakery', 'Dairy', 'Fruits'])
counts = orders.value_counts()
print(counts)
print(counts['Fruits'], counts.sum())
```

<details><summary>Answer</summary>

```text
Dairy     3
Fruits    2
Bakery    1
Name: count, dtype: int64
2 6
```

`value_counts()` counts how many times each value appears, largest first: Dairy leads. The result is a Series with the categories as labels, so `counts['Fruits']` is 2. The counts add up to 6: every order is counted once.

</details>

## Challenge: put the tools together

### 18. A label that is a number

*The warehouse lead asks: what is on shelf 0? The picker asks: what is in the first row of the sheet? Is it the same product?*

What does this print?

```python
racks = pd.DataFrame({'shelf': [2, 0, 1],
                      'product': ['Milk', 'Rice', 'Bread']})
racks = racks.set_index('shelf')
print(racks.loc[0]['product'])
print(racks.iloc[0]['product'])
```

<details><summary>Answer</summary>

```text
Rice
Milk
```

After `set_index`, the labels are the shelf numbers 2, 0, 1. `loc[0]` looks for the **label** 0: that is Rice, in the second row. `iloc[0]` takes the first **position**: Milk. When the labels are numbers, `loc` and `iloc` can both run and give different rows. No error will warn you.

</details>

### 19. The price of what we can sell

*The pricing team asks: what is the average price of the products that are in stock right now?*

What does this print?

```python
t = pd.DataFrame({'product': ['Milk', 'Curd', 'Bread', 'Rice'],
                  'price': ['Rs 30', 'Rs 40', 'Rs 50', 'Rs 100'],
                  'stock': [40, 0, 25, 10]})
t['price'] = t['price'].str[3:].astype(float)
in_stock = t[t['stock'] > 0]
print(len(in_stock), in_stock['price'].mean())
```

<details><summary>Answer</summary>

```text
3 60.0
```

Three tools. `.str[3:]` cuts `'Rs '` off every price, and `astype(float)` works because every value is clean now. The mask `t['stock'] > 0` keeps 3 rows: Curd is out of stock. Their average price is (30 + 50 + 100) / 3 = 60. With Curd it would be 55.

</details>

### 20. Top rated, with a new product

*The product team asks: put a "Top rated" badge on every product rated above 4. How many badges, and on which products?*

What does this print?

```python
score = pd.to_numeric(items['rating'].str[:3], errors='coerce')
top = score > 4
print(top.sum())
print(items[top][['product', 'rating']])
```

<details><summary>Answer</summary>

```text
3
  product rating
0    Milk  4.5/5
3    Rice  4.2/5
5   Apple  4.8/5
```

Cut, convert, compare, filter. The scores are 4.5, 4.0, 3.5, 4.2, NaN, 4.8. Curd has exactly 4.0, which is not above 4. Oats is `NEW`: it became NaN, and NaN compared with anything is False, so a new product gets no badge. `items[top]` keeps the rows where the mask is True, and the list of names keeps two columns.

</details>

### 21. A summary with a column missing

*The manager asks: give me a summary of the numbers. Why is the stock not in it?*

What does this print?

```python
t = pd.DataFrame({'product': ['Milk', 'Curd', 'Bread', 'Rice'],
                  'price': [30, 40, 50, 80],
                  'stock': ['40', '0', '25', 'n/a']})
print(t.describe().shape)
t['stock'] = pd.to_numeric(t['stock'], errors='coerce')
d = t.describe()
print(d.shape)
print(d.loc['count']['price'], d.loc['count']['stock'])
```

<details><summary>Answer</summary>

```text
(8, 1)
(8, 2)
4.0 3.0
```

`describe()` summarises only the numeric columns. The stock was typed inside quote marks, so it is text and the first summary has 1 column, `price`. (Its 8 rows are count, mean, std, min, 25%, 50%, 75%, max.) After `pd.to_numeric` the stock is a number and the summary has 2 columns. The summary is a DataFrame too, so `loc['count']` takes its count row: 4 prices, but only 3 stock values, because `'n/a'` became NaN and is not counted.

</details>

### 22. The bill

*The billing team asks: a customer orders 2 Milk and 1 Rice. What is the bill?*

What does this print?

```python
menu = pd.DataFrame({'product': ['Milk', 'Bread', 'Rice'],
                     'price': [30, 50, 90]})
price = menu.set_index('product')['price']
print(price['Rice'])
print(2 * price['Milk'] + price['Rice'])
```

<details><summary>Answer</summary>

```text
90
150
```

`set_index('product')` makes the names the labels. Taking the `price` column from that table gives a Series with the product names as its index: a price list we can ask by name. The bill is 2 × 30 + 90 = 150.

</details>

## Make your own

Ask the AI assistant in Colab: *"Make a small Pandas DataFrame of 6 products for a grocery app. Write the price as text, and put one broken value in it. Then ask me 5 questions that use only iloc, loc, set_index, .str, pd.to_numeric and a True / False column. Do not show the answers."* Say each answer aloud, then run the code. If the assistant and Pandas disagree, Pandas is right.
