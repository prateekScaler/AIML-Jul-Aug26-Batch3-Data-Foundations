# Class 11 · Practice

25 questions. First a warm-up on last class and on saving: text search with `.str.contains`, dates with `pd.to_datetime` and `.dt`, then `to_csv`. Then today's charts: histogram, count plot, KDE plot, scatter plot, line plot, box plot and grouped bars. All on new data: StayNest, a small hotel booking app. The app, its name and its numbers are invented. Each question starts with what someone in the business is asking. The parts go from a warm-up to a **Challenge** part, where you clean, draw and then question the chart.

There are five kinds of question: say what the code prints or draws, fill a blank, write the code, spot the mistake, and pick one of four options. For each one: read it, say your answer aloud, and only then open it. Every answer here was checked by running the code on the versions that Colab has. Every picture was drawn by the code shown with it.

In real work a table comes from a file, with `pd.read_csv`. Here the table is small, so you type it.

The questions use the table below. **Run this cell once, before the questions.** It also brings in NumPy, Pandas, Matplotlib and Seaborn. Some questions add a column to `stays`, for example `month`. Each question makes the columns it needs, so the parts do not need each other, and the six columns you typed are never changed.

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

stays = pd.DataFrame({
    'city': [
        'Shimla', 'Jaipur', 'Kochi', 'Jaipur', 'Kochi',
        'Indore', 'Jaipur', 'Shimla', 'Kochi', 'Jaipur',
        'Kochi', 'Jaipur', 'Shimla', 'Indore', 'Jaipur',
        'Kochi', 'Jaipur', 'Jaipur', 'Kochi', 'Jaipur',
        'Shimla', 'Kochi', 'Shimla', 'Indore', 'Kochi'],
    'room_type': [
        'Standard', 'Deluxe', 'Suite', 'Standard', 'Deluxe',
        'Standard', 'Suite', 'Deluxe', 'Standard',
        'Standard', 'Deluxe', 'Deluxe', 'Suite', 'Deluxe',
        'Standard', 'Standard', 'Standard', 'Suite', 'Suite',
        'Deluxe', 'Standard', 'Deluxe', 'Standard',
        'Standard', 'Standard'],
    'price': [
        1800, 3400, 5600, 1500, 4200, 1600, 5800, 3800, 2400,
        2200, 4500, 3200, 24000, 3100, 2700, 2600, 1700,
        16000, 12000, 3500, 2500, 4800, 2100, 2800, 2300],
    'rating': [
        3.6, 4.5, 4.8, 3.8, 4.7, 4.1, 4.6, 4.2, 4.4, 3.6,
        4.7, 4.2, 3.2, 4.3, np.nan, 4.3, 2.5, 4.4, 5.0, 3.8,
        3.6, np.nan, 3.2, 4.2, 4.6],
    'checkin': [
        '2026-01-08', '2026-01-16', '2026-01-26',
        '2026-02-05', '2026-02-14', '2026-02-22',
        '2026-03-10', '2026-03-13', '2026-03-21',
        '2026-03-29', '2026-04-03', '2026-04-11',
        '2026-04-16', '2026-04-18', '2026-04-26',
        '2026-05-02', '2026-05-09', '2026-05-16',
        '2026-05-21', '2026-05-31', '2026-06-05',
        '2026-06-06', '2026-06-15', '2026-06-19',
        '2026-06-24'],
    'note': [
        'Hill view, free breakfast', 'Pool, free Breakfast',
        'Sea view, free breakfast', 'Near the fort',
        'SEA VIEW, pool', 'Free breakfast, gym',
        'Pool, breakfast included', 'Hill view, heater',
        'Off-season rate, gym', 'City view',
        'sea view, Free Breakfast', 'Pool, gym',
        'Hill view, private pool', 'BREAKFAST included',
        np.nan, 'Sea view', 'Near the station',
        'Palace wing, pool', 'Sea view, private pool',
        'Free breakfast', 'Hill view',
        'Sea view, breakfast included',
        'Seasonal menu, heater', 'Gym', 'Backwater view, gym']})
```

- `stays`: one row is one stay, in the order of the check-in dates: the city, the room type, the price per night in rupees, the rating the guest gave (out of 5), the check-in date (as text) and a short note about the room.

The cell is long, so look at `stays` as a table once. Keep this output near you: many answers need a look at the rows.

```python
print(stays)
```

```text
      city room_type  price  rating     checkin                          note
0   Shimla  Standard   1800     3.6  2026-01-08     Hill view, free breakfast
1   Jaipur    Deluxe   3400     4.5  2026-01-16          Pool, free Breakfast
2    Kochi     Suite   5600     4.8  2026-01-26      Sea view, free breakfast
3   Jaipur  Standard   1500     3.8  2026-02-05                 Near the fort
4    Kochi    Deluxe   4200     4.7  2026-02-14                SEA VIEW, pool
5   Indore  Standard   1600     4.1  2026-02-22           Free breakfast, gym
6   Jaipur     Suite   5800     4.6  2026-03-10      Pool, breakfast included
7   Shimla    Deluxe   3800     4.2  2026-03-13             Hill view, heater
8    Kochi  Standard   2400     4.4  2026-03-21          Off-season rate, gym
9   Jaipur  Standard   2200     3.6  2026-03-29                     City view
10   Kochi    Deluxe   4500     4.7  2026-04-03      sea view, Free Breakfast
11  Jaipur    Deluxe   3200     4.2  2026-04-11                     Pool, gym
12  Shimla     Suite  24000     3.2  2026-04-16       Hill view, private pool
13  Indore    Deluxe   3100     4.3  2026-04-18            BREAKFAST included
14  Jaipur  Standard   2700     NaN  2026-04-26                           NaN
15   Kochi  Standard   2600     4.3  2026-05-02                      Sea view
16  Jaipur  Standard   1700     2.5  2026-05-09              Near the station
17  Jaipur     Suite  16000     4.4  2026-05-16             Palace wing, pool
18   Kochi     Suite  12000     5.0  2026-05-21        Sea view, private pool
19  Jaipur    Deluxe   3500     3.8  2026-05-31                Free breakfast
20  Shimla  Standard   2500     3.6  2026-06-05                     Hill view
21   Kochi    Deluxe   4800     NaN  2026-06-06  Sea view, breakfast included
22  Shimla  Standard   2100     3.2  2026-06-15         Seasonal menu, heater
23  Indore  Standard   2800     4.2  2026-06-19                           Gym
24   Kochi  Standard   2300     4.6  2026-06-24           Backwater view, gym
```

Before you start, find four things. Two ratings are empty (`NaN`), in rows 14 and 21, and row 14 has no note. Three stays cost far more than the others: 12,000, 16,000 and 24,000 rupees. Indore has only three stays. And the dates are text, not real dates.

## Part A · Warm-up: text search, dates and saving

*This part uses `.str.contains` and `pd.to_datetime` with `.dt` from Class 10, and today's `to_csv`.*

### 1. Breakfast, with and without capitals

*The marketing team asks: how many stays came with breakfast? Those hotels get a "Breakfast included" badge in the app. An analyst searches the notes in two ways.*

What does this print?

```python
a = stays['note'].str.contains('breakfast')
b = stays['note'].str.contains('breakfast', case=False,
                               na=False)
