# Class 10 · Practice

14 questions on tonight's tools: `.str.contains`, dates with `pd.to_datetime` and `.dt`, `to_csv`, filling with the mean, the median or the mode, `pd.melt` and `pivot_table`. All on new data: a small movie-ticket booking app. Each starts with the question someone in the business is asking. The bands go from warm-up to a **Challenge** band that joins several tools in one answer.

There are four kinds of question: say what the code prints, fill a blank, write the line, and spot the mistake. For each one: read it, say your answer aloud, and only then open it. Every answer here was checked by running the code on the Pandas version that Colab has.

Some of these questions are also in the Class 9 practice file. If you solved them there, solve them again without looking: that is how a tool stays with you.

In real work a table comes from a file, with `pd.read_csv`. Here the tables are small, so you type them. The movie titles are made up.

The questions use the two tables below. **Run this cell once, before the questions.** It also brings in Pandas and NumPy. No question changes the two tables: a question that needs a new column makes its own Series, or works on the new table that a merge or a melt gives back.

```python
import numpy as np
import pandas as pd

shows = pd.DataFrame({
    'city': ['Surat', 'Surat', 'Nagpur', 'Mysuru', 'Nagpur',
             'Surat', 'Mysuru', 'Nagpur', 'Surat', 'Mysuru',
             'Nagpur', 'Surat', 'Mysuru', 'Nagpur'],
    'movie': ['Mango Circuit', 'Ninth Lantern', 'Mango Circuit',
              'Rickshaw Moon', 'Salt Signal', 'Rickshaw Moon',
              'Mango Circuit', 'Ninth Lantern', 'Salt Signal',
              'Salt Signal', 'Mango Circuit', 'Mango Circuit',
              'Ninth Lantern', 'Rickshaw Moon'],
    'screen': ['IMAX', 'Standard', 'Standard', 'Gold', 'IMAX',
               'Standard', 'Standard', 'Standard', 'Gold',
               'IMAX', 'Standard', 'IMAX', 'Standard', 'Gold'],
    'date': ['2026-11-20', '2026-11-20', '2026-11-21',
             '2026-11-21', '2026-11-21', '2026-11-22',
             '2026-11-22', '2026-11-25', '2026-12-04',
             '2026-12-05', '2026-12-05', '2026-12-05',
             '2026-12-06', '2026-12-06'],
    'price': [400, 150, 200, 650, 450, 180, 200,
              150, 600, 400, 250, 450, 180, 550],
    'seats': [180, 90, 160, 40, 150, 120, 140,
              70, 50, 170, 220, 190, 80, 60],
    'rating': [4.5, 3.5, 4.0, np.nan, 4.5, np.nan, 4.0,
               3.0, 4.5, np.nan, 4.0, 4.5, 3.5, 4.0],
    'language': ['Hindi', 'Gujarati', 'Hindi', 'Kannada',
                 np.nan, 'Hindi', 'Hindi', 'Marathi',
                 'English', np.nan, 'Hindi', 'Hindi',
                 'Kannada', 'Marathi'],
    'about': ['IMAX 3D, Dolby sound', 'Standard seats',
              'dolby sound, late night show',
              'Recliner seats, free chocolate',
              'IMAX 3D, DOLBY sound',
              'Kids show, free chocolate', 'Late night show',
              np.nan, 'Recliner seats, Dolby sound',
              'IMAX 3D, subtitles',
              'Late night show, snacks combo',
              'IMAX 3D, Dolby sound',
              'Standard seats, kids combo',
              'Recliner seats, free blanket']})

weekend = pd.DataFrame({
    'city': ['Surat', 'Nagpur', 'Mysuru'],
    'Fri': [300, 250, 160],
    'Sat': [500, 450, 360],
    'Sun': [450, 550, 280]})
```

- `shows`: one row is one show: the city, the movie, the kind of screen, the date (as text), the ticket price in rupees, the seats sold, the average rating from the viewers (out of 5), the language, and a short note about the show.
- `weekend`: one row is one city: the seats sold on the Friday, Saturday and Sunday of one weekend, in all its halls together. It is a **wide** table: one column per day.

