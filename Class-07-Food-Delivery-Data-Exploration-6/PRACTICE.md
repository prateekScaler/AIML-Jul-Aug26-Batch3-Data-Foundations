# Class 7 · Practice

24 questions on today's Pandas tools, all on new data: the trip list of a bike-taxi app. Each starts with the question someone in the business is asking. The bands go from warm-up to a **Challenge** band that joins several tools in one answer.

For each one: read the code, say the answer aloud, and only then open it. Every answer here was checked by running the code on the Pandas version that Colab has. You need `import pandas as pd` at the top.

In real work a table comes from a file, with `pd.read_csv`. Here the tables are small, so you type them.

Many questions use the trip list below. **Run this cell once, before the questions.** No question changes `trips`: a question that changes a table types its own small one.

```python
trips = pd.DataFrame({
    'trip': ['T1', 'T2', 'T3', 'T4', 'T5', 'T6'],
    'area': ['Station', 'Mall', 'Station', 'Airport', 'Mall', 'Station'],
    'fare': ['Rs 60', 'Rs 40', 'Rs 80', 'Rs 270', 'Rs 50', 'Rs 100'],
    'km': [4, 2, 6, 25, 3, 8],
    'rating': ['4.5/5', '4.0/5', '3.0/5', 'none', '5.0/5', '2.5/5']})
```

One row is one trip. The fare and the rating are text, as they often are in a real file. One trip has no rating.

## Warm-up: clean a column and count values

### 1. Cut the text

*The finance lead asks: what are the cheapest and the costliest fares today? An analyst cuts the "Rs " off and asks Pandas.*

What does this print?

```python
fare = trips['fare'].str[3:]
print(fare[0])
print(fare.min(), fare.max())
```

<details><summary>Answer</summary>

```text
60
100 80
```

`.str[3:]` cuts the first 3 characters (`R`, `s` and the space) from every row, so `'Rs 60'` becomes `'60'`. But `'60'` is still text. Text is compared character by character, like words in a dictionary. `'100'` starts with `1`, so it comes out as the "smallest". `'80'` starts with `8`, so it comes out as the "largest". The real answers are 40 and 270. Convert to numbers before you compare.

</details>

### 2. A dash in the sheet

*The operations lead asks: how long did riders wait for a bike? The longest wait, and the total. One driver wrote a dash.*

What does this print?

```python
wait = pd.Series(['5m', '12m', '-', '3m'])
mins = pd.to_numeric(wait.str.strip('m'), errors='coerce')
print(mins)
print(mins.max(), mins.sum())
```

<details><summary>Answer</summary>

```text
0     5.0
1    12.0
2     NaN
3     3.0
dtype: float64
12.0 20.0
```

Two steps. `.str.strip('m')` removes the `m` from the ends of every value: `'12m'` becomes `'12'`. Then `pd.to_numeric` turns the text into numbers. The dash cannot become a number. With `errors='coerce'` it becomes NaN, an empty cell, and the code does not stop. Now the maths is right: the longest wait is 12, and the total is 5 + 12 + 3 = 20. `max()` and `sum()` skip the empty cell.

</details>

### 3. A new column

*The pricing team asks: how much does a rider pay per km on each trip?*

What does this print?

```python
day = pd.DataFrame({'trip': ['T1', 'T2', 'T3'],
                    'fare': [60, 90, 200],
                    'km': [4, 6, 20]})
day['per_km'] = day['fare'] / day['km']
print(day)
```

<details><summary>Answer</summary>

```text
  trip  fare  km  per_km
0   T1    60   4    15.0
1   T2    90   6    15.0
2   T3   200  20    10.0
```

Assigning to a name that is not in the table yet makes a new column, at the end. The division runs row by row: 60 / 4, 90 / 6, 200 / 20. A division gives decimals, so we see `15.0`. The longest trip has the highest fare but the lowest price per km.

</details>

### 4. A True / False column