print(a.sum(), b.sum())
print(a.isna().sum(), b.isna().sum())
```

<details><summary>Answer</summary>

```text
6 9
1 0
```

The first search cares about capital letters. It finds the 6 notes that write `breakfast` in small letters. It misses `free Breakfast` (row 1), `Free Breakfast` (row 10) and `BREAKFAST included` (row 13). Row 14 has no note, so there is nothing to search: the answer for that row is NaN, not True and not False. `.sum()` skips it, and `a.isna().sum()` counts it: 1. The second search has two switches. `case=False` ignores capitals, and `na=False` says that an empty note counts as False. Now 9 of the 25 stays match, and no answer is NaN. With the first search, three hotels would lose their badge because of a capital letter.

</details>

### 2. A word inside a word

*The Kochi city manager asks: how many stays had a sea view? An analyst searches the notes for "sea".*

**Spot the mistake.** The code runs, and the count is too high. Which rows should not be there, and why? Write a better search.

```python
sea = stays['note'].str.contains('sea', case=False,
                                 na=False)
print(sea.sum())
print(stays[sea]['note'])
```

<details><summary>Answer</summary>

```text
8
2         Sea view, free breakfast
4                   SEA VIEW, pool
8             Off-season rate, gym
10        sea view, Free Breakfast
15                        Sea view
18          Sea view, private pool
21    Sea view, breakfast included
22           Seasonal menu, heater
Name: note, dtype: object
```

The fix:

```python
view = stays['note'].str.contains('sea view', case=False,
                                  na=False)
print(view.sum())
print(stays[view]['city'].value_counts())
```

```text
6
city
Kochi    6
Name: count, dtype: int64
```

The search finds 8 stays, but read the matches. Row 8 says `Off-season rate` and row 22 says `Seasonal menu`. The letters s, e, a are inside "season". `.str.contains` looks for the letters anywhere in the text, also inside a longer word. It does not know what a word means. Row 22 is a room in Shimla, in the hills. The fix uses more of the phrase, `sea view`, and finds the 6 real ones. All 6 are in Kochi. So open a few matches before you trust a count.

</details>

### 3. On which day do guests arrive?

*The front-desk manager asks: on which day of the week do most guests check in? The desk staff is planned by weekday.*

What does this print?

```python
when = pd.to_datetime(stays['checkin'])
print(stays['checkin'].dtype, when.dtype)
print(when.dt.day_name().value_counts())
```

<details><summary>Answer</summary>

```text
object datetime64[ns]
checkin
Saturday     8
Friday       5
Thursday     4
Sunday       4
Monday       2
Tuesday      1
Wednesday    1
Name: count, dtype: int64
```

In `stays` the dates are text: the dtype is `object`. The weekday is not written anywhere in `'2026-01-08'`, so no slice can find it. `pd.to_datetime` reads the text as real dates, and the dtype becomes `datetime64`. `.dt` opens the date tools, and `.dt.day_name()` gives the weekday as a word. `value_counts()` counts each word, the largest first. Saturday has 8 of the 25 check-ins and Friday has 5. Together that is 13, more than half. Tuesday and Wednesday have one each. `stays` is not changed: the real dates are in the new Series `when`. So the desk needs its largest team on Friday and Saturday.

</details>

### 4. Parts of a date

*The finance team asks two things. How many check-ins did each month have? And how many guests arrive in the first ten days of a month, just after salary day?*

**Fill the blank.** The first `print` must count the check-ins of each month, with the month as a number. Then say what the code prints.

```python
when = pd.to_datetime(stays['checkin'])
print(when.dt.________.value_counts())
print((when.dt.day <= 10).sum())
print(when.dt.year.nunique())
```

<details><summary>Answer</summary>

The blank is `month`.

```text
checkin
4    5
5    5
6    5
3    4
1    3
2    3
Name: count, dtype: int64
8
1
```

`.dt.month` gives the month as a number, 1 to 6 here. `value_counts()` counts them: April, May and June have 5 check-ins each, March has 4, January and February have 3. `.dt.day` gives the day of the month, 1 to 31. The mask `when.dt.day <= 10` is True for 8 stays, so about a third of the guests arrive in the first ten days. `.dt.year` gives the year. `nunique()` says there is only one: 2026. The parts work the same way: `.dt.year`, `.dt.month`, `.dt.day`, and `.dt.day_name()` for the weekday. The app is growing slowly: 3 check-ins a month at the start, 5 a month from April.

</details>

### 5. The dates came back as text

*The analytics team saves the prices and the real dates of the Kochi stays in a file. A week later an analyst reads the file back and asks for the weekday of each check-in.*

**Spot the mistake.** The column `when` held real dates when it was saved. What happens here, and why? Write the line that repairs `back`.

```python
stays['when'] = pd.to_datetime(stays['checkin'])
kochi = stays[stays['city'] == 'Kochi']
kochi[['price', 'when']].to_csv('kochi.csv', index=False)

