# Class 8 · Practice

24 questions on today's tools: `pd.merge`, `.apply` and `groupby`. All on new data: a small gym chain. Each starts with the question someone in the business is asking. The bands go from warm-up to a **Challenge** band that joins several tools in one answer.

For each one: read the code, say the answer aloud, and only then open it. Every answer here was checked by running the code on the Pandas version that Colab has. You need `import pandas as pd` at the top.

In real work a table comes from a file, with `pd.read_csv`. Here the tables are small, so you type them.

Many questions use the three tables below. **Run this cell once, before the questions.** No question changes them: a question that changes a table types its own small one, or works on the new table that a merge gives back.

```python
members = pd.DataFrame({
    'member': ['M1', 'M2', 'M3', 'M4', 'M5'],
    'plan': ['Gold', 'Basic', 'Gold', 'Silver', 'Basic'],
    'city': ['Indore', 'Kochi', 'Indore', 'Kochi', 'Indore']})

visits = pd.DataFrame({
    'visit': ['V1', 'V2', 'V3', 'V4', 'V5', 'V6'],
    'member': ['M1', 'M2', 'M1', 'M3', 'M6', 'M2'],
    'slot': ['am', 'pm', 'pm', 'am', 'pm', 'pm'],
    'minutes': [60, 30, 40, 80, 20, 50]})

plans = pd.DataFrame({
    'plan': ['Basic', 'Silver', 'Gold'],
    'price': ['Rs 800', 'Rs 2,100', 'Rs 6,000'],
    'months': [1, 3, 12]})
```

- `members`: one row is one member, with the plan and the city.
- `visits`: one row is one visit to the gym: who came, in the morning (`am`) or the evening (`pm`), and for how many minutes.
- `plans`: one row is one plan. The price is text, as it often is in a real file. `months` says how long the plan runs.

Before you start, compare the `member` column of `members` and of `visits`. One visit is by a code that has no member record. Two members have no visit. Many answers below depend on these three codes.

## Warm-up: merge two tables

### 1. Only the matches

*The front desk lead asks: beside each visit, show the plan of the member who came.*

What does this print?

```python
m = pd.merge(visits, members, on='member', how='inner')
print(m[['visit', 'member', 'minutes', 'plan']])
```

<details><summary>Answer</summary>

```text
  visit member  minutes   plan
0    V1     M1       60   Gold
1    V2     M2       30  Basic
2    V3     M1       40   Gold
3    V4     M3       80   Gold
4    V6     M2       50  Basic
```

`pd.merge` matches the rows by the value in the shared column, `member`. `how='inner'` keeps only the codes found in **both** tables: M1, M2 and M3. Before: 6 visits. After: 5 rows, and each one has the plan beside it. Visit V5 is gone, because M6 is not in `members`. M4 and M5 are not here either: they never came. M1 came twice, so the Gold plan is written twice. The rows are numbered again, 0 to 4.

</details>

### 2. Do not lose a visit

*The operations lead asks: keep every visit, even when we have no record of the member. For how many visits do we know the plan?*

What does this print?

```python
m = pd.merge(visits, members, on='member', how='left')
print(m[['visit', 'member', 'plan', 'city']])
print(len(m), m['plan'].count())
```

<details><summary>Answer</summary>

```text
  visit member   plan    city
0    V1     M1   Gold  Indore
1    V2     M2  Basic   Kochi
2    V3     M1   Gold  Indore
3    V4     M3   Gold  Indore
4    V5     M6    NaN     NaN
5    V6     M2  Basic   Kochi
6 5
```

`how='left'` keeps **every row of the left table**, here `visits`. Before: 6 visits with 4 columns. After: the same 6 visits, with `plan` and `city` added from `members`. Five visits find their member. V5 does not: M6 is not in `members`. So its `plan` and `city` are NaN, an empty cell. `len` counts all 6 rows. `count()` counts only the filled cells: 5. The gap between the two numbers is the number of visits with no member record.

</details>

### 3. Everything from both sides

*The audit team asks: one list with every member code we have, from either table. Who came without a record? Who has a record but never came?*

What does this print?

```python
m = pd.merge(visits, members, on='member', how='outer')
print(m[['member', 'visit', 'minutes', 'plan']])
```

<details><summary>Answer</summary>

```text
  member visit  minutes    plan
0     M1    V1     60.0    Gold
1     M1    V3     40.0    Gold
2     M2    V2     30.0   Basic
3     M2    V6     50.0   Basic
4     M3    V4     80.0    Gold
5     M4   NaN      NaN  Silver
6     M5   NaN      NaN   Basic
7     M6    V5     20.0     NaN
```