*The safety team asks: how many trips today were long, 5 km or more?*

What does this print?

```python
t = pd.DataFrame({'trip': ['T1', 'T2', 'T3', 'T4'],
                  'km': [4, 5, 12, 2]})
t['long'] = t['km'] >= 5
print(t)
print(t['long'].sum())
```

<details><summary>Answer</summary>

```text
  trip  km   long
0   T1   4  False
1   T2   5   True
2   T3  12   True
3   T4   2  False
2
```

The comparison gives True or False for every row, and we save it as a column. T2 is exactly 5 km. `>=` means "5 or more", so it is True. True counts as 1 and False as 0, so `sum()` counts the long trips: 2.

</details>

### 5. Count the areas

*The city team asks: from how many areas did trips start today, and which two areas are the busiest?*

What does this print?

```python
print(trips['area'].nunique())
print(trips['area'].value_counts().head(2))
```

<details><summary>Answer</summary>

```text
3
area
Station    3
Mall       2
Name: count, dtype: int64
```

`nunique()` counts the different values: Station, Mall, Airport. `value_counts()` counts how many times each value appears, largest first. `head(2)` keeps the first two lines of that answer. The word `area` on top is the name of the column we counted.

</details>

## Core: a row and a column

### 6. A cell by position

*A support agent asks: what did the last trip cost? And show me the area and the fare of the first two trips.*

What does this print?

```python
print(trips.iloc[-1, 2])
print(trips.iloc[0:2, 1:3])
```

<details><summary>Answer</summary>

```text
Rs 100
      area   fare
0  Station  Rs 60
1     Mall  Rs 40
```

`iloc` takes positions: the row first, then the column. Columns are counted from 0: `trip` 0, `area` 1, `fare` 2, `km` 3, `rating` 4. `-1` is the last row and column 2 is the fare: `Rs 100`. A slice on both sides gives a small table: rows 0 and 1, columns 1 and 2. The end of a slice is left out, as in NumPy.

</details>

### 7. A cell by name

*A rider calls about trip T4. The support agent asks: how many km was it? Then: show the area and the fare of T2 and T5.*

What does this print?

```python
by_trip = trips.set_index('trip')
print(by_trip.loc['T4', 'km'])
print(by_trip.loc[['T2', 'T5'], ['area', 'fare']])
```

<details><summary>Answer</summary>

```text
25
      area   fare
trip
T2    Mall  Rs 40
T5    Mall  Rs 50
```

`set_index('trip')` makes the trip codes the row labels. `loc` takes names: the row label first, then the column name. One label and one name give one cell: 25. A list of labels and a list of names give a small table: 2 rows, 2 columns. `trips` itself is not changed: we kept the new table as `by_trip`.

</details>

### 8. A name and a position

*A new agent mixes the two tools: a label for the row, a position for the column. Does it work?*

What happens?

```python
print(trips.loc[0, 'fare'])
print(trips.loc[0, 2])
```

<details><summary>Answer</summary>

```text
Rs 60
KeyError: 2
```

The first line works. The rows of `trips` are labelled 0 to 5, so `0` is a real label, and `fare` is a real column name. The second line stops with a KeyError. `loc` wants names on both sides, and no column is named `2`. For positions use `iloc`: `trips.iloc[0, 2]` gives `Rs 60` too. A KeyError from `loc` means: no such label.

</details>

### 9. Fix two cells

*The support team asks: T2 should cost 70, not 90. And T1 was 5 km, not 4. Fix the two cells.*

What does this print?

```python
log = pd.DataFrame({'trip': ['T1', 'T2', 'T3'],
                    'fare': [60, 90, 200],
                    'km': [4, 6, 20]})
log = log.set_index('trip')
log.loc['T2', 'fare'] = 70
log.iloc[0, 1] = 5
print(log)
```

<details><summary>Answer</summary>

```text
      fare  km
trip
T1      60   5
T2      70   6
T3     200  20
```

