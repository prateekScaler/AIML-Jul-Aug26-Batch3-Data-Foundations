# Class 5 · Practice

20 questions on today's tools, all on new data: a juice bar chain with four juices and a few outlets. Each starts with the question someone in the business is asking. The bands go from warm-up to a **Challenge** band that joins several tools in one answer.

For each one: read the code, say the answer aloud, and only then open it. Every answer here was checked by running the code. You need `import numpy as np` and `import pandas as pd` at the top.

The juice menu comes back often:

```python
juices = np.array(["Mango", "Watermelon", "Orange", "Lime"])
price  = np.array([120, 90, 150, 60])
sold   = np.array([35, 12, 8, 50])
```

## Warm-up: the broadcasting rule

### 1. One number

*Every juice goes up by ₹10.*

What does this print?

```python
juices = np.array(["Mango", "Watermelon", "Orange", "Lime"])
price  = np.array([120, 90, 150, 60])
sold   = np.array([35, 12, 8, 50])
print(price + 10)
```

<details><summary>Answer</summary>

```text
[130 100 160  70]
```

One number fits any shape: it stretches to all 4 prices.

</details>

### 2. A table and a row

*A table of 3 outlets × 4 juices, plus one cup charge per juice. Does it fit?*

What does this print?

```python
t = np.arange(12).reshape(3, 4)
cup = np.array([5, 5, 5, 5])
print((t + cup).shape)
```

<details><summary>Answer</summary>

```text
(3, 4)
```

Line up (3, 4) and (4,) at the right: 4 and 4 equal ✓; 3 has nothing under it, which counts as 1 ✓. The row stretches down.

</details>

### 3. One number per outlet, written flat

*Someone adds one delivery charge per outlet, written as a flat array of 3.*

What happens?

```python
t = np.arange(12).reshape(3, 4)
print(t + np.array([20, 30, 40]))
```

<details><summary>Answer</summary>

```text
ValueError: operands could not be broadcast together with shapes (3,4) (3,)
```

From the right: 4 against 3. Not equal, neither is 1: ✗. One number per row must be a column, `(3, 1)`.

</details>

### 4. The fix: a column

*The same charges, as a column.*

What does this print?

```python
t = np.arange(12).reshape(3, 4)
print((t + np.array([[20], [30], [40]])).shape)
```

<details><summary>Answer</summary>

```text
(3, 4)
```

From the right: 4 against 1, the 1 stretches ✓; 3 against 3 ✓. Each outlet gets its own charge across its row.

</details>

### 5. Both stretch

*4 juices as a column, 2 cup sizes as a row: a price table for every juice in every size.*

What does this print?

```python
juices = np.array(["Mango", "Watermelon", "Orange", "Lime"])
price  = np.array([120, 90, 150, 60])
sold   = np.array([35, 12, 8, 50])
sizes = np.array([[1.0, 1.5]])
print((price.reshape(-1, 1) * sizes).shape)
```

<details><summary>Answer</summary>

```text
(4, 2)
```

1 against 2, then 4 against 1: each pair has a 1, so both stretch.

</details>

## Core: np.tile and np.vectorize

### 6. A menu per outlet

*Three outlets start with the same two prices; outlet 1 then cuts Mango to ₹110.*

What does this print?

```python
menu = np.array([120, 90])
outlets = np.tile(menu, (3, 1))
outlets[1, 0] = 110
print(outlets)
```

<details><summary>Answer</summary>

```text
[[120  90]
 [110  90]
 [120  90]]
```

`np.tile` makes 3 real rows, so editing row 1 leaves rows 0 and 2 alone. Broadcasting could not keep such a table.

</details>

### 7. A size label

*Cups of 500 ml or more are "Large", the rest "Regular".*

What does this print?

```python
def label(ml):
    if ml >= 500:
        return "Large"
    return "Regular"

f = np.vectorize(label)
print(f(np.array([250, 500, 750])))
```

<details><summary>Answer</summary>

```text
['Regular' 'Large' 'Large']
```

The function runs once per element. 500 counts as Large because the rule is `>=`.

</details>

### 8. Our rule on a whole array

*The same `label` function, called directly on the array, without `np.vectorize`.*

What happens?

```python
def label(ml):
    if ml >= 500:
        return "Large"
    return "Regular"

print(label(np.array([250, 500, 750])))
```

<details><summary>Answer</summary>

```text
ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()
```

`ml >= 500` gives three True/False values, and `if` needs exactly one. That is why `np.vectorize` exists.

</details>

## Core: splitting and stacking

### 9. Two halves

*Daily sales of 8 days: the first 4 days against the last 4.*

What does this print?

```python
sales = np.array([30, 42, 28, 51, 47, 39, 55, 60])
print(np.split(sales, 2))
```

<details><summary>Answer</summary>

```text
[array([30, 42, 28, 51]), array([47, 39, 55, 60])]
```

Two equal parts of 4.

</details>

### 10. A 75 / 25 split

*Train a forecast on 6 days, test it on the last 2.*

What does this print?

```python
sales = np.array([30, 42, 28, 51, 47, 39, 55, 60])
train, test = np.split(sales, [6])
print(train, test)
```

<details><summary>Answer</summary>

```text
[30 42 28 51 47 39] [55 60]
```

A list means cut positions: cut before position 6. 6 of 8 days is 75%.

</details>

### 11. Three equal parts?

*Someone asks for 3 equal parts of the 8 days.*

What happens?

```python
sales = np.array([30, 42, 28, 51, 47, 39, 55, 60])
print(np.split(sales, 3))
```