`how='outer'` keeps every code from **either** table: M1 to M6. That gives 8 rows: the 5 matches, M4 and M5 (a record, but no visit), and M6 (a visit, but no record). Where one side has nothing to give, its columns are NaN. M4 and M5 have no visit and no minutes. M6 has no plan. Look at `minutes`: it now shows `60.0`. A column that holds an empty cell becomes a decimal column. The rows come out in the order of the key, M1 to M6.

</details>

### 4. Four joins, four sizes

*The finance lead asks: who paid this month? Who did not? Is there a payment we cannot place? An analyst tries all four joins and counts the rows.*

What does this print?

```python
pay = pd.DataFrame({'member': ['M2', 'M4', 'M5', 'M7'],
                    'paid': [800, 2100, 800, 500]})
for how in ['inner', 'left', 'right', 'outer']:
    m = pd.merge(members, pay, on='member', how=how)
    print(how, len(m))
```

<details><summary>Answer</summary>

```text
inner 3
left 5
right 4
outer 6
```

The left table is `members`: M1 to M5. The right table is `pay`: M2, M4, M5, M7. Three codes are in both: M2, M4 and M5. `inner` keeps only those: 3 rows. `left` keeps every member: 5 rows, and M1 and M3 get NaN for `paid`. They have not paid. `right` keeps every payment: 4 rows, and M7 gets NaN for the plan and the city. `outer` keeps every code from either side: 3 + 2 + 1 = 6. To pick a join, ask: which rows am I not ready to lose?

</details>

### 5. The key has two names

*The front desk lead asks: how many guest passes does each member get? The passes are in another table, and there the plan column is called `plan_name`.*

What does this print?

```python
perks = pd.DataFrame({'plan_name': ['Basic', 'Silver', 'Gold'],
                      'passes': [0, 2, 5]})
m = pd.merge(members, perks, left_on='plan',
             right_on='plan_name', how='left')
print(m.shape)
print(m[['member', 'plan', 'plan_name', 'passes']])
print(m['passes'].sum())
```

<details><summary>Answer</summary>

```text
(5, 5)
  member    plan plan_name  passes
0     M1    Gold      Gold       5
1     M2   Basic     Basic       0
2     M3    Gold      Gold       5
3     M4  Silver    Silver       2
4     M5   Basic     Basic       0
12
```

The key is called `plan` in the left table and `plan_name` in the right one. So we name both: `left_on` and `right_on`. Before: `members` has 3 columns and `perks` has 2. After: 5 rows and 3 + 2 = 5 columns. Both key columns are kept, because their names are different. They say the same thing in every row. (With `on=`, the shared column appears only once.) Each member gets the passes of the plan: 5 + 0 + 5 + 2 + 0 = 12.

</details>

### 6. A key that repeats

*The finance lead asks: what do our 5 members pay in all? The price table has Gold twice: an old price and a new one. Nobody removed the old row.*

What does this print?

```python
rates = pd.DataFrame({'plan': ['Basic', 'Silver', 'Gold', 'Gold'],
                      'price': [800, 2100, 5000, 6000]})
m = pd.merge(members, rates, on='plan', how='left')
print(len(members), len(m))
print(m['price'].sum())
print(rates['plan'].duplicated().sum())
```

<details><summary>Answer</summary>

```text
5 7
25700
1
```

A merge matches each left row with **every** right row that has the same key. Gold is in `rates` twice. So each Gold member (M1 and M3) comes out twice: once with 5000 and once with 6000. Before: 5 members. After: 7 rows. The total is now 25700. The real total, with only the new Gold price, is 6000 + 800 + 6000 + 2100 + 800 = 15700. There was no error and no warning. The last line is the check to run **before** a merge: `duplicated()` on the key of the right table. It says that 1 row repeats an earlier plan.

</details>

## Core: apply

### 7. A function for one value

*The health team asks: at most 60 minutes of one visit count towards the weekly goal. How many minutes count for each visit, and in all?*

What does this print?

```python
def capped(minutes):
    return min(minutes, 60)

counted = visits['minutes'].apply(capped)
print(counted)
print(counted.sum(), visits['minutes'].sum())
```

<details><summary>Answer</summary>

```text
0    60
1    30
2    40
3    60
4    20
5    50
Name: minutes, dtype: int64
260 280
```