back = pd.read_csv('kochi.csv')
print(back.shape, back['when'].dtype)
print(back['when'].dt.day_name())
```

<details><summary>Answer</summary>

```text
(8, 2) object
AttributeError: Can only use .dt accessor with datetimelike values
```

The fix:

```python
back['when'] = pd.to_datetime(back['when'])
days = back['when'].dt.day_name()
print(back['when'].dtype, (days == 'Saturday').sum())
```

```text
datetime64[ns] 4
```

The file comes back with 8 rows and 2 columns, as saved. But the dtype of `when` is `object`: text. A CSV file holds plain text. It has no way to say "this column is a date". So `.dt` has nothing to work on, and Pandas stops with an AttributeError. The dates were real when we saved them. That does not survive the file. The fix is one line after every `read_csv`: run `pd.to_datetime` on the date column again. Then `.dt.day_name()` works: 4 of the 8 Kochi check-ins were on a Saturday. Tell the person who gets your file which columns are dates.

</details>

### 6. One column too many

*The Kochi city manager asks: send me my stays as a file. Only the city, the room type, the price and the rating. An analyst saves it and reads it back to check.*

What does this print? Then **write the line** that saves `kochi` as `kochi_clean.csv` without the extra column, and check the shape that comes back.

```python
cols = ['city', 'room_type', 'price', 'rating']
kochi = stays[stays['city'] == 'Kochi'][cols]
kochi.to_csv('kochi.csv')
back = pd.read_csv('kochi.csv')
print(kochi.shape, back.shape)
print(back.columns[0])
```

<details><summary>Answer</summary>

```text
(8, 4) (8, 5)
Unnamed: 0
```

The code:

```python
kochi.to_csv('kochi_clean.csv', index=False)
print(pd.read_csv('kochi_clean.csv').shape)
```

```text
(8, 4)
```

`kochi` has 8 rows and 4 columns. The file comes back with 5. `to_csv` also wrote the row labels, as a first column with no name, and `read_csv` calls it `Unnamed: 0`. Here the labels are 2, 4, 8, 10, 15, 18, 21 and 24: the row numbers that the Kochi stays had in the big table. They mean nothing to the city manager. `index=False` says: do not save the row labels. Now the file has the 4 real columns. In Colab both files appear in the Files panel on the left.

</details>

## Part B · One column: histogram, count plot, KDE plot

*This part uses the charts of one column: `sns.histplot` with `bins`, `sns.countplot`, `sns.kdeplot`, and the finishing lines `plt.title`, `plt.xticks`, `plt.axvline`, `plt.legend`.*

### 7. Which chart for the prices?

*The revenue head asks: at which prices do most of our stays sit? And are a few stays far costlier than the rest?*

Which chart answers this?

- **A.** A count plot of `price`: one bar for each price
- **B.** A line plot of `price`, in the order of the rows
- **C.** A histogram of `price`: bands of prices, one bar per band
- **D.** A scatter plot of `price` against `city`

<details><summary>Answer</summary>

**C.** A histogram of `price`: bands of prices, one bar per band

The question uses **one** column, and it holds **numbers**. That is a histogram: it cuts the prices into bands and draws one bar per band, as tall as the number of stays in it. A KDE plot would also do. A count plot draws one bar for each different value. All 25 prices are different, so it would draw 25 bars of height 1 and say nothing. A line plot joins the rows in the order of the table, and that order is not about price. A scatter plot needs two number columns, and `city` is text.

</details>

### 8. Five bars: how tall?

*The revenue head asks: among the usual rooms, up to 6,000 rupees a night, which price band has the most stays?*

Six edges make five bars. How tall is each bar, from left to right? Add the five heights: is the total 25?

```python
edges = [1000, 2000, 3000, 4000, 5000, 6000]

plt.figure(figsize=(7, 4))
sns.histplot(data=stays, x='price', bins=edges)
plt.title('Stays up to 6,000 rupees a night')
plt.xlabel('Price per night (rupees)')
plt.ylabel('Number of stays')
plt.show()
```

<details><summary>Answer</summary>

![A histogram of price with five bars of height 4, 8, 5, 3 and 2](img/practice/q08.png)

Check the heights with `pd.cut`, from Class 9:

```python
bands = pd.cut(stays['price'], bins=edges)
print(bands.value_counts())
print(bands.isna().sum())
```

```text
price
(2000, 3000]    8
(3000, 4000]    5
(1000, 2000]    4
(4000, 5000]    3
(5000, 6000]    2
Name: count, dtype: int64
3
```

From left to right the bars are 4, 8, 5, 3 and 2 tall. A histogram does what `pd.cut` and `value_counts()` do, and then draws it: the height of a bar is the number of rows in that band. `value_counts()` lists the bands with the largest first, so read the band beside each count. The five heights add up to 22, not 25. Three stays cost more than 6,000 rupees: 12,000, 16,000 and 24,000. They are above the last edge. `pd.cut` gives them no band (NaN), and the histogram leaves them out without a word.

**What it tells the business.** The most common price is 2,000 to 3,000 rupees a night: 8 of the 25 stays. Twelve stays cost 3,000 or less, so offers for budget rooms reach about half the guests. The chart shows 22 stays only. Its title must say "up to 6,000 rupees", or a reader will think that no stay costs more.

</details>

### 9. Two bins, or forty?

*The quality head asks for a histogram of the 23 ratings. One analyst draws it with `bins=2`, another with `bins=40`.*

The ratings run from 2.5 to 5.0, with one decimal. Which statement is right?

- **A.** With `bins=40` the chart is a comb: most of the 40 thin bands hold no rating at all
- **B.** With `bins=2` the chart shows the most detail, because each bar holds many ratings
- **C.** The number of bins changes the ratings, so the two charts use different data
- **D.** Both charts look the same, because the data is the same

<details><summary>Answer</summary>

**A.** With `bins=40` the chart is a comb: most of the 40 thin bands hold no rating at all

The ratings have one decimal, and only 13 different values appear. Forty bands between 2.5 and 5.0 are each about 0.06 wide. At most 13 of them can hold a rating, so 27 or more are empty: the chart is a comb with gaps. With `bins=2` the two bands are 2.5 to 3.75 and 3.75 to 5.0. The bars are 6 and 17 tall. That is true, but it only says "most ratings are above 3.75": the shape is gone. The number of bins never changes the data. It changes the picture. There is no perfect number: try two or three, and keep the one that shows the shape. Here `bins=5` gives bands of half a star, which is easy to read.

</details>

### 10. Names that run into each other

*The front-desk manager asks: a chart of the check-ins by day of the week, for the staff room wall.*

**Fill the blank.** Without this line the names Tuesday and Wednesday run into each other. Then say: `value_counts()` lists Saturday first. Is the Saturday bar also the first bar of the chart?

```python
when = pd.to_datetime(stays['checkin'])
stays['day'] = when.dt.day_name()
print(stays['day'].value_counts())