An address on the left of `=` changes that cell. `loc['T2', 'fare']` is the row labelled T2 and the column named fare: 90 becomes 70. Now the trap. After `set_index`, `trip` is not a column any more. So the columns are counted again: `fare` is 0 and `km` is 1. `iloc[0, 1]` is the first row and the `km` column: 4 becomes 5. Nothing else moved.

</details>

### 10. One rule, many rows

*The pricing team asks: from today every Airport trip has one fixed fare, Rs 300. Change the sheet. What is the new total?*

What does this print?

```python
t = pd.DataFrame({'trip': ['T1', 'T2', 'T3', 'T4'],
                  'area': ['Mall', 'Airport', 'Station', 'Airport'],
                  'fare': [50, 270, 80, 320]})
t.loc[t['area'] == 'Airport', 'fare'] = 300
print(t)
print(t['fare'].sum())
```

<details><summary>Answer</summary>

```text
  trip     area  fare
0   T1     Mall    50
1   T2  Airport   300
2   T3  Station    80
3   T4  Airport   300
730
```

The condition `t['area'] == 'Airport'` is True for T2 and T4. `loc` changes the fare only in those rows: 270 goes up to 300, and 320 comes down to 300. The other rows keep their fares. The new total is 50 + 300 + 80 + 300 = 730. One line changed every matching row. No loop.

</details>

## Core: joining tables and duplicates

### 11. Two sheets, one table

*The manager asks: put the morning trips and the evening trips in one table. Then show me the fare in row 0.*

What does this print?

```python
am = pd.DataFrame({'trip': ['T1', 'T2', 'T3'],
                   'fare': [60, 40, 80]})
pm = pd.DataFrame({'trip': ['T4', 'T5'],
                   'fare': [270, 50]})
day = pd.concat([am, pm])
print(day)
print(day.loc[0, 'fare'])
```

<details><summary>Answer</summary>

```text
  trip  fare
0   T1    60
1   T2    40
2   T3    80
0   T4   270
1   T5    50
0     60
0    270
Name: fare, dtype: int64
```

`pd.concat` puts the second table below the first: 3 + 2 = 5 rows. But each table brings its own labels, so the labels are 0, 1, 2, 0, 1. Two rows are called 0. `loc[0, 'fare']` finds both: T1 from the morning and T4 from the evening. We asked for one fare and got two. The next question fixes this.

</details>

### 12. Number the rows again

*The manager asks: join them again, with the rows numbered 0, 1, 2, 3. The evening sheet has its columns in another order. Does that matter?*

What does this print?

```python
am = pd.DataFrame({'trip': ['T1', 'T2'],
                   'fare': [60, 40]})
pm = pd.DataFrame({'fare': [270, 50],
                   'trip': ['T4', 'T5']})
day = pd.concat([am, pm], ignore_index=True)
print(day)
print(day.loc[3, 'fare'])
```

<details><summary>Answer</summary>

```text
  trip  fare
0   T1    60
1   T2    40
2   T4   270
3   T5    50
50
```

`ignore_index=True` numbers the rows again: 0 to 3. Each label is used once, so `loc[3, 'fare']` gives one value: 50. And the order of the columns does not matter. Columns are matched by **name**, not by position. In `pm` the fare comes first, but each fare still lands in the `fare` column. The column order of the first table is kept.

</details>

### 13. Beside, or below?

*The manager asks: the tips are on a separate sheet, in the same row order. Put them beside the fares. And what if I forget `axis=1`?*

What does this print?

```python
fares = pd.DataFrame({'trip': ['T1', 'T2', 'T3'],
                      'fare': [60, 40, 80]})
tips = pd.DataFrame({'tip': [10, 0, 20]})
print(pd.concat([fares, tips], axis=1).shape)
print(pd.concat([fares, tips]).shape)
```

<details><summary>Answer</summary>

```text
(3, 3)
(6, 3)
```