The cell is long, so look at `shows` as a table once. Keep this output near you: many answers need a look at the rows.

```python
left = ['city', 'movie', 'screen', 'date', 'price', 'seats']
print(shows[left])
print(shows[['rating', 'language', 'about']])
```

```text
      city          movie    screen        date  price  seats
0    Surat  Mango Circuit      IMAX  2026-11-20    400    180
1    Surat  Ninth Lantern  Standard  2026-11-20    150     90
2   Nagpur  Mango Circuit  Standard  2026-11-21    200    160
3   Mysuru  Rickshaw Moon      Gold  2026-11-21    650     40
4   Nagpur    Salt Signal      IMAX  2026-11-21    450    150
5    Surat  Rickshaw Moon  Standard  2026-11-22    180    120
6   Mysuru  Mango Circuit  Standard  2026-11-22    200    140
7   Nagpur  Ninth Lantern  Standard  2026-11-25    150     70
8    Surat    Salt Signal      Gold  2026-12-04    600     50
9   Mysuru    Salt Signal      IMAX  2026-12-05    400    170
10  Nagpur  Mango Circuit  Standard  2026-12-05    250    220
11   Surat  Mango Circuit      IMAX  2026-12-05    450    190
12  Mysuru  Ninth Lantern  Standard  2026-12-06    180     80
13  Nagpur  Rickshaw Moon      Gold  2026-12-06    550     60
    rating  language                           about
0      4.5     Hindi            IMAX 3D, Dolby sound
1      3.5  Gujarati                  Standard seats
2      4.0     Hindi    dolby sound, late night show
3      NaN   Kannada  Recliner seats, free chocolate
4      4.5       NaN            IMAX 3D, DOLBY sound
5      NaN     Hindi       Kids show, free chocolate
6      4.0     Hindi                 Late night show
7      3.0   Marathi                             NaN
8      4.5   English     Recliner seats, Dolby sound
9      NaN       NaN              IMAX 3D, subtitles
10     4.0     Hindi   Late night show, snacks combo
11     4.5     Hindi            IMAX 3D, Dolby sound
12     3.5   Kannada      Standard seats, kids combo
13     4.0   Marathi    Recliner seats, free blanket
```

Before you start, find the empty cells (`NaN`): three ratings, two languages and one note. One show has two of them. Then look at the prices: some sit exactly on 200, 400 and 600, and one is above 600. Many answers below depend on these rows.

## Warm-up: text and dates

### 1. Capital letters and an empty note

*The marketing team asks: which shows have Dolby sound? They want to send an offer to those halls. An analyst searches the notes.*

**Spot the mistake.** There are two problems here. What happens? Write the search that finds every Dolby show.

```python
mask = shows['about'].str.contains('Dolby')
print(mask.sum())
print(shows[mask][['city', 'about']])
```

<details><summary>Answer</summary>

```text
3
ValueError: Cannot mask with non-boolean array containing NA / NaN values
```

The fix:

```python
mask = shows['about'].str.contains('dolby', case=False,
                                   na=False)
print(mask.sum())
print(shows[mask][['city', 'about']])
```

```text
5
      city                         about
0    Surat          IMAX 3D, Dolby sound
2   Nagpur  dolby sound, late night show
4   Nagpur          IMAX 3D, DOLBY sound
8    Surat   Recliner seats, Dolby sound
11   Surat          IMAX 3D, Dolby sound
```

Problem one: the search cares about capital letters. `'Dolby'` finds rows 0, 8 and 11. It misses `dolby` in row 2 and `DOLBY` in row 4. So the count is 3, and it should be 5. Problem two: row 7 has no note. There is nothing to search, so the answer for that row is NaN. It is not True and not False. A mask must be True or False in every row, so `shows[mask]` stops with a ValueError. The fix has two switches. `case=False` ignores capitals. `na=False` says: an empty note counts as False. Now 5 shows match: 3 in Surat and 2 in Nagpur. No show in Mysuru has Dolby sound.

</details>

### 2. A word inside a word

*The offers team asks: how many late night shows do we have? They plan a late night snack offer. An analyst searches the notes for "late".*

What does this print?