plt.figure(figsize=(6, 4))
sns.countplot(data=stays, x='day', color='skyblue')
plt.xticks(________=45)
plt.title('Check-ins by day of the week')
plt.xlabel('Day')
plt.ylabel('Number of stays')
plt.show()
```

<details><summary>Answer</summary>

The blank is `rotation`.

```text
day
Saturday     8
Friday       5
Thursday     4
Sunday       4
Monday       2
Tuesday      1
Wednesday    1
Name: count, dtype: int64
```

![A count plot of check-ins by weekday with the day names turned: Saturday is the tallest bar, with 8](img/practice/q10.png)

`plt.xticks(rotation=45)` turns the names under the bars. A count plot is `value_counts()`, drawn: the same seven numbers, one bar per day, and the tallest bar is Saturday with 8. The **order** is different. `value_counts()` sorts, largest first. A count plot draws the bars in the order in which the names first appear in the table: Thursday (row 0), Friday, Monday, Saturday, Sunday, Tuesday, Wednesday. So the Saturday bar is the fourth bar, not the first. The new column `day` is added to `stays`, because Seaborn takes a table and a column name.

**What it tells the business.** Friday and Saturday bring 13 of the 25 check-ins. The desk needs its largest team on those two days. Tuesday and Wednesday have one check-in each: good days for training and for repairs.

</details>

### 11. A legend with nothing to say

*The revenue head asks: mark the average price on the histogram of all prices. Is the average a typical price?*

**Spot the mistake.** In Colab the chart is drawn, but it has no legend box, and a warning is printed. Why? Fix it, and add a second line for the median, in green.

```python
mean_price = stays['price'].mean()

plt.figure(figsize=(7, 4))
sns.histplot(data=stays, x='price', bins=12)
plt.axvline(mean_price, color='red', linestyle='--')
plt.legend()
plt.show()
```

<details><summary>Answer</summary>

```text
UserWarning: No artists with labels found to put in legend.  Note that artists whose label start with an underscore are ignored when legend() is called with no argument.
```

The fix:

```python
mean_price = stays['price'].mean()
mid_price = stays['price'].median()

plt.figure(figsize=(7, 4))
sns.histplot(data=stays, x='price', bins=12,
             color='skyblue')
plt.axvline(mean_price, color='red', linestyle='--',
            label=f'Mean: {round(mean_price)}')
plt.axvline(mid_price, color='green', linestyle='--',
            label=f'Median: {round(mid_price)}')
plt.title('Price per night, all stays')
plt.xlabel('Price per night (rupees)')
plt.ylabel('Number of stays')
plt.legend()
plt.show()
```

![A histogram of all prices with a red dashed line at the mean, 4804, and a green dashed line at the median, 3100](img/practice/q11.png)

`plt.legend()` draws a box with the names of the things in the chart. A name comes from `label=`. Here nothing has a label, so the legend has nothing to show: Matplotlib prints this warning, and the chart is drawn without a legend box. The fix gives each line a `label`. An f-string puts the number into the name. Now look at the two lines. The green line, the median, stands at 3,100 rupees, inside the tallest bar. The red line, the mean, stands at 4,804, well to the right of it: 20 of the 25 stays cost less than the mean. The three costly suites, the small bars far to the right, pull the mean up.

**What it tells the business.** "Our average price is 4,804 rupees" is true, and it misleads: four out of five guests paid less. For a typical price, quote the median: 3,100 rupees. Use the mean when the total matters, for example for the money earned.

</details>

### 12. A smooth curve for the cities

*The expansion team asks: how are our stays spread over the four cities? An analyst liked the smooth curve of the price chart and asks for one here.*

**Spot the mistake.** What happens, and why? Then draw the right chart for this question.

```python
plt.figure(figsize=(6, 4))
sns.kdeplot(data=stays, x='city', fill=True)
plt.show()
```

<details><summary>Answer</summary>

```text
TypeError: The x variable is categorical, but one of ['numeric', 'datetime'] is required
```

The fix:

```python
print(stays['city'].value_counts())