`axis=1` means beside. The rows are matched by their labels: 0 with 0, 1 with 1. So we get 3 rows and 3 columns: `trip`, `fare`, `tip`. Without `axis=1` the second table goes below: 3 + 3 = 6 rows. There are still 3 columns, but the fares rows have no tip, and the tips rows have no trip and no fare. Those cells are empty (NaN). A table with too many rows and many empty cells often means a forgotten `axis=1`.

</details>

### 14. Is this row a repeat?

*The billing team asks: a driver uploaded part of the sheet twice. Which rows are repeats? And how many rows are part of a repeat at all?*

What does this print?

```python
rides = pd.DataFrame({
    'trip': ['T1', 'T2', 'T2', 'T3', 'T1'],
    'area': ['Station', 'Mall', 'Mall', 'Airport', 'Station'],
    'fare': [60, 40, 40, 270, 65]})
print(rides.duplicated())
print(rides.duplicated(keep=False).sum())
```

<details><summary>Answer</summary>

```text
0    False
1    False
2     True
3    False
4    False
dtype: bool
2
```

`duplicated()` gives True for a row that repeats an **earlier** row in every column. Row 2 is the same as row 1: True. Row 1 is False: the first copy is not a repeat. Row 4 is T1 again, but its fare is 65, not 60. One column is different, so it is a different row. `keep=False` marks **every** copy, the first one too: rows 1 and 2. True counts as 1, so the sum is 2.

</details>

### 15. Keep the newest copy

*The billing team asks: T1 was uploaded again with a corrected fare. Keep one row per trip: the newest one.*

What does this print?

```python
rides = pd.DataFrame({'trip': ['T1', 'T2', 'T3', 'T1'],
                      'fare': [60, 40, 270, 65]})
print(rides.drop_duplicates().shape)
print(rides.drop_duplicates(subset=['trip'], keep='last'))
```

<details><summary>Answer</summary>

```text
(4, 2)
  trip  fare
1   T2    40
2   T3   270
3   T1    65
```

The first line compares whole rows. No two rows are the same in every column (60 and 65 are different), so nothing is removed: 4 rows. `subset=['trip']` looks only at the trip code. Now the two T1 rows are repeats. `keep='last'` keeps the last copy, with the corrected fare of 65, and removes the first one. The rows keep their old labels: 1, 2, 3.

</details>

## Core: totals and sorting

### 16. An empty cell

*The quality team asks: how many trips were rated, and what is the average rating?*

What does this print?

```python
stars = pd.to_numeric(trips['rating'].str[:-2], errors='coerce')
print(len(stars), stars.count())
print(stars.sum(), stars.mean())
```

<details><summary>Answer</summary>

```text
6 5
19.0 3.8
```

One rating is `none`. `.str[:-2]` cuts the last two characters of every value: `'4.5/5'` becomes `'4.5'`, and `'none'` becomes `'no'`. `'no'` is not a number, so it becomes NaN, an empty cell. `len` counts all 6 rows. `count()` counts only the cells that hold a value: 5. `sum()` and `mean()` skip the empty cell too: 19 / 5 = 3.8. The mean does not divide by 6.

</details>

### 17. A summary table

*The manager asks: one small summary of fare and km: the smallest, the largest, the average. And the gap between the cheapest and the costliest trip.*

What does this print?

```python
week = pd.DataFrame({'fare': [60, 40, 80, 220],
                     'km': [4, 2, 6, 20]})
s = week.agg(['min', 'max', 'mean'])
print(s)
print(s.loc['max', 'fare'] - s.loc['min', 'fare'])
```

<details><summary>Answer</summary>

```text
       fare    km
min    40.0   2.0
max   220.0  20.0
mean  100.0   8.0
180.0
```

`.agg` works out every summary in the list, for each column. The result is a small table: one row per summary, one column per column. It is a DataFrame, so `loc` works on it: the row label first (`max`), then the column name (`fare`). The gap is 220 - 40 = 180. All the numbers show a decimal point, because a mean can have decimals.