```python
late = shows['about'].str.contains('late', case=False,
                                   na=False)
print(late.sum())
print(shows[late]['about'])
night = shows['about'].str.contains('late night',
                                    case=False, na=False)
print(night.sum())
```

<details><summary>Answer</summary>

```text
5
2       dolby sound, late night show
3     Recliner seats, free chocolate
5          Kids show, free chocolate
6                    Late night show
10     Late night show, snacks combo
Name: about, dtype: object
3
```

The first search finds 5 shows. But read the matches. Rows 3 and 5 are not late night shows. They say "free chocolate", and the letters l, a, t, e are inside "chocolate". `.str.contains` looks for the letters anywhere in the text, also inside a longer word. It does not know what a word is. One of the two is a kids show, and a late night offer there would be a bad idea. The second search uses more of the phrase, `late night`, and finds the 3 real ones: rows 2, 6 and 10. So open a few matches before you trust the count.

</details>

### 3. From text to real dates

*The operations team asks: on which day of the week do we run the most shows? The hall staff is planned by weekday.*

What does this print?

```python
when = pd.to_datetime(shows['date'])
print(shows['date'].dtype, when.dtype)
print(when.dt.day_name().value_counts())
```

<details><summary>Answer</summary>

```text
object datetime64[ns]
date
Saturday     6
Sunday       4
Friday       3
Wednesday    1
Name: count, dtype: int64
```

In `shows` the dates are text: the dtype is `object`. The weekday is not written anywhere in `'2026-11-21'`, so no slice can find it. `pd.to_datetime` reads the text as real dates, and the dtype becomes `datetime64`. `.dt` opens the date tools, and `.dt.day_name()` gives the weekday as a word. `value_counts()` then counts each word. Saturday has 6 of the 14 shows, Sunday has 4 and Friday has 3. Only one show ran in the middle of the week. `shows` is not changed: the real dates are in the new Series `when`. So the halls need the most staff on Saturdays.

</details>

### 4. Parts of a date

*The finance team asks two things. How many days lie between our first show and our last show? And how many shows ran in each month, with the month as a word?*

What does this print? Then **write the line** that counts the shows in each month, with the month as a word.

```python
when = pd.to_datetime(shows['date'])
print(when.max() - when.min())
```

<details><summary>Answer</summary>

```text
16 days 00:00:00
```

The line:

```python
print(when.dt.month_name().value_counts())
```

```text
date
November    8
December    6
Name: count, dtype: int64
```

Real dates can be subtracted. The first show is on 20 November and the last one on 6 December: 16 days apart. With text this is not possible. For the months, `.dt.month_name()` gives the word: November, December. Then `value_counts()` counts them: 8 shows in November and 6 in December. `.dt.month` would give the numbers 11 and 12. That is fine for sorting, but a report reads better with the word. The other parts work the same way: `.dt.year`, `.dt.day`, and `.dt.day_name()` for the weekday.

</details>

## Core: save, fill and grids

### 5. Save it, and read it back

*The analytics team asks: save the seats per movie in a file, for the marketing team. An analyst saves it twice, without and with `index=False`, and reads both files back.*

What does this print?

```python
top = shows.groupby('movie')['seats'].sum().reset_index()
top.to_csv('a.csv')
top.to_csv('b.csv', index=False)
a = pd.read_csv('a.csv')
b = pd.read_csv('b.csv')
print(a.shape, b.shape)
print(a.head(2))
```

<details><summary>Answer</summary>

```text
(4, 3) (4, 2)
   Unnamed: 0          movie  seats
0           0  Mango Circuit    890
1           1  Ninth Lantern    240
```

`top` has 4 rows and 2 columns: `movie` and `seats`. `to_csv` writes a table to a file. Without `index=False` it also writes the row labels 0, 1, 2, 3, as a first column. That column has no name, so `read_csv` calls it `Unnamed: 0`. File `a.csv` comes back with 3 columns. With `index=False` only the real columns are saved, and `b.csv` comes back with 2. The marketing team would ask what the first column of `a.csv` means. It means nothing. Use `index=False` when the labels are only row numbers. In Colab both files appear in the Files panel on the left.

</details>

### 6. Zero is not "no rating"