<details><summary>Answer</summary>

```text
ValueError: array split does not result in an equal division
```

8 ÷ 3 is not whole. With a number, `np.split` needs equal parts.

</details>

### 12. A new outlet

*A table of 2 outlets × 2 juices (cups sold). A third outlet opens.*

What does this print?

```python
tab = np.array([[30, 42],
                [28, 51]])
print(np.vstack([tab, np.array([[47, 39]])]))
```

<details><summary>Answer</summary>

```text
[[30 42]
 [28 51]
 [47 39]]
```

`vstack` adds the row underneath. The new row has 2 numbers, matching the 2 columns.

</details>

### 13. A new column

*Ratings arrive for the 2 outlets.*

What does this print?

```python
cups = np.array([[30], [28]])
rating = np.array([[4.5], [4.2]])
print(np.hstack([cups, rating]))
```

<details><summary>Answer</summary>

```text
[[30.   4.5]
 [28.   4.2]]
```

`hstack` adds a column; the rows match (2 and 2). The cups became floats: one type only.

</details>

## Core: Pandas

### 14. Ask by name

*The price of Orange juice, by name.*

What does this print?

```python
s = pd.Series([120, 90, 150], index=['Mango', 'Watermelon', 'Orange'], name='price')
print(s['Orange'])
```

<details><summary>Answer</summary>

```text
150
```

The index holds names, so we ask by name and get the value next to it.

</details>

### 15. A small menu table

*The menu as a DataFrame: its shape, the best seller's cups, and the average price.*

What does this print?

```python
df = pd.DataFrame({'juice': ['Mango', 'Watermelon', 'Orange', 'Lime'],
                   'price': [120, 90, 150, 60],
                   'sold': [35, 12, 8, 50]})
print(df.shape, df['sold'].max(), df['price'].mean())
```

<details><summary>Answer</summary>

```text
(4, 3) 50 105.0
```

4 rows, 3 columns. One column is a Series, so `max` and `mean` work on it.

</details>

## Challenge: put the tools together

### 16. Does the forecast hold?

*Split the 8 days 75 / 25 and compare the average sales of each part.*

What does this print?

```python
sales = np.array([30, 42, 28, 51, 47, 39, 55, 60])
train, test = np.split(sales, [6])
print(train.mean(), test.mean())
```

<details><summary>Answer</summary>

```text
39.5 57.5
```

The last two days sold far more than the first six. A forecast built only on the first six would guess too low: a reason to test on unseen days.

</details>

### 17. Revenue per outlet

*Cups sold of each juice at 2 outlets (rows), times the price of each juice: revenue per cell, then per outlet.*

What does this print?

```python
juices = np.array(["Mango", "Watermelon", "Orange", "Lime"])
price  = np.array([120, 90, 150, 60])
sold   = np.array([35, 12, 8, 50])
qty = np.array([[10, 5, 2, 8],
                [4, 6, 1, 12]])
print(qty * price)
print((qty * price).sum(axis=1))
```

<details><summary>Answer</summary>

```text
[[1200  450  300  480]
 [ 480  540  150  720]]
[2430 1890]
```

`(2, 4) * (4,)`: the price row stretches down (broadcasting). `sum(axis=1)` adds across each outlet's row. The same as `qty @ price`.

</details>

### 18. Two weeks, one total

*Cups sold per juice in week 1 and week 2. Stack them, then total per juice.*

What does this print?

```python
w1 = np.array([[30, 42, 28]])
w2 = np.array([[51, 47, 39]])
print(np.vstack([w1, w2]).sum(axis=0))
```

<details><summary>Answer</summary>

```text
[81 89 67]
```

`vstack` makes a `(2, 3)` table; `axis=0` adds down each column: one total per juice.

</details>

### 19. Fix a charge that does not fit

*A delivery charge per outlet, ₹5 and ₹8, written flat. Fix it with `reshape`.*

What does this print?

```python
qty = np.array([[10, 5, 2, 8],
                [4, 6, 1, 12]])
charge = np.array([5, 8]).reshape(-1, 1)
print(qty + charge)
```

<details><summary>Answer</summary>

```text
[[15 10  7 13]
 [12 14  9 20]]
```

Flat, `(2,)` against `(2, 4)` fails: 4 against 2. `reshape(-1, 1)` makes it a column `(2, 1)`: 4 against 1 stretches, 2 against 2 matches.

</details>

### 20. The first answer sets the type

*A 20% offer on juices that sold fewer than 20 cups, written as our own rule.*

What does this print?

```python
juices = np.array(["Mango", "Watermelon", "Orange", "Lime"])
price  = np.array([120, 90, 150, 60])
sold   = np.array([35, 12, 8, 50])
def offer(p, s):
    if s < 20:
        return p * 0.8
    return p

print(np.vectorize(offer)(price, sold))
```

<details><summary>Answer</summary>

```text
[120  72 120  60]
```

Watermelon (90) and Orange (150) get 20% off: 72.0 and 120.0. They print as whole numbers because `np.vectorize` takes the output type from the first answer, Mango's 120, an integer. Write `return p * 1.0` in the last line, or use `np.where(sold < 20, price * 0.8, price)`, to keep the decimals.

</details>

## Make your own

Ask the AI assistant in Colab: *"Give me two NumPy shapes at a time, 6 pairs, some that broadcast and some that do not. Do not show the answers."* Line each pair up from the right, decide, then run it. If the assistant and NumPy disagree, NumPy is right.