</details>

### 18. Longest first

*The product team asks: show the two longest trips. And which trip is in the first row now?*

What does this print?

```python
far = trips.sort_values(by='km', ascending=False)
print(far[['trip', 'km']].head(2))
print(far.iloc[0, 0], far.loc[0, 'trip'])
```

<details><summary>Answer</summary>

```text
  trip  km
3   T4  25
5   T6   8
T4 T1
```

`ascending=False` puts the largest km first: T4 (25), then T6 (8). Whole rows move together, and each row keeps its old label: 3 and 5. So after a sort, position and label are not the same thing. `iloc[0, 0]` is the first row **now**: T4. `loc[0, 'trip']` is the row **labelled** 0: still T1. `trips` itself did not change; the sorted table is `far`.

</details>

### 19. Two columns, with ties

*The dispatch team asks: list the trips by area, A to Z. Inside one area, the longest trip first.*

What does this print?

```python
by_area = trips.sort_values(by=['area', 'km'],
                            ascending=[True, False])
print(by_area[['trip', 'area', 'km']])
```

<details><summary>Answer</summary>

```text
  trip     area  km
3   T4  Airport  25
4   T5     Mall   3
1   T2     Mall   2
5   T6  Station   8
2   T3  Station   6
0   T1  Station   4
```

First the area, A to Z: Airport, Mall, Station. Text is sorted like words in a dictionary. Two trips are in Mall and three in Station: these are ties. The second column is used only inside a tie, and for it we said `False`: largest km first. So Mall gives 3 then 2, and Station gives 8, 6, 4. `ascending` has one True or False per column, in the same order.

</details>

## Challenge: put the tools together

### 20. The best trip of the day

*The rewards team asks: which trip paid the most today, and what is the real total? The fares are text, and one trip was uploaded twice.*

What does this print?

```python
raw = pd.DataFrame({
    'trip': ['T1', 'T2', 'T3', 'T2', 'T4'],
    'fare': ['Rs 60', 'Rs 150', 'Rs 80', 'Rs 150', 'Rs 90']})
raw['fare'] = pd.to_numeric(raw['fare'].str[3:], errors='coerce')
one = raw.drop_duplicates()
top = one.sort_values(by='fare', ascending=False)
print(len(one), one['fare'].sum())
print(top.iloc[0, 0], top.iloc[0, 1])
```

<details><summary>Answer</summary>

```text
4 380
T2 150
```

Four tools, in order. Clean: `.str[3:]` cuts `'Rs '`, and `pd.to_numeric` makes numbers. Remove repeats: row 3 is the same as row 1 in every column, so 4 trips are left. Their total is 60 + 150 + 80 + 90 = 380. With the repeat it would be 530. Sort, largest first, and take the top row with `iloc`: T2, 150. Without the cleaning, the sort would compare text and put `'Rs 90'` on top.

</details>

### 21. Two rules, one column

*The quality team asks: every trip starts as "ok". Rated below 3: "call" the driver. Rated above 4: a "bonus". How many of each?*

What does this print?

```python
t = pd.DataFrame({
    'trip': ['T1', 'T2', 'T3', 'T4', 'T5', 'T6'],
    'rating': ['4.5/5', '2.0/5', 'none', '4.0/5', '5.0/5', '3.5/5']})
t['stars'] = pd.to_numeric(t['rating'].str[:-2], errors='coerce')
t['action'] = 'ok'
t.loc[t['stars'] < 3, 'action'] = 'call'
t.loc[t['stars'] > 4, 'action'] = 'bonus'
print(t['action'].value_counts())
```

<details><summary>Answer</summary>

```text
action
ok       3
bonus    2
call     1
Name: count, dtype: int64
```