*The product team asks: what is the average rating of our shows? An analyst fills the empty ratings with 0 first, "to be safe".*

**Spot the mistake.** Every rating in the table is 3.0 or more. So how can the average be this low? Write the line that gives the real average.

```python
filled = shows['rating'].fillna(0)
print(filled.mean().round(2))
```

<details><summary>Answer</summary>

```text
3.14
```

The fix:

```python
print(shows['rating'].mean())
```

```text
4.0
```

A 0 is a rating: the worst one. Three shows have **no** rating yet, and `fillna(0)` gives each of them a 0. The 11 real ratings add up to 44. With the three zeros, the average is 44 / 14 = 3.14. `mean()` on the column itself leaves the empty cells out: 44 / 11 = 4.0. The gap is large, and it is made up. Fill with 0 only when empty really means zero, like "0 seats sold". For a rating, leave the empty cell, or fill it with the mean.

</details>

### 7. One gala night

*The pricing lead asks: what does a typical late-night ticket cost? One price is missing, and one show was a gala night at 2,500 rupees.*

What does this print?

```python
late = pd.Series([150, 180, 200, 250, 2500, np.nan])
print(late.mean(), late.median())
print(late.fillna(late.median()).iloc[-1])
print(shows['rating'].mean(), shows['rating'].median())
```

<details><summary>Answer</summary>

```text
656.0 200.0
200.0
4.0 4.0
```

The five filled prices add up to 3,280, so the mean is 656. No show costs anything near 656: four cost 250 or less, and one costs 2,500. That one gala night pulled the mean up. The median is the middle value: sorted, the prices are 150, 180, 200, 250, 2500, and the middle one is 200. So the missing price is filled with 200, a price that looks like the others. The last line is the `rating` column of `shows`: mean 4.0 and median 4.0. Ratings stay between 1 and 5, so nothing can pull the mean away. **The rule:** a few huge values in the column: fill with the median. Values that stay close together: the mean and the median say the same thing.

</details>

### 8. The most common language

*The content team asks: two shows have no language. An analyst fills them with the most common language, "because most shows are in it anyway".*

**Spot the mistake.** The code runs. Read the three rows it prints: is Hindi a safe guess for rows 4 and 9? Write a fill that does not guess.

```python
top = shows['language'].mode()[0]
lang = shows['language'].fillna(top)
before = (shows['language'] == top).sum()
print(top, before, (lang == top).sum())
print(shows.loc[[4, 8, 9], ['city', 'movie', 'language']])
```

<details><summary>Answer</summary>

```text
Hindi 6 8
     city        movie language
4  Nagpur  Salt Signal      NaN
8   Surat  Salt Signal  English
9  Mysuru  Salt Signal      NaN
```

The fix:

```python
lang = shows['language'].fillna('Unknown')
print((lang == 'Unknown').sum())
```

```text
2
```

`mode()` gives the most common value as a Series, and `[0]` takes the word out: Hindi, seen in 6 shows. After the fill, Hindi has 8. Now look at the three rows that were printed. Both empty cells belong to the movie Salt Signal, and the one Salt Signal show that has a language says English. So the fill has very likely written the wrong language, twice, and the count of Hindi shows moved from 6 to 8 on a guess. The mode is a fair fill only when one value is almost the whole column and a wrong guess costs little. Here 6 of 12 is only half. The honest fill is a word such as Unknown: the two rows stay, and a report shows them as what they are.

</details>

### 9. From wide to long

*The reporting team asks: the weekend numbers as a long table, one row for each city and day. Their chart tool wants it that way.*

**Fill the blank.** The new column that holds Fri, Sat and Sun must be called `day`. Then say what the code prints.

```python
long = pd.melt(weekend, id_vars=['city'],
               value_vars=['Fri', 'Sat', 'Sun'],
               ________='day', value_name='seats')
print(long.shape)
print(long.head(4))
print(long.groupby('day')['seats'].sum())
```

<details><summary>Answer</summary>

The blank is `var_name`.

```text
(9, 3)
     city  day  seats
0   Surat  Fri    300
1  Nagpur  Fri    250
2  Mysuru  Fri    160
3   Surat  Sat    500
day
Fri     710
Sat    1310
Sun    1280
Name: seats, dtype: int64
```