`.apply(capped)` calls the function once for each value: 6 calls. `min(minutes, 60)` gives the smaller of the two numbers. So 80 becomes 60, and the other visits stay as they are. The answers come back as a new Series, with the same labels. The counted minutes add up to 260. `visits` itself is not changed: its minutes still add up to 280. Note that we write `capped`, not `capped()`. We hand over the function, and Pandas calls it.

</details>

### 8. Text to a number

*The finance lead asks: what do the three plans cost together, and what is the highest price? The prices are text like `Rs 2,100`.*

What does this print?

```python
def to_number(price):
    price = price.replace('Rs ', '').replace(',', '')
    return int(price)

print(plans['price'].sum())
print(to_number('Rs 2,100'))
cost = plans['price'].apply(to_number)
print(cost.sum(), cost.max())
```

<details><summary>Answer</summary>

```text
Rs 800Rs 2,100Rs 6,000
2100
8900 6000
```

The first print shows the problem. The prices are text, and `sum()` on text glues the pieces together. The function fixes **one** price: `'Rs 2,100'` becomes `'2,100'`, then `'2100'`, then the number 2100. `.apply(to_number)` runs it on every price: 800, 2100, 6000. Now the maths works: the sum is 8900 and the largest is 6000. Before: a column of text. After: a column of numbers, kept in `cost`. `plans` is not changed.

</details>

### 9. A function for one row

*The operations lead asks: in each branch, how many people does one trainer look after?*

What does this print?

```python
branches = pd.DataFrame({'branch': ['B1', 'B2', 'B3'],
                         'people': [150, 90, 200],
                         'trainers': [5, 3, 4]})

def load(row):
    return row['people'] / row['trainers']

branches['per_trainer'] = branches.apply(load, axis=1)
print(branches)
```

<details><summary>Answer</summary>

```text
  branch  people  trainers  per_trainer
0     B1     150         5         30.0
1     B2      90         3         30.0
2     B3     200         4         50.0
```

The rule needs **two values from the same row**: the people and the trainers. So the function takes a whole row, and `axis=1` tells `.apply` to go row by row: 3 calls. Inside the function, `row['people']` picks one value by its column name. 150 / 5 = 30, 90 / 3 = 30, 200 / 4 = 50. Before: 3 columns. After: 4 columns, with `per_trainer` at the end. A division gives decimals, so we see `30.0`. B3 has the most people for each trainer.

</details>

### 10. Do we need the function?

*The purchase team asks: what did we spend on each kind of equipment, and in all? An analyst writes a row function. A friend says: you do not need one.*

What does this print?

```python
gear = pd.DataFrame({'item': ['G1', 'G2', 'G3'],
                     'price': [500, 2000, 300],
                     'qty': [4, 1, 10]})

def cost(row):
    return row['price'] * row['qty']

slow = gear.apply(cost, axis=1)
fast = gear['price'] * gear['qty']
print(fast)
print((slow == fast).sum(), fast.sum())
```

<details><summary>Answer</summary>

```text
0    2000
1    2000
2    3000
dtype: int64
3 7000
```

Both ways give the same three numbers: 500 * 4, 2000 * 1 and 300 * 10. `slow == fast` is True in all 3 rows, and True counts as 1, so the sum is 3. The total spend is 7000. The row function calls `cost` once per row. The column maths multiplies the two whole columns in one step. It is shorter, and much faster on a big table. So when the rule is plain arithmetic, use column maths. Keep `.apply` for rules that need Python, like `if` and `else`.

</details>

### 11. A rule with if and else

*The retention team asks: call a visit "long" when it is 60 minutes or more, and "short" otherwise. How many of each?*

What does this print?

```python
def kind(minutes):
    if minutes >= 60:
        return 'long'
    else:
        return 'short'

label = visits['minutes'].apply(kind)
print(label.value_counts())
```

<details><summary>Answer</summary>

```text
minutes
short    4
long     2
Name: count, dtype: int64
```

This rule needs an `if`, so a function is the right tool. `.apply(kind)` calls it once per visit. The minutes are 60, 30, 40, 80, 20, 50. Only 60 and 80 pass the test. Exactly 60 counts as long, because `>=` means "60 or more". So we get 2 long and 4 short. `value_counts()` counts each word, largest first. The word `minutes` on top is the name of the column we started from.

</details>

## Core: groupby

### 12. A total per member

*The fitness coach asks: how many minutes did each member train this week?*

What does this print?

```python
total = visits.groupby('member')['minutes'].sum()
print(total)
print(total.sum())
```

<details><summary>Answer</summary>