Clean first: the ratings become 4.5, 2.0, NaN, 4.0, 5.0, 3.5. Every trip starts as `ok`. The first rule changes T2 (2.0 is below 3) to `call`. The second rule changes T1 and T5 (4.5 and 5.0 are above 4) to `bonus`. T4 has exactly 4.0, which is not above 4. T3 has no rating: NaN compared with anything is False, so no rule touches it and it stays `ok`. Then `value_counts()` counts each word.

</details>

### 22. Two days, one repeat

*The finance lead asks: Monday's and Tuesday's sheets are now one table. Is any trip on both sheets? What is the real total?*

What does this print?

```python
mon = pd.DataFrame({'trip': ['T1', 'T2', 'T3'],
                    'fare': [60, 40, 80]})
tue = pd.DataFrame({'trip': ['T3', 'T4'],
                    'fare': [80, 120]})
both = pd.concat([mon, tue], ignore_index=True)
print(both[both.duplicated()])
real = both.drop_duplicates()
print(len(real), real['fare'].sum())
```

<details><summary>Answer</summary>

```text
  trip  fare
3   T3    80
4 300
```

`pd.concat` puts Tuesday below Monday and numbers the 5 rows 0 to 4. `both.duplicated()` is a mask: True only for row 3, which repeats row 2 (T3, 80). A mask inside the brackets keeps the True rows, so we see the repeat. `drop_duplicates()` removes it: 4 real trips, and 60 + 40 + 80 + 120 = 300. Without this step the total would be 380.

</details>

### 23. The best trip of each driver

*The rewards team asks: how many drivers worked today, and what was the best trip of each one?*

What does this print?

```python
t = pd.DataFrame({'driver': ['D1', 'D2', 'D1', 'D3', 'D2'],
                  'fare': [60, 150, 90, 40, 70]})
best = t.sort_values(by='fare', ascending=False)
best = best.drop_duplicates(subset=['driver'])
print(t['driver'].nunique(), len(best))
print(best)
```

<details><summary>Answer</summary>

```text
3 3
  driver  fare
1     D2   150
2     D1    90
3     D3    40
```

Sort first, largest fare first: 150, 90, 70, 60, 40. Then `drop_duplicates(subset=['driver'])` looks only at the driver and keeps the **first** row of each one. After the sort, the first row of a driver is that driver's highest fare. So we get one row per driver: 3 rows, the same number as `nunique()`. The order of the two steps matters. Without the sort, we would keep each driver's first trip of the day, not the best one.

</details>

### 24. The right tip beside the right fare

*The manager asks: the tips sheet lists the trips in another order. Put each tip beside the right fare. What did T3 bring in all?*

What does this print?

```python
fares = pd.DataFrame({'trip': ['T1', 'T2', 'T3'],
                      'fare': [60, 40, 80]})
tips = pd.DataFrame({'trip': ['T3', 'T1', 'T2'],
                     'tip': [20, 10, 0]})
a = fares.set_index('trip')
b = tips.set_index('trip')
full = pd.concat([a, b], axis=1)
print(full)
print(full.loc['T3', 'fare'] + full.loc['T3', 'tip'])
```

<details><summary>Answer</summary>

```text
      fare  tip
trip
T1      60   10
T2      40    0
T3      80   20
100
```

With `axis=1`, rows are matched by their **labels**, not by their position. So we first make the trip code the label in both tables, with `set_index`. Now T3 meets T3: fare 80 and tip 20, in total 100. Without `set_index`, both tables would have the labels 0, 1, 2. Row 0 of one would sit beside row 0 of the other: T1's fare beside T3's tip. No error, only wrong numbers.

</details>

## Make your own

Ask the AI assistant in Colab: *"Make a small Pandas DataFrame of 6 trips for a cab app. Write the fare as text, put one broken value in it, and repeat one row. Then ask me 5 questions that use only .str, pd.to_numeric, iloc and loc with a row and a column, pd.concat, duplicated, drop_duplicates, .agg and sort_values. Do not show the answers."* Say each answer aloud, then run the code. If the assistant and Pandas disagree, Pandas is right.