plt.figure(figsize=(6, 4))
sns.countplot(data=stays, y='city', color='skyblue')
plt.title('Stays in each city')
plt.xlabel('Number of stays')
plt.ylabel('City')
plt.show()
```

```text
city
Jaipur    9
Kochi     8
Shimla    5
Indore    3
Name: count, dtype: int64
```

![A count plot with the bars lying down: Jaipur 9, Kochi 8, Shimla 5, Indore 3](img/practice/q12.png)

A KDE curve spreads **numbers** along a number line. `city` holds names. There is nothing "between Jaipur and Kochi", so there is no line to draw a curve over, and Seaborn stops with a TypeError. Its message says it: the column is categorical (names), and a number column is required. One category column asks "how many rows in each?". That is a count plot. With `y=` the bars lie down and the names stand on the left. A note: `sns.histplot` does not stop on a text column. It draws one bar per name, which is a count plot under another name, and it ignores `bins=`.

**What it tells the business.** Jaipur (9) and Kochi (8) are 17 of the 25 stays: the app lives on two cities. Indore has 3 stays. That is too few to judge Indore, so read every average for Indore with care.

</details>

### 13. Read the smooth curve

*The revenue head asks for all the prices as one smooth curve. An analyst sends this chart.*

```python
plt.figure(figsize=(7, 4))
sns.kdeplot(data=stays, x='price', fill=True)
plt.title('Price per night')
plt.xlabel('Price per night (rupees)')
plt.show()
```

![A KDE curve of price: one tall peak near 3000 and a long thin tail to the right, up to about 30000](img/practice/q13.png)

Which reading of the curve is right?

- **A.** Most stays cost about 24,000 rupees: that is where the curve ends
- **B.** The y axis counts the stays: about 0.00012 stays cost 3,000 rupees
- **C.** Some stays have a negative price, because the curve starts left of 0
- **D.** Most stays cost a few thousand rupees. The long thin tail is a few very costly stays

<details><summary>Answer</summary>

**D.** Most stays cost a few thousand rupees. The long thin tail is a few very costly stays

A KDE curve is high where there are many rows and low where there are few. Its peak is near 3,000 rupees: that is where most stays sit (the median is 3,100). To the right there is a long thin tail with small bumps: the three costly suites at 12,000, 16,000 and 24,000. The y axis says Density, not a number of stays, so do not read a count from it. Read the shape. The curve starts left of 0 because of the smoothing. No price is negative: the cheapest stay costs 1,500 rupees.

**What it tells the business.** StayNest is a budget and mid-range app with a thin luxury end. Three stays are far from the rest. Any average of the price will be pulled by them, so look at the shape before you quote one number.

</details>

## Part C · Two columns and groups: scatter, line, box plot, grouped bars

*This part uses the charts of two columns: `sns.scatterplot`, `plt.plot` with `plt.ylim`, `plt.boxplot`, `sns.boxplot`, and `sns.barplot` with `hue`.*

### 14. Dots, or a line?

*The pricing team asks: do costlier rooms get better ratings? An analyst has two number columns, and draws them with `plt.plot`.*

**Spot the mistake.** The chart comes out as a scribble. Why? Draw the right chart, and say what it shows.

```python
plt.figure(figsize=(7, 4))
plt.plot(stays['price'], stays['rating'])
plt.xlabel('Price per night (rupees)')
plt.ylabel('Rating')
plt.show()
```

<details><summary>Answer</summary>

The fix:

```python
plt.figure(figsize=(7, 4))
sns.scatterplot(data=stays, x='price', y='rating',
                alpha=0.7)
plt.title('Price against rating')
plt.xlabel('Price per night (rupees)')
plt.ylabel('Rating')
plt.show()
```

![A scatter plot of price against rating: rising dots up to 6000 rupees, and three dots far to the right at 12000, 16000 and 24000](img/practice/q14.png)

`plt.plot` joins the points **in the order of the rows**. Row 0 costs 1,800, row 1 costs 3,400, row 2 costs 5,600, and row 3 goes back to 1,500. The rows are in the order of the check-in dates, not of the prices. So the line runs left and right across the chart: a scribble. One stay does not lead to the next, so nothing should join them. Separate things get dots: a scatter plot, one dot per stay. It has 23 dots, because the two stays with no rating are not drawn. On the left, up to 6,000 rupees, the dots rise: costlier rooms tend to get better ratings. Three dots are far to the right. The costliest stay, 24,000 rupees, has a rating of 3.2, one of the lowest: an outlier that does not follow the others.

**What it tells the business.** Among the usual rooms, a higher price goes with a happier guest. The 24,000 rupee suite in Shimla breaks the pattern: the guest paid the most and was not happy. That one stay is worth a phone call. The chart shows what goes together. It does not say that a higher price makes guests happier.

</details>

### 15. One wrong match

*Four teams send a question. An intern writes a chart beside each one.*

Which chart does **not** fit its question?

- **A.** How many stays did each city have? A count plot of `city`
- **B.** How do the ratings differ between the three room types? A histogram of `room_type`
- **C.** How did the average price change from January to June? A line plot over the months
- **D.** Do costlier rooms get better ratings? A scatter plot of `price` and `rating`

<details><summary>Answer</summary>

**B.** How do the ratings differ between the three room types? A histogram of `room_type`

"How do the ratings differ between the room types" uses a number (`rating`) and a category (`room_type`). That is a box plot: one box per room type. A histogram of `room_type` would only count the stays of each type. It never looks at the rating, so it answers another question. The other three fit. One category column: a count plot. A number over time: a line plot. Two number columns: a scatter plot. Ask two things each time: how many columns does the question use, and are they numbers or categories?

</details>

### 16. Free fall?

*The app head sees the chart below and writes to every hotel: "Our ratings are in free fall." The analyst who drew it is not so sure.*

```python
when = pd.to_datetime(stays['checkin'])
stays['month'] = when.dt.month
monthly = stays.groupby('month')['rating'].mean()
print(monthly.round(2))

plt.figure(figsize=(7, 4))
plt.plot(monthly.index, monthly.values, marker='o')
plt.title('Average rating by month')
plt.show()
```

```text
month
1    4.3
2    4.2
3    4.2
4    4.1
5    4.0
6    3.9
Name: rating, dtype: float64
```

![A line plot of the average rating by month that falls steeply from top left to bottom right; the y axis runs from 3.9 to 4.3](img/practice/q16.png)

**Fill the blank** so that the y axis shows the full scale of a rating, from 0 to 5. How big is the fall from January to June? Is it a free fall?

```python
plt.figure(figsize=(7, 4))
plt.plot(monthly.index, monthly.values, marker='o')
plt.________(0, 5)
plt.title('Average rating by month')
plt.xlabel('Month')
plt.ylabel('Average rating')
plt.show()
```

<details><summary>Answer</summary>

The blank is `ylim`.

![The same line with the y axis from 0 to 5: almost flat, a little above 4](img/practice/q16b.png)

`plt.ylim(0, 5)` sets the y axis: from 0 to 5. Read the y axis of the first chart: it runs from about 3.9 to 4.3. Matplotlib zooms in on the values it gets, so a change of 0.4 of a star fills the whole chart. On the full scale of a rating, the same six points are an almost flat line a little above 4. Both charts are true. One zooms in, one shows the full scale. **Read the axis before the shape.**

**What it tells the business.** From January to June the average fell from 4.3 to 3.9: 0.4 of a star in five months. That is not a free fall, and no alarm mail is needed. But the direction is real: the average never went up. A calm question to the hotels is right: what changed since April?

</details>

### 17. April comes first?

*The app head asks: write the names of the months on the chart, not 1 to 6. An analyst groups by the name of the month.*

`.dt.month_name()` works like `.dt.day_name()`: it gives the month as a word. **Spot the mistake.** The next line will be `plt.plot(by.index, by.values)`. In which order will the line visit the months? Write a groupby that keeps the calendar order.

```python
when = pd.to_datetime(stays['checkin'])
stays['month_name'] = when.dt.month_name()
by = stays.groupby('month_name')['rating'].mean()
print(by.round(2))
```

<details><summary>Answer</summary>

```text
month_name
April       4.1
February    4.2
January     4.3
June        3.9
March       4.2
May         4.0
Name: rating, dtype: float64
```

The fix:

```python
stays['month'] = when.dt.month
by = stays.groupby('month')['rating'].mean()
print(by.round(2))
```

```text
month
1    4.3
2    4.2
3    4.2
4    4.1
5    4.0
6    3.9
Name: rating, dtype: float64
```

A groupby sorts its labels, and text sorts by the alphabet: April, February, January, June, March, May. A line joins the points in the order it gets them. So it would go 4.1, 4.2, 4.3, 3.9, 4.2, 4.0: it climbs to 4.3, drops to 3.9, climbs again and drops again. That zigzag never happened. In calendar order the average only falls: 4.3, 4.2, 4.2, 4.1, 4.0, 3.9. The fix: group by the month **number**. Numbers sort the right way. For names on the axis, keep the numbers as the places and write the names on the ticks: `plt.xticks(by.index, names)`, with `names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']`. A line chart in the wrong order still draws, and it still looks like a trend. Check the order of the x axis first.