```text
member
M1    100
M2     80
M3     80
M6     20
Name: minutes, dtype: int64
280
```

Three steps. Split: the rows with the same member go together. M1 has 60 and 40. M2 has 30 and 50. M3 has 80. M6 has 20. Apply: `sum()` adds each group. Combine: one row per member. Before: 6 rows, one per visit. After: 4 rows, one per member, and the member codes are the labels. The group totals add up to the total of the whole column: 280. Nothing is lost and nothing is counted twice.

</details>

### 13. An average per group, sorted

*The studio manager asks: which kind of class pulls the most people on average?*

What does this print?

```python
classes = pd.DataFrame({
    'kind': ['Yoga', 'Zumba', 'Yoga', 'Spin', 'Zumba', 'Yoga'],
    'people': [10, 30, 20, 40, 20, 30]})
avg = classes.groupby('kind')['people'].mean()
print(avg.sort_values(ascending=False))
```

<details><summary>Answer</summary>

```text
kind
Spin     40.0
Zumba    25.0
Yoga     20.0
Name: people, dtype: float64
```

Yoga has 10, 20 and 30: the average is 20. Zumba has 30 and 20: the average is 25. Spin has one class with 40 people, so its average is 40. The result of a groupby is a Series, so `sort_values` works on it: largest first. Spin is on top. But look again: Spin ran only once. An average of one class is not a pattern yet. Ask for the count before you add more Spin classes.

</details>

### 14. How many rows in each group

*The operations lead asks: how many visits come in the morning (`am`) and how many in the evening (`pm`)? That decides the staff for each shift.*

What does this print?

```python
n = visits.groupby('slot')['visit'].count()
print(n)
print(n.sum(), len(visits))
```

<details><summary>Answer</summary>

```text
slot
am    2
pm    4
Name: visit, dtype: int64
6 6
```

`count()` says how many values each group has. It does not add anything, so it works on a text column too. Two visits are `am` and four are `pm`. Every row is in exactly one group, so the counts add up to the number of rows: 2 + 4 = 6. Counted in visits, the evenings are twice as busy.

</details>

### 15. Two summaries at once

*The operations lead asks: for each shift, the total minutes and the average visit. Are the mornings and the evenings the same?*

What does this print?

```python
print(visits.groupby('slot')['minutes'].agg(['sum', 'mean']))
```

<details><summary>Answer</summary>

```text
      sum  mean
slot
am    140  70.0
pm    140  35.0
```

`.agg` gives several answers for each group. The result is a small table: one row per group, one column per summary. Morning: 60 + 80 = 140, and 140 / 2 = 70. Evening: 30 + 40 + 20 + 50 = 140, and 140 / 4 = 35. The totals are the same, but the stories are not. Mornings have few, long visits. Evenings have many short ones. One summary alone can hide that.

</details>

### 16. A Series or a DataFrame?

*The head trainer asks: for trainer T2, the average number of sessions and the average stars. An analyst builds two results and reads one value from each.*

What does this print?

```python
pt = pd.DataFrame({'trainer': ['T1', 'T2', 'T1', 'T2'],
                   'sessions': [10, 20, 30, 40],
                   'stars': [4, 3, 5, 4]})
one = pt.groupby('trainer')['sessions'].mean()
two = pt.groupby('trainer')[['sessions', 'stars']].mean()
print(one.shape, two.shape)
print(one.loc['T2'], two.loc['T2', 'stars'])
```

<details><summary>Answer</summary>

```text
(2,) (2, 2)
30.0 3.5
```

One column in the brackets gives a **Series**: one value per trainer, shape `(2,)`. A list of two columns gives a **DataFrame**: 2 rows and 2 columns. In both, the trainer codes are the labels. From a Series, one label is enough: `one.loc['T2']` is (20 + 40) / 2 = 30. From a DataFrame you give the row label and the column name: `two.loc['T2', 'stars']` is (3 + 4) / 2 = 3.5.

</details>

### 17. Keep some groups: a mask

*The retention team asks: which members came more than once this week? They get a "regular" badge.*

What does this print?

```python
n = visits.groupby('member')['visit'].count()
print(n[n > 1])
print(len(n), len(n[n > 1]))
```

<details><summary>Answer</summary>

```text
member
M1    2
M2    2
Name: visit, dtype: int64
4 2
```

First the count per member: M1 2, M2 2, M3 1, M6 1. That is a Series with 4 rows. `n > 1` is True or False for each member. Inside the brackets it keeps the True ones: M1 and M2. This is the same mask filter you use on any Series. Here one row is one group, not one visit. Before the mask: 4 members. After: 2.