`pd.melt` turns columns into rows. `id_vars` stays as it is: the city. `value_vars` are the three columns to melt. `var_name` names the new column that holds the old column names: `day`. `value_name` names the column that holds the numbers: `seats`. Before: 3 rows and 4 columns. After: 3 cities times 3 days = 9 rows, and 3 columns. All the Fri rows come first, then Sat, then Sun. A long table is ready for `groupby`, because the day is now a normal column. Saturday sold the most seats: 1310. Sunday is close behind with 1280.

</details>

### 10. A grid for the city managers

*The city managers ask: the seats sold in each city, split by the kind of screen, in one small grid.*

What does this print?

```python
grid = shows.pivot_table(index='city', columns='screen',
                         values='seats', aggfunc='sum')
print(grid)
print(grid.loc['Surat', 'IMAX'])
```

<details><summary>Answer</summary>

```text
screen  Gold  IMAX  Standard
city
Mysuru    40   170       220
Nagpur    60   150       450
Surat     50   370       210
370
```

`index` gives the rows of the grid: the cities. `columns` gives the columns: the kinds of screen. `values` says which numbers go into the cells, and `aggfunc='sum'` adds them. Every show with the same city and the same screen lands in one cell. Surat has two IMAX shows, rows 0 and 11: 180 + 190 = 370. Nagpur has three Standard shows: 160 + 70 + 220 = 450. The grid is a DataFrame with the cities as labels. So `.loc` with a row label and a column name reads one cell. The two biggest cells are Standard in Nagpur (450) and IMAX in Surat (370).

</details>

### 11. Which summary is in the cell?

*The operations lead asks: how many shows did each city run on each kind of screen? An analyst makes a grid, but leaves out `aggfunc`.*

**Spot the mistake.** The grid says 185.0 for Surat, IMAX. Is that a number of shows? What is it? Write the grid the lead asked for.

```python
grid = shows.pivot_table(index='city', columns='screen',
                         values='seats')
print(grid)
```

<details><summary>Answer</summary>

```text
screen  Gold   IMAX  Standard
city
Mysuru  40.0  170.0     110.0
Nagpur  60.0  150.0     150.0
Surat   50.0  185.0     105.0
```

The fix:

```python
grid = shows.pivot_table(index='city', columns='screen',
                         values='seats', aggfunc='count')
print(grid)
```

```text
screen  Gold  IMAX  Standard
city
Mysuru     1     1         2
Nagpur     1     1         3
Surat      1     2         2
```

With no `aggfunc`, a pivot table takes the **mean**. So 185.0 is the average number of seats of the two IMAX shows in Surat: (180 + 190) / 2. It is not a count, and it is not a total. The lead asked "how many shows". That is `aggfunc='count'`: how many rows landed in each cell. Surat ran 2 IMAX shows. Nagpur ran 3 Standard shows. The nine cells add up to 14, the number of rows in `shows`. Mean, sum and count give three different grids from the same rows. Always write `aggfunc`, so the reader knows which one it is.

</details>

## Challenge: put the tools together

### 12. Fill with the city's own average

*The Mysuru city manager says: two of my four shows have no rating. Do not fill them with the average of the whole app. Use the average of my own city. Does it matter?*

What does this print?

```python
avg = shows.groupby('city')['rating'].mean()
print(avg)
mys = shows[shows['city'] == 'Mysuru']
a = mys['rating'].fillna(shows['rating'].mean())
b = mys['rating'].fillna(avg.loc['Mysuru'])
print(a.mean(), b.mean())
```

<details><summary>Answer</summary>

```text
city
Mysuru    3.75
Nagpur    3.90
Surat     4.25
Name: rating, dtype: float64
3.875 3.75
```