</details>

### 18. Read the box

*The revenue head asks: what does a usual night cost, and how far out are the costly stays? An analyst prints the summary numbers and draws a box plot.*

```python
print(stays['price'].describe())

plt.figure(figsize=(4, 5))
plt.boxplot(stays['price'])
plt.ylabel('Price per night (rupees)')
plt.show()
```

```text
count       25.000000
mean      4804.000000
std       5173.850919
min       1500.000000
25%       2300.000000
50%       3100.000000
75%       4500.000000
max      24000.000000
Name: price, dtype: float64
```

![A box plot of price: a small box near the bottom, a line at 3100, a whisker up to 5800 and three circles at 12000, 16000 and 24000](img/practice/q18.png)

Which statement about the picture is right?

- **A.** Half of the stays cost between 2,300 and 4,500 rupees. The three circles are stays far costlier than the rest
- **B.** The line inside the box is the mean price, 4,804 rupees
- **C.** The upper whisker ends at the costliest stay, 24,000 rupees
- **D.** The three circles are mistakes in the data, so those rows must be removed

<details><summary>Answer</summary>

**A.** Half of the stays cost between 2,300 and 4,500 rupees. The three circles are stays far costlier than the rest

The box runs from the 25% mark to the 75% mark: 2,300 to 4,500 rupees. The middle half of the stays are inside it. The line in the box is the **median**, 3,100. The mean (4,804) is not drawn at all. A whisker ends at the last value that is not far from the box. The upper one ends at 5,800, not at 24,000. A value more than one and a half box-lengths beyond the box is drawn alone, as a circle. The box is 2,200 long, so the limit is 4,500 + 3,300 = 7,800. Three stays are above it: 12,000, 16,000 and 24,000. A circle is an outlier, not an error. These are three real suites.

**What it tells the business.** A usual night costs about 3,100 rupees, and half the stays cost between 2,300 and 4,500. Three suites are far above that. Report them on their own line: mixed into one average, they make every room look costlier than it is.

</details>

### 19. One box per room type

*The quality head asks: which room type has the most uneven ratings? An analyst starts with the median rating of each type.*

What does this print? Then **write the code** that draws one box per room type, for the rating, with a title. Which type is the most uneven? Which stays are drawn as circles?

```python
print(stays.groupby('room_type')['rating'].median())
```

<details><summary>Answer</summary>

```text
room_type
Deluxe      4.3
Standard    3.8
Suite       4.6
Name: rating, dtype: float64
```

The code:

```python
plt.figure(figsize=(7, 4))
sns.boxplot(data=stays, x='room_type', y='rating',
            color='skyblue')
plt.title('Ratings by room type')
plt.xlabel('Room type')
plt.ylabel('Rating')
plt.show()
```

![Three box plots of rating: Standard is the longest box with a circle at 2.5, Deluxe is short, Suite is high with a circle at 3.2](img/practice/q19.png)

The three medians say: Suite is best (4.6), then Deluxe (4.3), then Standard (3.8). That is one number per group. A box plot shows what is around it. `x` is the category: one box for each room type. `y` is the number inside the boxes. **Standard** has the longest box (3.6 to 4.25) and the longest whiskers (3.2 to 4.6), and one circle at 2.5: the room in row 16, "Near the station". Its ratings are the most uneven. **Deluxe** has a short box (4.2 to 4.6) and nothing below 3.8. **Suite** has the highest median, but one circle at 3.2: the 24,000 rupee suite in Shimla. Seaborn leaves out the two stays with no rating.

**What it tells the business.** Quality work should start with the Standard rooms: the same room type gets anything from 2.5 to 4.6. A Deluxe room is the safe choice for a guest. The Suite numbers stand on only 5 stays, and one of them went badly: do not promise "our suites are rated 4.6".

</details>

### 20. Count the bars

*The quality head asks: the average rating of each room type, city by city, in one chart.*

Four cities and three room types. How many bars will the chart have? And what does the height of one bar stand for?

```python
plt.figure(figsize=(8, 5))
sns.barplot(data=stays, x='city', y='rating',
            hue='room_type', errorbar=None)
plt.ylim(0, 6)
plt.legend(title='Room type', loc='upper left')
plt.title('Average rating: city and room type')
plt.xlabel('City')
plt.ylabel('Average rating')
plt.show()
```

<details><summary>Answer</summary>

![Grouped bars of the average rating: three bars for Shimla, Jaipur and Kochi, two bars for Indore](img/practice/q20.png)

Check the missing bar:

```python
indore = stays[stays['city'] == 'Indore']
print(indore['room_type'].value_counts())
```

```text
room_type
Standard    2
Deluxe      1
Name: count, dtype: int64
```