</details>

### 18. Keep some groups: filter

*The fitness coach asks: show me every visit of the members who trained 100 minutes or more this week.*

What does this print?

```python
keen = visits.groupby('member').filter(
    lambda g: g['minutes'].sum() >= 100)
print(keen[['visit', 'member', 'minutes']])
print(len(visits), len(keen))
```

<details><summary>Answer</summary>

```text
  visit member  minutes
0    V1     M1       60
2    V3     M1       40
6 2
```

`.filter` tests each group and keeps or drops the **whole group**. `g` is the small table of one member, and the test adds its minutes. M1: 60 + 40 = 100, True. M2: 80. M3: 80. M6: 20. All three are False. So only the rows of M1 stay. Before: 6 rows. After: 2 rows, with their old labels 0 and 2. The result is not a summary. It is a table of visits, with the same columns as before. Compare with the question before this one: a mask on the grouped result gives one row per group; `.filter` gives back the original rows.

</details>

## Challenge: put the tools together

### 19. Group by a column from the other table

*The city heads ask: how many minutes of gym time did each city use this week? The city is in `members`. The minutes are in `visits`.*

What does this print?

```python
m = pd.merge(visits, members, on='member', how='inner')
print(m.groupby('city')['minutes'].sum())
print(m['minutes'].sum(), visits['minutes'].sum())
```

<details><summary>Answer</summary>

```text
city
Indore    180
Kochi      80
Name: minutes, dtype: int64
260 280
```

The minutes and the city are in different tables, so first a merge on `member`. Each visit row now has its city. Then a groupby on `city`, a column that came from the right table. Indore: M1 (60 + 40) and M3 (80) give 180. Kochi: M2 (30 + 50) gives 80. Now the last line. The merged table has 260 minutes, but `visits` has 280. The inner join dropped V5, because M6 has no record. Those 20 minutes belong to no city. A total after a merge can be smaller than the real total. Compare the two before you report a number.

</details>

### 20. Clean, compute, then group

*The pricing team asks: what does a member pay per month, on average, in each city? The plan price is text, and one plan runs for 1, 3 or 12 months.*

What does this print?

```python
m = pd.merge(members, plans, on='plan', how='left')
m['price'] = m['price'].apply(
    lambda p: int(p.replace('Rs ', '').replace(',', '')))
m['per_month'] = m['price'] / m['months']
print(m[['member', 'city', 'price', 'months', 'per_month']])
print(m.groupby('city')['per_month'].mean())
```

<details><summary>Answer</summary>

```text
  member    city  price  months  per_month
0     M1  Indore   6000      12      500.0
1     M2   Kochi    800       1      800.0
2     M3  Indore   6000      12      500.0
3     M4   Kochi   2100       3      700.0
4     M5  Indore    800       1      800.0
city
Indore    600.0
Kochi     750.0
Name: per_month, dtype: float64
```

Four steps. Merge: each member gets the price and the months of the plan. That is 5 rows and 5 columns. Clean: the `lambda` is a short function. It turns `'Rs 6,000'` into 6000, and `.apply` runs it on every price. Compute: the price divided by the months, with plain column maths. Now the table has 6 columns. Gold is 6000 / 12 = 500, Silver is 2100 / 3 = 700, Basic is 800 / 1 = 800. Group: Indore has 500, 500 and 800, so the average is 600. Kochi has 800 and 700, so the average is 750. The plan with the highest price is the cheapest per month.

</details>

### 21. Too few to trust

*The head trainer asks: which trainer has the best average rating? Be careful: one trainer has only one rating.*

What does this print?

```python
fb = pd.DataFrame({
    'trainer': ['T1', 'T2', 'T1', 'T3', 'T2', 'T1'],
    'stars': [4, 3, 5, 5, 4, 3]})
print(fb.groupby('trainer')['stars'].agg(['mean', 'count']))
ok = fb.groupby('trainer').filter(lambda g: len(g) >= 2)
print(len(fb), len(ok))
print(ok.groupby('trainer')['stars'].mean())
```

<details><summary>Answer</summary>

```text
         mean  count
trainer
T1        4.0      3
T2        3.5      2
T3        5.0      1
6 5
trainer
T1    4.0
T2    3.5
Name: stars, dtype: float64
```