Four steps. One: the average rating of each city. The result is a Series with the cities as labels. Two: a mask keeps the 4 shows of Mysuru. Their ratings are NaN, 4.0, NaN, 3.5. Three: fill the two empty cells in two ways. `a` uses the average of all shows, 4.0. `b` reads Mysuru's own average from the groupby result, with `avg.loc['Mysuru']`: 3.75. Four: compare. With 4.0 in the empty cells, Mysuru's average becomes (4.0 + 4.0 + 4.0 + 3.5) / 4 = 3.875. It went **up**, with two ratings that nobody gave. With 3.75 in the empty cells, the average stays 3.75. A fill with the mean of the same group does not move the mean of that group. Mysuru rates lower than the other two cities. A fill from the whole app hides a part of that.

</details>

### 13. Which weekday fills the halls?

*The operations head asks: which day of the week sells the most seats? And on which day are the halls the fullest? A Standard hall has 250 seats, an IMAX hall has 200, a Gold hall has 100.*

What does this print?

```python
halls = pd.DataFrame({'screen': ['Standard', 'IMAX', 'Gold'],
                      'capacity': [250, 200, 100]})
t = pd.merge(shows, halls, on='screen', how='left')
t['day'] = pd.to_datetime(t['date']).dt.day_name()
by = t.groupby('day')[['seats', 'capacity']].sum()
by['fill'] = (by['seats'] / by['capacity']).round(2)
print(by.sort_values('seats', ascending=False))
```

<details><summary>Answer</summary>

```text
           seats  capacity  fill
day
Saturday     930      1200  0.78
Sunday       400       850  0.47
Friday       320       550  0.58
Wednesday     70       250  0.28
```

Five steps. Merge: each show gets the capacity of its kind of hall. It is a left join on `screen`, so all 14 shows stay, and `t` is a new table. Dates: `pd.to_datetime` reads the text, and `.dt.day_name()` gives the weekday. We keep it as a new column of `t`. `shows` is not changed. Group: a list of two columns gives a DataFrame, with the seats sold and the seats on offer for each day. Compute: seats divided by capacity, with plain column maths on the result. Sort: the most seats first. Saturday wins both ways: 930 seats, and its halls were about 78% full. Now compare Sunday and Friday. Sunday sold more seats, 400 against 320. But the halls were fuller on Friday: 0.58 against 0.47. Sunday had 4 shows with 850 seats on offer, and more than half of them stayed empty. So Sunday does not need more shows. It needs more viewers.

</details>

### 14. A grid with empty cells

*The quality team asks: the average rating for each city and kind of screen, in a grid. And beside it: how many ratings is each cell made of?*

What does this print?

```python
print(shows.pivot_table(index='city', columns='screen',
                        values='rating',
                        aggfunc='mean').round(2))
print(shows.pivot_table(index='city', columns='screen',
                        values='rating', aggfunc='count'))
```

<details><summary>Answer</summary>

```text
screen  Gold  IMAX  Standard
city
Mysuru   NaN   NaN      3.75
Nagpur   4.0   4.5      3.67
Surat    4.5   4.5      3.50
screen  Gold  IMAX  Standard
city
Mysuru     0     0         2
Nagpur     1     1         3
Surat      1     2         1
```

The first grid is the mean rating of each cell. Two cells are NaN: Gold and IMAX in Mysuru. Mysuru has one Gold show (row 3) and one IMAX show (row 9), and both have no rating. A mean of nothing is NaN. The second grid counts the **filled** ratings in each cell, and it says 0 for those two. Now read the two grids together. Surat, Standard shows 3.50, but that is one rating: the other Standard show in Surat (row 5) has none. Nagpur, Standard is 3.67 from 3 ratings: (4.0 + 3.0 + 4.0) / 3. Four of the nine cells stand on a single rating. A grid of averages looks exact. The grid of counts tells you which cells you can trust. The counts add up to 11, the number of ratings in the table.

</details>

## Make your own

Ask the AI assistant in Colab: *"Make a small Pandas DataFrame for a movie-ticket app: 10 shows with a city, a show date as text, a ticket price, seats sold, a rating and a short note. Leave two ratings and one note empty. Then ask me 6 questions that use only isna, dropna with subset, fillna, pd.melt, pivot_table with aggfunc, pd.cut with bins and labels, .str.contains with case=False and na=False, pd.to_datetime with .dt, and to_csv with index=False. Do not show the answers."* Say each answer aloud, then run the code. If the assistant and Pandas disagree, Pandas is right.