There are 11 bars, not 12. Indore has two Standard stays and one Deluxe stay, and no Suite. A group with no rows gets no bar. The height of a bar is the **mean** rating of the stays in that city and of that room type. `sns.barplot` takes the mean itself, with no groupby, and it leaves out the empty ratings. `hue` splits each city into one bar per room type, and the legend names the colours. `plt.ylim(0, 6)` leaves room above the bars, so the legend covers none of them. Some bars stand on very little. The Suite bar of Shimla is one stay: 3.2.

**What it tells the business.** Kochi has the tallest bar in every room type: 4.43, 4.7 and 4.9. The weak spots are the Standard rooms of Jaipur (3.3) and Shimla (3.47), and the one Suite in Shimla. Before acting on a bar, ask how many stays stand behind it.

</details>

## Part D · Challenge: clean it, draw it, and question the chart

*This part uses everything above, several tools in one answer.*

### 21. Did the hotels double their prices?

*The finance head reads a report: "The average price per night was about 3,500 rupees in March, and more than 7,000 in April and in May." The question that follows: did our hotels double their prices?*

**Write the code.** Make a `month` column from the text dates. Find the mean and the median price of each month. Draw both as lines in one chart, with a legend, and write Jan to Jun on the x axis. Then answer the finance head.

<details><summary>Answer</summary>

The code:

```python
when = pd.to_datetime(stays['checkin'])
stays['month'] = when.dt.month
mean_p = stays.groupby('month')['price'].mean()
mid_p = stays.groupby('month')['price'].median()
print(mean_p.round())
print(mid_p)

names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']

plt.figure(figsize=(8, 4))
plt.plot(mean_p.index, mean_p.values, marker='o',
         label='Mean')
plt.plot(mid_p.index, mid_p.values, marker='o',
         label='Median')
plt.xticks(mean_p.index, names)
plt.title('Price per night, month by month')
plt.ylabel('Price per night (rupees)')
plt.legend()
plt.show()
```

```text
month
1    3600.0
2    2433.0
3    3550.0
4    7500.0
5    7160.0
6    2900.0
Name: price, dtype: float64
month
1    3400.0
2    1600.0
3    3100.0
4    3200.0
5    3500.0
6    2500.0
Name: price, dtype: float64
```

![Two lines over the months Jan to Jun: the mean jumps above 7000 in April and May, the median stays near 3000](img/practice/q21.png)

Five steps. One: `pd.to_datetime` reads the text dates, and `.dt.month` gives the month number as a new column. Two: a groupby on `month`, once with `mean()` and once with `median()`. Each gives a Series with the months 1 to 6 as labels. Three: two `plt.plot` lines in one chart, each with a `label`, so that `plt.legend()` can name them. Four: `plt.xticks(places, names)` keeps the numbers 1 to 6 as the places, and writes Jan to Jun there. Five: read it. The mean line jumps to 7,500 in April and 7,160 in May, and falls back to 2,900 in June. The median line stays between 1,600 and 3,500 all the time.

**What it tells the business.** No, the hotels did not double their prices. April has the 24,000 rupee suite, and May has the 16,000 and the 12,000 rupee suites. Three stays lifted the mean of two months. A usual room cost about the same from January to June: that is what the median line shows. A report on prices should use the median, or show the luxury stays on their own line.

</details>

### 22. Does the view lift the rating?

*The marketing head asks: do stays with a sea view get better ratings? An analyst runs the code below. The head reads the two numbers and says: "A sea view adds almost 0.8 of a star. Tell every hotel to sell the view."*

```python
sea = stays['note'].str.contains('sea view', case=False,
                                 na=False)
stays['sea_view'] = sea
print(stays.groupby('sea_view')['rating'].mean().round(2))

plt.figure(figsize=(7, 4))
sns.barplot(data=stays, x='city', y='rating',
            hue='sea_view', errorbar=None)
plt.legend(title='Sea view?', loc='upper left')
plt.title('Average rating: sea view or not')
plt.xlabel('City')
plt.ylabel('Average rating')
plt.show()
```

```text
sea_view
False    3.93
True     4.70
Name: rating, dtype: float64
```

![Grouped bars of the average rating by city: one bar each for Shimla, Jaipur and Indore, and two bars for Kochi, 4.5 without a sea view and 4.7 with one](img/practice/q22.png)

Which reading of the chart is right?

- **A.** The head is right: the True bar is the tallest, so the view causes the better rating
- **B.** The chart is the wrong one: two categories need a scatter plot
- **C.** The True bar exists only for Kochi, and Kochi rates high without the view too. The chart cannot tell the view from the city
- **D.** The chart proves that a sea view has no effect on the rating

<details><summary>Answer</summary>

**C.** The True bar exists only for Kochi, and Kochi rates high without the view too. The chart cannot tell the view from the city

Three steps: `.str.contains` makes a True/False Series, it becomes the new column `sea_view`, and the chart splits each city by it with `hue`. Now count the bars: five, not eight. The True bar (4.7) exists only for Kochi. Every one of the 6 sea-view stays is in Kochi. Shimla, Jaipur and Indore have no True bar at all. And the Kochi stays **without** a sea view also rate high: 4.5. So the two numbers at the top, 3.93 and 4.7, mostly compare "the other cities" with "Kochi". Inside Kochi the view goes with 0.2 of a star, on two stays without the view. The chart cannot separate the view from the city. It also does not prove that the view has no effect.

**What it tells the business.** A chart shows what goes together, not what causes what. Guests in Kochi are happier, with or without the view. Before any hotel spends money on "the view", compare rooms with and without it in the same city and of the same room type, on many more stays.

</details>

### 23. Pick the chart, then draw it

*The pricing head asks: do costlier rooms get better ratings? And is that true inside each room type, or only from one type to the next? Leave out the three stays above 10,000 rupees.*

Which chart answers both parts of the question? Then write its code.

- **A.** A box plot of `price`, one box per room type
- **B.** A scatter plot of `price` and `rating`, with a colour for each room type
- **C.** Grouped bars of the average rating, by city and room type
- **D.** A line plot of `rating` against `price`

<details><summary>Answer</summary>

**B.** A scatter plot of `price` and `rating`, with a colour for each room type

The code:

```python
usual = stays[stays['price'] < 10000]
print(len(usual))

plt.figure(figsize=(7, 4))
sns.scatterplot(data=usual, x='price', y='rating',
                hue='room_type')
plt.title('Price against rating, by room type')
plt.xlabel('Price per night (rupees)')
plt.ylabel('Rating')
plt.show()
```

```text
22
```

![A scatter plot of price against rating with three colours: Standard dots on the left, Deluxe in the middle, two Suite dots at the top right](img/practice/q23.png)

The question uses two number columns, `price` and `rating`: a scatter plot. It adds one category, `room_type`: that is `hue`, a colour for each type. A box plot of `price` never looks at the rating. Grouped bars show averages for groups, and the price is not in them. A line would join the stays in the order of the rows. In the code, a mask keeps the 22 stays under 10,000 rupees, and Seaborn gets that smaller table. The chart has 20 dots, because two of those stays have no rating. Over all dots, the cloud rises. But look at the colours: they sit like three steps. Standard is on the left, from 2.5 up to 4.6. Deluxe is in the middle, from 3.8 to 4.7. Suite is at the top right. Inside Standard there is no slope: the 2,300 rupee room got 4.6, and the 2,100 rupee room got 3.2.

**What it tells the business.** The better rating comes with the better **room type**, not with a higher price tag. Raising the price of a Standard room will not lift its rating. To lift ratings, look at what Deluxe rooms give that Standard rooms do not.

</details>

### 24. Twenty times better?

*An analyst draws the average rating of each city, and sets the y axis by hand, "so that the differences are easy to see". The app head looks at the chart and says: "Shimla has almost no bar. Kochi is twenty times better."*

```python
print(stays.groupby('city')['rating'].mean().round(2))

plt.figure(figsize=(7, 4))
sns.barplot(data=stays, x='city', y='rating',
            color='skyblue', errorbar=None)
plt.ylim(3.5, 4.7)
plt.title('Average rating by city')
plt.xlabel('City')
plt.ylabel('Average rating')
plt.show()
```

```text
city
Indore    4.20
Jaipur    3.92
Kochi     4.64
Shimla    3.56
Name: rating, dtype: float64
```

![A bar plot of the average rating by city with the y axis from 3.5 to 4.7: Shimla is almost no bar, Kochi is a very tall bar](img/practice/q24.png)

What is wrong with the conclusion?

- **A.** Nothing: the Kochi bar is about twenty times as tall, so Kochi is twenty times better
- **B.** A bar plot cannot show an average, so the whole chart is wrong
- **C.** Shimla has only five stays, so its bar must be left out
- **D.** The bars start at 3.5, not at 0. The averages are 3.56 and 4.64: about one star apart

<details><summary>Answer</summary>

**D.** The bars start at 3.5, not at 0. The averages are 3.56 and 4.64: about one star apart

Read the y axis first: it starts at 3.5, not at 0. `plt.ylim(3.5, 4.7)` cut away the first 3.5 stars of every bar. What is left of Shimla's bar is 0.06 long, and what is left of Kochi's is 1.14 long: about twenty times. But the averages are 3.56 and 4.64. Kochi is about one star better, or 1.3 times, not twenty times. The length of a bar means something only when the bar starts at 0. With `plt.ylim(0, 5)` all four bars are tall, and Kochi is a little taller. A bar plot can show an average: `sns.barplot` takes the mean of `y`. And five stays are few, but that is a reason to read with care, not to hide the city.

**What it tells the business.** Shimla is the weakest city, by about one star. That is worth work, and it is not a disaster. A chart with a cut axis can turn a small gap into a headline. Before a chart goes to a meeting, check where its axis starts.

</details>

### 25. The empty box

*The quality head asks: one box plot of all our ratings, drawn with plain Matplotlib, for the report template.*

**Spot the mistake.** The chart comes out empty: the axes are there, but no box. Why? A teammate says: "Fill the empty ratings with 0 first." What would the chart show then? Write a better fix.

```python
plt.figure(figsize=(4, 5))
plt.boxplot(stays['rating'])
plt.ylabel('Rating')
plt.show()
```

<details><summary>Answer</summary>

The fix:

```python
rated = stays['rating'].dropna()
zero = stays['rating'].fillna(0)
print(len(stays), len(rated))
print(zero.mean().round(2), rated.mean().round(2))

plt.figure(figsize=(4, 5))
plt.boxplot(rated)
plt.ylabel('Rating')
plt.title('Ratings of 23 stays')
plt.show()
```

```text
25 23
3.77 4.1
```

![A box plot of the 23 ratings: a box from 3.7 to 4.55, a line at 4.2, whiskers from 2.5 to 5.0, no circles](img/practice/q25.png)

Two ratings are empty, in rows 14 and 21. `plt.boxplot` does not leave empty cells out. The median of a list with a NaN in it is NaN, so there is nothing to draw: no box, no error and no warning. Seaborn removes empty cells for you. Plain Matplotlib does not: you do it first. Filling with 0 is the wrong repair. It invents two ratings of zero stars. They would be drawn as a circle at 0 (two circles on the same spot, so it looks like one), and the mean would fall from 4.1 to 3.77. The right repair is `dropna()`: keep the 23 real ratings. Now the box runs from 3.7 to 4.55 with the median at 4.2, and the whiskers reach 2.5 and 5.0. There is no circle: among all stays, even 2.5 is not far enough from the box.

**What it tells the business.** Half of the guests give between 3.7 and 4.55 stars, and the usual rating is 4.2. An empty rating means "this guest did not rate". It does not mean "zero stars". Say in the title how many stays the chart shows: 23, not 25.

</details>

## Make your own

Ask the AI assistant in Colab: *"Make a small Pandas DataFrame for a hotel booking app: 20 stays with a city, a room type, a price per night, a rating, a check-in date as text and a short note. Make two prices very high and leave two ratings empty. Then ask me 6 questions. Each one names a business question and asks which chart answers it: a histogram, a count plot, a KDE plot, a scatter plot, a line plot, a box plot or grouped bars with hue. Do not show the answers."* Say each answer aloud, then draw the chart. Give every chart a title and names on its axes, and read the axis before the shape.