First the average, with the count beside it. T3 looks best with 5.0. But that is one rating. `.filter` keeps a trainer only if the group has 2 rows or more. T3 is dropped: 6 rows become 5. Then the same groupby on the smaller table: T1 has (4 + 5 + 3) / 3 = 4.0 and T2 has (3 + 4) / 2 = 3.5. Among the trainers with enough ratings, T1 is the best. Read the count before you believe an average.

</details>

### 22. Members who never came

*The retention team asks: for each plan, how long is an average visit, and how many visits is that average made of? Keep every member, also the ones who never came.*

What does this print?

```python
m = pd.merge(members, visits, on='member', how='left')
print(len(m))
print(m.groupby('plan')['minutes'].agg(['mean', 'count']))
```

<details><summary>Answer</summary>

```text
7
        mean  count
plan
Basic   40.0      2
Gold    60.0      3
Silver   NaN      0
```

The left table is `members`, so every member stays. M1 and M2 came twice, so they get two rows each. M3 came once. M4 and M5 never came: they stay, with NaN for the visit and the minutes. That is 2 + 2 + 1 + 1 + 1 = 7 rows. Now the groupby. Basic has M2 (30 and 50) and M5 (NaN). `mean()` skips the empty cell: 80 / 2 = 40. `count()` counts only the filled cells: 2. Gold has 60, 40 and 80: the average is 60, from 3 visits. Silver has only M4, who never came. There is nothing to average, so the mean is NaN and the count is 0. A count of 0 says: this plan has a member, but no visit.

</details>

### 23. Three tables, two merges

*The sales lead asks: beside each visit, show the price of the member's plan. Then a new analyst tries a shortcut: `visits` and `plans` in one merge.*

What happens?

```python
a = pd.merge(visits, members, on='member', how='left')
b = pd.merge(a, plans, on='plan', how='left')
print(b.shape)
print(b[['visit', 'member', 'plan', 'price']])
c = pd.merge(visits, plans, on='plan', how='left')
```

<details><summary>Answer</summary>

```text
(6, 8)
  visit member   plan     price
0    V1     M1   Gold  Rs 6,000
1    V2     M2  Basic    Rs 800
2    V3     M1   Gold  Rs 6,000
3    V4     M3   Gold  Rs 6,000
4    V5     M6    NaN       NaN
5    V6     M2  Basic    Rs 800
KeyError: 'plan'
```

`visits` has no plan and no price. `members` knows the plan. `plans` knows the price. So we need two merges. The first adds `plan` and `city` to each visit: 4 + 2 = 6 columns. The second adds `price` and `months`: 8 columns. The rows stay 6, because both are left joins and no key repeats on the right side. V5 has no member record, so its plan is NaN. A NaN plan finds no price, so the price is NaN too. One gap in the first merge travels into the second. The last line is the shortcut, and it stops with a KeyError. `visits` has no column called `plan`, so there is nothing to match on. A merge needs the key in **both** tables.

</details>

### 24. Your own summary for each group

*The growth team asks: is each city growing or getting smaller? Take the members who joined, minus the members who quit, over two months.*

What does this print?

```python
moves = pd.DataFrame({'city': ['Indore', 'Kochi', 'Indore', 'Kochi'],
                      'joined': [30, 20, 50, 10],
                      'quit': [10, 25, 20, 15]})

def net(group):
    return group['joined'].sum() - group['quit'].sum()

both = moves.groupby('city')[['joined', 'quit']]
print(both.apply(net))
print(both.sum())
```

<details><summary>Answer</summary>

```text
city
Indore    50
Kochi    -10
dtype: int64
        joined  quit
city
Indore      80    30
Kochi       30    40
```

No ready summary gives "joined minus quit". So we write a function for **one group**. `group` is the small table of one city. We pick the two columns first, with `[['joined', 'quit']]`. Then `.apply(net)` runs the function once per city. Indore: 30 + 50 = 80 joined and 10 + 20 = 30 quit, so 80 - 30 = 50. Kochi: 30 joined and 40 quit, so -10. Kochi is getting smaller. The second print shows the sums that the function used: one row per city, one column per column. Subtract its two columns and you get the same answer, without a function.

</details>

## Make your own

Ask the AI assistant in Colab: *"Make two small Pandas DataFrames for a gym: 5 members (a code, a plan, a city) and 7 visits (a visit code, a member code, minutes). Let one visit have a member code that is not in the first table, and let one member have no visit. Then ask me 5 questions that use only pd.merge with how=, .apply with a def function, and groupby with sum, mean, count, .agg and .filter. Do not show the answers."* Say each answer aloud, then run the code. If the assistant and Pandas disagree, Pandas is right.
