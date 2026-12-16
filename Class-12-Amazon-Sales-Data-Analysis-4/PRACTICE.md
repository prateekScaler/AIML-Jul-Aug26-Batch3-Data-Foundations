# Class 12 · Practice

23 questions. First a warm-up on the charts that opened the class: the box plot, boxes by category and grouped bars. Then the tools for many columns: the pair plot, correlation, the heatmap, charts side by side and stacked bars. Then the first steps of probability: a share, an event as a mask, and the words and, or, not. All on new data: FixMitra, a small home-services app that sends plumbers, electricians, cleaners and AC mechanics to homes. The app, its name and its numbers are invented. Each question starts with what someone in the business is asking. The parts go from a warm-up to a **Challenge** part, where you question a number before you trust it.

**What to do now:** questions 1 to 9 use what we reached in class (16 December). Questions 11 and 12 need stacked bars: read that part of the notes first. Part C is probability: do it after the next class.

There are five kinds of question: say what the code prints or draws, fill a blank, write the code, spot the mistake, and pick one of four options. For each one: read it, say your answer aloud, and only then open it. Every answer here was checked by running the code on the versions that Colab has. Every picture was drawn by the code shown with it.

In real work a table comes from a file, with `pd.read_csv`. Here there is no file, so you copy the table from this page.

The questions use the table below. **Run this cell once, before the questions.** It also brings in NumPy, Pandas, Matplotlib and Seaborn. A few questions type a second, tiny table of their own. One question in the Challenge part adds two columns to `jobs`. Each question makes what it needs, so the parts do not need each other, and the nine columns of this cell are never changed.

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

jobs = pd.DataFrame({
    'service': [
        'Plumbing', 'Cleaning', 'Electrical', 'Plumbing',
        'AC repair', 'Cleaning', 'Electrical', 'Plumbing',
        'AC repair', 'Cleaning', 'Electrical', 'Plumbing',
        'AC repair', 'Cleaning', 'Electrical', 'Plumbing',
        'AC repair', 'Cleaning', 'Electrical', 'Plumbing',
        'AC repair', 'Cleaning', 'Electrical', 'Plumbing',
        'Cleaning', 'Electrical', 'Plumbing', 'AC repair',
        'Cleaning', 'Electrical', 'Plumbing', 'AC repair',
        'Cleaning', 'Electrical', 'Plumbing', 'AC repair',
        'Cleaning', 'Electrical', 'Plumbing', 'AC repair',
        'Cleaning', 'Electrical', 'Plumbing', 'AC repair',
        'Cleaning', 'Electrical', 'Plumbing', 'AC repair',
        'Electrical', 'Plumbing'],
    'city': [
        'Surat', 'Bhopal', 'Pune', 'Surat', 'Pune', 'Bhopal',
        'Surat', 'Pune', 'Pune', 'Bhopal', 'Surat', 'Pune',
        'Bhopal', 'Surat', 'Bhopal', 'Pune', 'Pune', 'Surat',
        'Pune', 'Pune', 'Bhopal', 'Surat', 'Pune', 'Pune',
        'Surat', 'Pune', 'Bhopal', 'Surat', 'Pune', 'Pune',
        'Bhopal', 'Surat', 'Pune', 'Pune', 'Bhopal', 'Surat',
        'Pune', 'Pune', 'Surat', 'Pune', 'Pune', 'Bhopal',
        'Surat', 'Pune', 'Surat', 'Pune', 'Surat', 'Bhopal',
        'Surat', 'Bhopal'],
    'minutes': [
        20, 240, 120, 200, 130, 210, 115, 150, 100, 190, 110,
        100, 80, 170, 105, 75, 60, 150, 100, 45, 50, 120, 95,
        30, 270, 125, 220, 320, 225, 120, 180, 110, 200, 115,
        120, 90, 180, 110, 90, 70, 160, 105, 60, 60, 135,
        100, 40, 40, 130, 240],
    'bill': [
        220, 1210, 720, 1220, 1140, 1100, 730, 970, 920, 980,
        680, 680, 770, 960, 730, 520, 620, 820, 670, 330,
        540, 690, 660, 230, 1420, 800, 1320, 2280, 1220, 800,
        1040, 960, 1080, 760, 760, 800, 960, 710, 570, 760,
        840, 660, 480, 650, 700, 620, 340, 540, 820, 1400],
    'wait': [
        8, 22, 45, 13, 28, 70, 18, 34, 10, 24, 50, 15, 29, 5,
        20, 38, 11, 25, 55, 16, 30, 8, 21, 42, 12, 27, 64,
        18, 32, 9, 23, 48, 14, 28, 75, 19, 35, 10, 25, 52,
        15, 30, 6, 20, 40, 12, 26, 60, 17, 30],
    'rating': [
        4.8, 3.9, 3.8, 4.5, 3.8, 2.8, 4.0, 4.0, 4.7, 3.9,
        3.5, 4.4, 4.4, 4.4, 4.4, 3.9, 4.4, 4.2, 2.8, 4.8,
        4.0, 4.5, 4.6, 3.1, 4.8, 4.1, 2.5, 4.7, 3.8, 5.0,
        3.8, 3.4, 4.7, 3.8, 2.5, 4.0, 4.2, 4.7, 3.9, 3.5,
        4.1, 4.2, 4.8, 4.0, 3.9, 4.5, 4.5, 2.5, 4.5, 4.2],
    'years': [
        8, 4, 2, 10, 6, 3, 5, 7, 3, 1, 8, 5, 2, 4, 6, 2, 9,
        7, 4, 1, 3, 5, 12, 8, 6, 3, 11, 7, 4, 11, 7, 5, 2, 9,
        6, 3, 10, 6, 4, 1, 8, 5, 2, 9, 5, 3, 12, 7, 4, 1],
    'repeat': [
        False, True, False, True, True, False, False, False,
        True, True, False, False, True, True, False, False,
        True, False, False, False, True, False, True, False,
        True, False, True, False, False, True, True, False,
        False, False, False, True, False, True, False, False,
        True, False, True, False, False, True, False, False,
        True, False],
    'online': [
        True, True, True, True, False, False, True, True,
        True, False, False, True, True, False, False, True,
        True, True, False, True, True, True, True, False,
        True, True, False, True, True, True, True, False,
        True, False, False, False, True, True, True, False,
        False, False, True, True, False, True, False, False,
        True, False]})
```

- `jobs`: one row is one job, in the order the jobs were booked. A "pro" is the worker who does the job. The columns: the service, the city, the length of the job in minutes, the bill in rupees, the minutes the customer waited for the pro to arrive, the rating the customer gave (out of 5), the years of experience of the pro, `repeat` (True if the customer has booked with FixMitra before) and `online` (True if the bill was paid in the app, False if it was paid in cash).

The cell is long, so check it once: 50 rows and 9 columns. Then look at the first rows.

```python
print(jobs.shape)
print(jobs.head(8))
```

```text
(50, 9)
      service    city  minutes  bill  wait  rating  years  repeat  online
0    Plumbing   Surat       20   220     8     4.8      8   False    True
1    Cleaning  Bhopal      240  1210    22     3.9      4    True    True
2  Electrical    Pune      120   720    45     3.8      2   False    True
3    Plumbing   Surat      200  1220    13     4.5     10    True    True
4   AC repair    Pune      130  1140    28     3.8      6    True   False
5    Cleaning  Bhopal      210  1100    70     2.8      3   False   False
6  Electrical   Surat      115   730    18     4.0      5   False    True
7    Plumbing    Pune      150   970    34     4.0      7   False    True
```

Before you start, note three things. There are 50 jobs, so one job is 2 percent of the table: shares are easy to work out. No cell is empty. And one job is far from all the others: row 27, an AC repair of 320 minutes with a bill of 2,280 rupees.

## Part A · Warm-up: box plots and grouped bars

*This part uses the charts that opened the class: `plt.boxplot`, `sns.boxplot`, and `sns.barplot` with `hue` and `errorbar=None`.*

### 1. Five numbers and one circle

*The support head asks: how long do customers wait on the helpline before someone answers? An analyst takes the 13 calls of one morning, in minutes.*

Before you run it, sort the 13 numbers. Where is the line inside the box? Where does the box start and end? Which call is drawn as a circle, and where does the upper whisker end?

```python
hold = pd.Series([4, 7, 3, 22, 5, 1, 6, 9, 3, 8, 2, 6, 4])
print(hold.describe())

plt.figure(figsize=(4, 5))
plt.boxplot(hold)
plt.title('13 helpline calls')
plt.ylabel('Minutes on hold')
plt.show()
```

<details><summary>Answer</summary>

```text
count    13.000000
mean      6.153846
std       5.304812
min       1.000000
25%       3.000000
50%       5.000000
75%       7.000000
max      22.000000
dtype: float64
```

![A box plot of 13 calls: a box from 3 to 7, a line at 5, whiskers from 1 to 9 and one circle at 22](img/practice/q01.png)

Sorted, the calls are 1, 2, 3, 3, 4, 4, 5, 6, 6, 7, 8, 9, 22. The middle one, the 7th, is 5: the median, the line in the box. The box runs from the 25% mark, 3, to the 75% mark, 7. So the box is 4 long. A value more than one and a half box-lengths beyond the box is drawn alone, as a circle. One and a half times 4 is 6, so the limits are 7 + 6 = 13 above and 3 - 6 = -3 below. One call is above 13: the 22-minute one. The upper whisker ends at the last call inside the limit, 9, not at 22. The lower whisker ends at 1. The mean is 6.15: the one long call pulls it above the median.

**What it tells the business.** A usual caller waits 5 minutes, and half the callers wait between 3 and 7. One caller waited 22 minutes. That is not a mistake in the data. It is the caller who is most likely to leave: find out what happened at that hour.

</details>

### 2. Same average, different story

*The pricing head asks: is the bill of a plumbing job like the bill of an electrical job? An analyst draws the average bill of each service and says: "The two bars are equal. Price the two services the same way."*

**Spot the mistake.** The code runs, and the Plumbing bar and the Electrical bar really are the same height. What does a bar hide? Print it, and draw a chart that shows it.

```python
plt.figure(figsize=(7, 4))
sns.barplot(data=jobs, x='service', y='bill',
            color='skyblue', errorbar=None)
plt.ylabel('Average bill (rupees)')
plt.show()
```

<details><summary>Answer</summary>

The fix:

```python
by = jobs.groupby('service')['bill']
print(by.agg(['mean', 'min', 'max']).round())

plt.figure(figsize=(7, 4))
sns.boxplot(data=jobs, x='service', y='bill',
            color='skyblue')
plt.title('Bills by service')
plt.xlabel('Service')
plt.ylabel('Bill (rupees)')
plt.show()
```

```text
             mean  min   max
service
AC repair   907.0  540  2280
Cleaning    998.0  690  1420
Electrical  720.0  620   820
Plumbing    720.0  220  1400
```

![Four box plots of the bill: Plumbing is a long box, Electrical a very short one at the same height, Cleaning sits higher, AC repair has one circle at 2280](img/practice/q02.png)

A bar of `sns.barplot` is one number: the mean of the group. Plumbing and Electrical both have a mean bill of 720 rupees, so their bars are equal. The table shows what the bars hide. An electrical bill is always between 620 and 820 rupees. A plumbing bill can be 220 rupees for a small leak, or 1,400 for a long job. The box plot shows it at one look: the Electrical box is short, and the Plumbing box is long, with long whiskers. The line in the Plumbing box, the median, is at 625: half of the plumbing jobs cost less than that. AC repair has one circle far above its box: a job of 2,280 rupees.

**What it tells the business.** One price rule cannot fit both services. An electrical job is predictable: a fixed price near 720 rupees would work. A plumbing job is not: the same fixed price would be too high for 8 of its 14 customers and far too low for the long jobs. Before you compare two averages, look at the spread behind them.

</details>

### 3. Two bars for each city

*The operations head asks: how long do customers wait for the pro to arrive, city by city? And do customers who booked before wait less than new customers?*

**Fill the blank** so that every city gets two bars: one for new customers and one for customers who booked before. How many bars will the chart have? What does the height of one bar stand for?

```python
plt.figure(figsize=(8, 5))
sns.barplot(data=jobs, x='city', y='wait',
            ________='repeat', errorbar=None)
plt.legend(title='Booked before?', loc='upper right')
plt.title('Average wait: city, new or repeat')
plt.xlabel('City')
plt.ylabel('Average wait (minutes)')
plt.show()
```

<details><summary>Answer</summary>

The blank is `hue`.

![Grouped bars of the average wait: two bars for each of Surat, Bhopal and Pune; the True bar is the shorter one in every city, and Bhopal is the tallest](img/practice/q03.png)

`hue` splits each city into one bar for each value of `repeat`: False (a new customer) and True (booked before). Three cities times two values: 6 bars. The height of a bar is the **mean** wait of the jobs in that group. `sns.barplot` takes the mean itself, with no groupby. `errorbar=None` gives plain bars. Without it, Seaborn draws a thin black line on top of every bar, a mark that we have not used. Now read the chart. In every city the repeat bar is the shorter one: 32 against 47.5 minutes in Bhopal, 14.5 against 32.4 in Pune, 12 against 26.6 in Surat. And the two Bhopal bars are the tallest of their colour.

**What it tells the business.** Bhopal makes everyone wait the longest: it needs more pros, or better routes. In all three cities, repeat customers waited 15 to 18 minutes less than new ones. The chart cannot say why. Perhaps the app sends a pro to known customers first. Or perhaps the customers who were served fast are the ones who came back. Both are worth checking, and both say the same thing: the wait matters.

</details>

## Part B · Many columns: pair plot, correlation, heatmap, subplots, stacked bars

*This part uses `sns.pairplot`, `.corr()` on two columns and on a whole table, `sns.heatmap`, `plt.subplot` with `plt.tight_layout`, and `pd.crosstab` with `.plot(kind='bar', stacked=True)` and `normalize='index'`.*

### 4. Twenty-five small charts

*A new analyst joins FixMitra and asks: which of our five number columns move together? Before any number, the analyst wants to see every pair at once.*

Five columns go in. How many small charts come out? What is drawn on the diagonal, and why is it not a scatter plot? Then add `corner=True`: how many charts are left?

```python
cols = ['minutes', 'bill', 'wait', 'rating', 'years']
sns.pairplot(data=jobs[cols])
plt.show()
```

<details><summary>Answer</summary>

![A grid of 25 small charts for five columns: histograms on the diagonal, scatter plots everywhere else; minutes and bill form a rising band, wait and rating a falling band, years only clouds](img/practice/q04.png)

With `corner=True`:

```python
sns.pairplot(data=jobs[cols], corner=True)
plt.show()
```

![The same pair plot with only the diagonal and the lower half: 15 small charts](img/practice/q04b.png)

Every column is paired with every column: 5 times 5 = 25 small charts. On the diagonal a column meets itself. A scatter plot of `bill` against `bill` would be a straight line and say nothing, so Seaborn draws the histogram of that one column there. The other 20 charts are scatter plots, and every pair appears twice: `minutes` against `bill` above the diagonal, and `bill` against `minutes` below it. They are mirror pictures. `corner=True` keeps the diagonal and the lower half: 5 + 10 = 15 charts, and nothing is lost. Now read them. `minutes` and `bill` rise together in a tight band. `wait` and `rating` fall together. Every chart of `years` is a cloud with no direction. And one dot sits far from the others in the `minutes` and `bill` charts: a job of 320 minutes with a bill of 2,280 rupees.

**What it tells the business.** One picture gives the team three things. Longer jobs cost more. Customers who wait longer give lower ratings. And the years of experience of the pro go with nothing. A pair plot gives no numbers. It tells you which pairs deserve a closer look.

</details>

### 5. Three pairs, three numbers

*The analyst now wants a number for three of the pairs. In the pair plot, `minutes` and `bill` rise together in a tight band. `wait` and `rating` fall together in a tight band. `years` against `rating` is a cloud with no direction.*

Which line can be the three correlations, in this order: `minutes` and `bill`, `wait` and `rating`, `years` and `rating`?

- **A.** 0.92, 0.91 and 0.50
- **B.** 0.92, -0.91 and -0.01
- **C.** -0.92, 0.91 and -0.01
- **D.** 92, -91 and 0

<details><summary>Answer</summary>

**B.** 0.92, -0.91 and -0.01

Check:

```python
print(round(jobs['minutes'].corr(jobs['bill']), 2))
print(round(jobs['wait'].corr(jobs['rating']), 2))
print(round(jobs['years'].corr(jobs['rating']), 2))
```

```text
0.92
-0.91
-0.01
```

The sign gives the direction. `minutes` and `bill` rise together: positive. `wait` and `rating` move in opposite directions: negative. The size, from 0 to 1, says how well the dots follow a straight line: a tight band is near 1, and a cloud is near 0. A rule of thumb: 0.7 and more is strong, under 0.3 is weak. So the three numbers are a strong positive one, a strong negative one and one near 0: 0.92, -0.91 and -0.01. A correlation is always between -1 and +1, so 92 is not possible. And a cloud cannot give 0.50. In the code, one column calls `.corr()` and the other column goes inside the brackets. `round(..., 2)` keeps two decimals.

</details>

### 6. Read the correlation table

*The analyst asks for every pair in one table, to paste into the weekly report.*

What do the first three lines print? Then read the table. Which pair is the strongest? Which pair is strong and negative? Which column moves with nothing?

```python
cols = ['minutes', 'bill', 'wait', 'rating', 'years']
c = jobs[cols].corr()
print(c.shape)
print(c.loc['bill', 'bill'])
print(c.loc['wait', 'rating'] == c.loc['rating', 'wait'])
print(c.round(2))
```

<details><summary>Answer</summary>

```text
(5, 5)
1.0
True
         minutes  bill  wait  rating  years
minutes     1.00  0.92  0.00    0.02  -0.02
bill        0.92  1.00  0.01    0.02  -0.01
wait        0.00  0.01  1.00   -0.91  -0.02
rating      0.02  0.02 -0.91    1.00  -0.01
years      -0.02 -0.01 -0.02   -0.01   1.00
```

`jobs[cols]` keeps the five number columns, and `.corr()` works out the correlation of every pair. Five columns give a table of 5 rows and 5 columns: `(5, 5)`. A column moves exactly with itself, so the diagonal is all 1: `1.0`. The table is a mirror: `wait` with `rating` is the same number as `rating` with `wait`, so the third line is `True`. Now read the table, off the diagonal. The strongest pair is `minutes` and `bill`, 0.92: longer jobs cost more. Next is `wait` and `rating`, -0.91. The minus sign says that one goes up when the other goes down. It is as strong as the first pair: strong is about the size of the number, not its sign. The `years` row has nothing above 0.02 in size: the experience of the pro moves with none of the other columns. The four numbers that link the size of the job (`minutes`, `bill`) to how it went (`wait`, `rating`) are near 0 too.

</details>

### 7. A heatmap of the wrong table

*The operations head asks for the correlations as a coloured grid, for a slide. An analyst passes the five columns to `sns.heatmap`.*

**Spot the mistake.** The code runs. But the grid has 50 rows, and four of its five columns are almost black. Why? Fix it, and write the number inside every square.

```python
cols = ['minutes', 'bill', 'wait', 'rating', 'years']

plt.figure(figsize=(6, 5))
sns.heatmap(jobs[cols])
plt.show()
```

<details><summary>Answer</summary>

The fix:

```python
c = jobs[cols].corr()

plt.figure(figsize=(6, 5))
sns.heatmap(c, annot=True, fmt='.2f', cmap='coolwarm',
            vmin=-1, vmax=1)
plt.title('Correlation of the five number columns')
plt.show()
```

![A heatmap of the 5 by 5 correlation table with a number in each square: a dark red diagonal, minutes and bill dark red at 0.92, wait and rating dark blue at -0.91, everything else pale](img/practice/q07.png)

`sns.heatmap` colours the table it gets, one square per cell. It got the raw table: 50 jobs by 5 columns, so the grid has 50 rows. All squares share one colour scale. The bills go up to 2,280 and no value in the other four columns is above 320, so only the `bill` column shows colour and the rest stay almost black. A heatmap does not work out correlations. `.corr()` does: it makes the 5 by 5 table, and the heatmap colours that. `annot=True` writes the number in each square, and `fmt='.2f'` keeps two decimals. `cmap='coolwarm'` with `vmin=-1, vmax=1` fixes the scale from -1 to +1, with 0 in the middle: red is positive, blue is negative, and pale is near 0.

**What it tells the business.** The grid says in colours what the table says in numbers. Two pairs are strong: `minutes` and `bill` in red, `wait` and `rating` in blue. The row and the column of `years` are pale. A heatmap is a good first slide for a meeting. But check what you pass to it: it colours any table without a complaint.

</details>

### 8. One week makes the number

*The marketing head asks: when we spend more on ads, do we get more new customers? An analyst has nine weeks: the ad spend in thousand rupees, and the new customers of that week. Week 9 was the Diwali week.*

The first number uses all nine weeks. The second leaves out the Diwali week. Guess both before you run it: near +1, near 0 or near -1?

```python
weeks = pd.DataFrame({
    'spend': [10, 12, 11, 14, 13, 15, 12, 14, 60],
    'new': [40, 38, 46, 37, 45, 41, 39, 44, 150]})
print(round(weeks['spend'].corr(weeks['new']), 2))

usual = weeks[weeks['spend'] < 50]
print(round(usual['spend'].corr(usual['new']), 2))

plt.figure(figsize=(6, 4))
sns.scatterplot(data=weeks, x='spend', y='new')
plt.title('Ad spend and new customers, 9 weeks')
plt.xlabel('Ad spend (thousand rupees)')
plt.ylabel('New customers')
plt.show()
```

<details><summary>Answer</summary>

```text
0.99
-0.06
```

![A scatter plot of ad spend against new customers: eight dots in a small group at the bottom left and one dot alone at the top right](img/practice/q08.png)

With all nine weeks the correlation is 0.99: almost perfect. Without the Diwali week it is -0.06: nothing. Look at the chart. Eight dots sit in a small group. Their spend goes from 10 to 15 thousand rupees and their new customers from 37 to 46, with no direction. The ninth dot stands alone, far up and far to the right: 60 thousand rupees and 150 new customers. A line from the group to that one dot is almost straight, and that gives the 0.99. One row out of nine makes the whole number. And the Diwali week is not like the others: homes are cleaned and repaired before the festival, with or without ads. In the code, `weeks['spend'] < 50` is a mask that keeps the eight usual weeks.

**What it tells the business.** "More ads, more customers: 0.99" would win a larger ad budget, and it rests on one festival week. In the eight usual weeks, a higher spend did not go with more new customers. That does not prove that ads do nothing. It says that this data cannot tell. The honest next step is a test: raise the spend in a usual week and count.

</details>

### 9. Correlation 0: nothing there?

*The offers team tried nine discount levels, from 0 to 40 percent, and noted the profit of each week in thousand rupees. An analyst works out one number and reports: "The correlation of discount and profit is 0. The discount has nothing to do with the profit."*

```python
offers = pd.DataFrame({
    'discount': [0, 5, 10, 15, 20, 25, 30, 35, 40],
    'profit': [10, 24, 34, 40, 42, 40, 34, 24, 10]})
r = offers['discount'].corr(offers['profit'])
print(round(r, 2))
```

```text
0.0
```

Which reading is right?

- **A.** The analyst is right: a correlation of 0 proves that two columns have no link
- **B.** The number must be a mistake: nine rows are too few for `.corr()`
- **C.** The correlation is 0 because the two columns have different units, percent and rupees
- **D.** Draw it first. The profit rises up to a discount of 20 percent and then falls: a clear link, but not a straight line

<details><summary>Answer</summary>

**D.** Draw it first. The profit rises up to a discount of 20 percent and then falls: a clear link, but not a straight line

The picture:

```python
plt.figure(figsize=(6, 4))
sns.scatterplot(data=offers, x='discount', y='profit')
plt.title('Discount and profit')
plt.xlabel('Discount (percent)')
plt.ylabel('Profit (thousand rupees)')
plt.show()
```

![A scatter plot of discount against profit: nine dots in an arch that rises to 42 at a discount of 20 percent and falls again](img/practice/q09.png)

`.corr()` measures one kind of link only: how well the dots follow a **straight line**. Here the profit climbs from 10 to 42 as the discount goes from 0 to 20 percent, and then falls back to 10 at 40 percent. The rise and the fall cancel each other, and the number comes out as 0. The picture shows an arch: a clear pattern. A correlation of 0 means "no straight-line link". It does not mean "no link". Nine rows are enough for `.corr()`, and the units do not matter: a correlation has no unit.

**What it tells the business.** The discount matters a lot. A small discount brings orders, and a large one gives the profit away. The best level in this test is near 20 percent. The report "nothing to do with the profit" would have ended the most useful test of the quarter. Draw the scatter plot before you report a correlation.

</details>

### 10. The first chart is number 1

*Uses subplots: study "On your own" at the end of the class page first.*

*The finance head asks for two histograms side by side: the bills on the left, the lengths of the jobs on the right.*

**Spot the mistake.** What happens, and why? Fix it, and give each chart a title. Then say: with `plt.subplot(2, 2, 3)`, where does the chart go?

```python
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 0)
sns.histplot(data=jobs, x='bill')

plt.subplot(1, 2, 1)
sns.histplot(data=jobs, x='minutes')

plt.tight_layout()
plt.show()
```

<details><summary>Answer</summary>

```text
ValueError: num must be an integer with 1 <= num <= 2, not 0
```

The fix:

```python
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
sns.histplot(data=jobs, x='bill')
plt.title('Bill (rupees)')

plt.subplot(1, 2, 2)
sns.histplot(data=jobs, x='minutes')
plt.title('Length of the job (minutes)')

plt.tight_layout()
plt.show()
```

![Two histograms side by side: the bills on the left and the lengths of the jobs on the right, each with one bar alone on the far right](img/practice/q10.png)

`plt.subplot(rows, columns, which)` makes a grid of charts and picks one place in it. Python counts from 0 in most places: the positions of a list, `iloc`. The places in a grid of charts are counted from 1. A grid of 1 row and 2 columns has the places 1 and 2. Place 0 does not exist, so Matplotlib stops with a ValueError, and its message says it: the number must be from 1 to 2. In the fix, the left chart is place 1 and the right chart is place 2. The lines after a `plt.subplot` draw into that place, so each `plt.title` lands on its own chart. `plt.tight_layout()` spaces the charts so that nothing overlaps. And `plt.subplot(2, 2, 3)`: two rows and two columns make four places, counted along the first row and then along the second. Places 1 and 2 are on top, 3 and 4 below. Place 3 is the second row, on the left.

**What it tells the business.** Side by side, the two charts tell one story. Most bills are between 500 and 1,000 rupees: 34 of the 50. The tallest bar of the second chart holds the jobs of about 100 to 130 minutes: 19 of them. And in both charts one bar stands alone on the far right. It is the same job: 320 minutes and 2,280 rupees. Two charts in one figure make such a match easy to see.

</details>

### 11. One bar per city, four colours

*The expansion head asks: how many jobs did each city have, and which services make them up?*

**Fill the blank** so that the four services of a city stand on top of each other, in one bar. What does the full height of a bar stand for? Which city has the tallest bar?

```python
counts = pd.crosstab(jobs['city'], jobs['service'])
print(counts)

counts.plot(kind='bar', ________=True, figsize=(7, 4))
plt.legend(title='Service', bbox_to_anchor=(1, 1))
plt.xticks(rotation=0)
plt.title('Jobs in each city, by service')
plt.xlabel('City')
plt.ylabel('Number of jobs')
plt.show()
```

<details><summary>Answer</summary>

The blank is `stacked`.

```text
service  AC repair  Cleaning  Electrical  Plumbing
city
Bhopal           3         3           2         4
Pune             5         4           8         5
Surat            3         5           3         5
```

![Stacked bars of the number of jobs: Bhopal 12, Pune 22 and Surat 16 jobs, each bar in four colours for the four services](img/practice/q11.png)

`pd.crosstab` counts the jobs for every pair of city and service: a small table with one row per city and one column per service. `.plot(kind='bar')` alone would draw four bars side by side for each city. `stacked=True` puts them on top of each other, so each city is one bar. Its full height is the total of its row: the number of jobs in that city. Pune 22, Surat 16, Bhopal 12. The rows and the columns come in the order of the alphabet. `plt.xticks(rotation=0)` writes the city names level, and `bbox_to_anchor=(1, 1)` puts the legend beside the bars, not on them.

**What it tells the business.** Pune is the largest city, with 22 of the 50 jobs, and electrical work is its largest part: 8 jobs. In Surat, plumbing and cleaning lead with 5 jobs each. Bhopal is the smallest city, with 2 to 4 jobs per service. That is too few to judge one service there.

</details>

### 12. The most, or the largest share?

*The growth head asks: which city is best at bringing customers back? `repeat` is True when the customer has booked with FixMitra before.*

```python
counts = pd.crosstab(jobs['city'], jobs['repeat'])
print(counts)

share = pd.crosstab(jobs['city'], jobs['repeat'],
                    normalize='index') * 100
print(share.round(1))

share.plot(kind='bar', stacked=True, figsize=(7, 4))
plt.legend(title='Booked before?', bbox_to_anchor=(1, 1))
plt.xticks(rotation=0)
plt.title('Share of repeat customers by city')
plt.xlabel('City')
plt.ylabel('Percent of the jobs')
plt.show()
```

```text
repeat  False  True
city
Bhopal      6      6
Pune       14      8
Surat      10      6
repeat  False  True
city
Bhopal   50.0   50.0
Pune     63.6   36.4
Surat    62.5   37.5
```

![Stacked bars that are all 100 tall, one per city: the True part is 50 percent for Bhopal, 36.4 for Pune and 37.5 for Surat](img/practice/q12.png)

Which answer is right?

- **A.** Bhopal. Half of its jobs come from repeat customers. Pune has more repeat jobs, but out of far more jobs
- **B.** Pune. It has 8 repeat jobs, the highest count, so it is the best at bringing customers back
- **C.** No city. Every bar is 100 tall, so the three cities are the same
- **D.** Surat. Its share is in the middle, so it is the safest answer

<details><summary>Answer</summary>

**A.** Bhopal. Half of its jobs come from repeat customers. Pune has more repeat jobs, but out of far more jobs

The first table counts. Pune has 8 repeat jobs, more than Surat (6) or Bhopal (6). But Pune also has the most jobs: 22. `normalize='index'` divides every row by its own total, so each row adds up to 1, and `* 100` makes it a percent. Now the rows can be compared: 50 percent of the jobs in Bhopal are repeat jobs, 37.5 percent in Surat and 36.4 percent in Pune. In the chart every bar is 100 tall. That is the idea: the heights are equal, so the eye compares the split inside the bars. A count answers "how many". A share answers "how good".

**What it tells the business.** By share, Bhopal brings back the most customers. It is also the smallest city. That is worth a question: what does Bhopal do that Pune does not? One caution: Bhopal has only 12 jobs. One customer more or less moves its share by 8 points.

</details>

## Part C · Probability, first steps: shares, events, and, or, not

*This part uses probability as a share, `.unique()` for the sample space, an event as a mask with `.sum()`, and the three ways to join events: `&` (and), `|` (or), `~` (not).*

### 13. Two in five

*The growth head asks: when the next job comes in, what is the chance that the customer has booked with us before?*

What does this print? What does the middle number mean? Can a probability be 1.4?

```python
n = len(jobs)
back = jobs['repeat'].sum()
print(back, n)
print(back / n)
print(back / n * 200)
```

<details><summary>Answer</summary>

```text
20 50
0.4
80.0
```

`jobs['repeat']` holds True and False. `.sum()` counts the True values: 20. `len(jobs)` is the number of jobs: 50. The probability is the share: 20 out of 50 = 0.4. In words: of every 5 jobs, about 2 come from a customer who booked before. A probability is a share, so it lies between 0 (never) and 1 (always). 1.4 is not possible. The last line uses the share to plan: of the next 200 jobs, about 80 will come from repeat customers. About 80, not exactly 80: the share comes from 50 jobs, and that is a small sample.

</details>

### 14. The average pro earns 21,000?

*A hiring advert says: "A FixMitra pro earns 21,000 rupees a week on average." A new pro wants to know what to expect. Here is what the ten pros of one city earned in one week. One of the ten is a contractor with a team of helpers.*

```python
pay = pd.Series([6000, 7500, 8000, 142000, 7000, 9500,
                 6500, 8500, 7000, 8000])
print(pay.mean(), pay.median())
print((pay < pay.mean()).sum())
```

```text
21000.0 7750.0
9
```

Which statement is right?

- **A.** The advert is false: the mean is not 21,000
- **B.** A new pro should expect about 21,000 rupees: the mean is the typical value
- **C.** The mean is true, but it is not typical: 9 of the 10 earn less than half of it. The median, 7,750, is what a usual pro earns
- **D.** The median is wrong here, because it ignores the largest value

<details><summary>Answer</summary>

**C.** The mean is true, but it is not typical: 9 of the 10 earn less than half of it. The median, 7,750, is what a usual pro earns

The mean is true: the ten numbers add up to 210,000, and 210,000 / 10 is 21,000. But nine of the ten pros earned between 6,000 and 9,500 rupees. The contractor billed 142,000. That one value pulls the mean far above everyone else: 9 of the 10 earn less than half of it. The median is the middle of the sorted list: 7,750. Half of the pros earn less and half earn more. One very large value hardly moves it, and that is its strength here, not a fault. When a column has a long tail, the median is the typical value. A new pro should expect about 7,750 rupees a week, not 21,000.

</details>

### 15. What can happen?

*The product head asks: which services can a job be? A new price rule must cover every one of them.*

**Fill the blank** so that `space` holds each service once. Then say what the code prints. What is the list of all possible outcomes called?

```python
space = jobs['service'].________()
print(space)
print(len(space))
print('Painting' in space)
```

<details><summary>Answer</summary>

The blank is `unique`.

```text
['Plumbing' 'Cleaning' 'Electrical' 'AC repair']
4
False
```

`.unique()` gives each different value once, in the order in which it first appears in the table: 4 services. In the words of probability: picking one job and reading its service is the **experiment**, each service is an **outcome**, and the list of all possible outcomes is the **sample space**. `in` asks if a value is in it. `'Painting'` is not, so the answer is `False`. A caution: `.unique()` shows the outcomes that did happen in these 50 jobs. If FixMitra starts painting next month, the sample space grows, and this data cannot know that.

</details>

### 16. A top rating

*The quality head asks: what is the chance that a job gets a rating of 4.5 or more? Such a job earns the pro a "Top pro" badge.*

**Write the code.** Make the event "the rating is 4.5 or more" as a mask. Count the jobs in it, and work out the probability.

<details><summary>Answer</summary>

The code:

```python
top = jobs['rating'] >= 4.5
print(top.sum(), len(jobs))
print(top.sum() / len(jobs))
```

```text
15 50
0.3
```

An event is a set of outcomes. In code it is a mask: `jobs['rating'] >= 4.5` is True for the jobs inside the event and False for the others. `.sum()` counts the True values: 15. The probability is the share: 15 out of 50 = 0.3. So about 3 jobs in 10 earn the badge. If the badge should be rare, 4.5 is too low a bar. If every good job should get it, the bar is too high.

</details>

### 17. Plumbing or cleaning

*The planning head has two events for a job. A: it is a plumbing job. B: it is a cleaning job.*

```python
A = jobs['service'] == 'Plumbing'
B = jobs['service'] == 'Cleaning'
print(A.sum(), B.sum())
print((A & B).sum())
print((A | B).sum(), len(jobs))
```

```text
14 12
0
26 50
```

What kind of events are A and B?

- **A.** Mutually exclusive, but not exhaustive: no job is both, and 24 jobs are neither
- **B.** Joint: the two events can happen together
- **C.** Exhaustive: together they cover every job
- **D.** Mutually exclusive and exhaustive: a job is always one or the other

<details><summary>Answer</summary>

**A.** Mutually exclusive, but not exhaustive: no job is both, and 24 jobs are neither

`A & B` is True where both masks are True. No job has two services, so the count is 0: the two events cannot happen together. That is **mutually exclusive**. `A | B` is True where at least one mask is True: 14 + 12 = 26 jobs. Nothing is counted twice, because the overlap is empty. But there are 50 jobs. The other 24 are electrical and AC repair jobs, so the two events do not cover everything: they are not **exhaustive**. These are two separate checks. "Mutually exclusive" asks: is the overlap empty? "Exhaustive" asks: is nothing left outside?

</details>

### 18. Fifty out of fifty?

*The growth head asks: how many jobs came from a customer who booked before **or** paid in the app? An analyst adds the two counts and reports: "50 out of 50. Every job is one or the other."*

**Spot the mistake.** Is the report right? Write the correct count, and say how many jobs are in neither group.

```python
before = jobs['repeat']
in_app = jobs['online']
print(before.sum() + in_app.sum(), len(jobs))
```

<details><summary>Answer</summary>

```text
50 50
```

The fix:

```python
print((before & in_app).sum())
print((before | in_app).sum())
print(before.sum() + in_app.sum() - (before & in_app).sum())
```

```text
14
36
36
```

Adding the two counts gives 20 + 30 = 50. It looks perfect, and it is wrong. 14 jobs are in **both** groups: the customer booked before and also paid in the app. The sum counts those 14 jobs twice. `|` counts every job once: 36. The rule: A or B = A + B - (A and B) = 20 + 30 - 14 = 36. So 50 - 36 = 14 jobs are in neither group: a new customer who paid in cash. The sum of 50 was an accident. It happened to equal the number of jobs.

</details>

### 19. Not late

*The operations head calls a job "late" when the customer waited more than 30 minutes. The question: how many jobs were on time?*

**Spot the mistake.** 15 jobs were late. The code says that 0 jobs were on time. That cannot be right: what went wrong? Fix it, and check the answer with a subtraction.

```python
late = jobs['wait'] > 30
print(late.sum())

on_time = ~jobs['wait'] > 30
print(on_time.sum())
```

<details><summary>Answer</summary>

```text
15
0
```

The fix:

```python
on_time = ~(jobs['wait'] > 30)
print(on_time.sum(), len(jobs) - late.sum())
print((~late).sum())
```

```text
35 35
35
```

`~` means **not**: it turns True into False and False into True. But it must get a True/False Series. Without brackets, Python applies `~` first, to the numbers in `wait`. On a whole number, `~` does something else: a wait of 12 becomes -13. Then the code asks which of those negative numbers are above 30: none. With brackets, the comparison runs first and `~` flips its answers: 35 jobs were on time. The check: every job is late or not late, so not late = all - late = 50 - 15 = 35. "Not late" is the **complement** of "late". An event and its complement always add up to everything.

</details>

## Part D · Challenge: question the number, then answer with data

*This part uses everything above, several tools in one answer.*

### 20. The link that one dot hides

*Two charts side by side use subplots: see "On your own" at the end of the class page. Or draw two separate charts.*

*The training head asks: do pros with more hours of training get better ratings? An analyst has ten pros and works out one number. It is almost 0, and the analyst is about to write: "Training does not help."*

What does this print? Then **write the code**: leave out the one pro who does not fit, and work out the correlation again. Draw the two scatter plots side by side, all ten pros on the left and the rest on the right, with the correlation in each title.

```python
pros = pd.DataFrame({
    'hours': [4, 8, 12, 16, 20, 24, 28, 32, 36, 40],
    'rating': [3.2, 3.5, 3.4, 3.9, 3.8, 4.3, 4.1, 4.6,
               4.8, 1.5]})
print(round(pros['hours'].corr(pros['rating']), 2))
```

<details><summary>Answer</summary>

```text
0.02
```

The code:

```python
rest = pros[pros['rating'] > 2]
r_all = round(pros['hours'].corr(pros['rating']), 2)
r_rest = round(rest['hours'].corr(rest['rating']), 2)
print(r_all, r_rest)

plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
sns.scatterplot(data=pros, x='hours', y='rating')
plt.title(f'All 10 pros: {r_all}')

plt.subplot(1, 2, 2)
sns.scatterplot(data=rest, x='hours', y='rating')
plt.title(f'Without the odd one: {r_rest}')

plt.tight_layout()
plt.show()
```

```text
0.02 0.96
```

![Two scatter plots side by side: on the left nine rising dots and one dot alone at the bottom right; on the right the nine dots in an almost straight rising line](img/practice/q20.png)

With all ten pros the correlation is 0.02: almost nothing. The scatter plot on the left shows why. Nine dots climb, from 3.2 at 4 hours to 4.8 at 36 hours. One dot sits alone at the bottom right: 40 hours of training and a rating of 1.5. It pulls against the climb, and the number falls to almost 0. `pros['rating'] > 2` is a mask that keeps the other nine. For them the correlation is 0.96: close to a straight line. The two charts stand side by side with `plt.subplot(1, 2, 1)` and `plt.subplot(1, 2, 2)`, and an f-string writes each number into its title. One far dot can make a correlation that is not there. It can also hide one that is.

**What it tells the business.** For nine pros out of ten, more training goes with a better rating. "Training does not help" would be the wrong report. But do not drop the tenth pro and stay silent. An outlier is a question: is 1.5 a typing mistake, a pro with only two jobs so far, or a real problem? Report both numbers, and say which pro you left out and why.

</details>

### 21. Does a late arrival cost a good rating?

*The operations head asks: when the pro arrives late, is a low rating more likely? Call a job late when the wait is above 30 minutes. Call a rating low when it is under 4.*

**Write the code.** Make the two events as masks, `late` and `low`. Count the jobs that are late, low, both, late or low, and neither. Then add the two masks to `jobs` as columns, and make a table of `late` against `low` in which each row adds up to 100. Draw it as stacked bars, and answer the head.

<details><summary>Answer</summary>

The code:

```python
late = jobs['wait'] > 30
low = jobs['rating'] < 4
print(late.sum(), low.sum(), (late & low).sum())
print((late | low).sum(), (~(late | low)).sum())

jobs['late'] = late
jobs['low'] = low
share = pd.crosstab(jobs['late'], jobs['low'],
                    normalize='index') * 100
print(share.round(1))

share.plot(kind='bar', stacked=True, figsize=(6, 4))
plt.legend(title='Low rating?', bbox_to_anchor=(1, 1))
plt.xticks(rotation=0)
plt.title('Low ratings: on time and late')
plt.xlabel('Late?')
plt.ylabel('Percent of the jobs')
plt.show()
```

```text
15 19 13
21 29
low    False  True
late
False   82.9   17.1
True    13.3   86.7
```

![Two stacked bars, each 100 tall: for jobs on time the low-rating part is 17.1 percent, for late jobs it is 86.7 percent](img/practice/q21.png)

Two masks make the two events. 15 jobs are late and 19 have a low rating. `&` counts the jobs in both: 13. `|` counts the jobs in at least one: 15 + 19 - 13 = 21. `~` flips that: 50 - 21 = 29 jobs were on time and well rated. Now the question itself. It compares two groups, late and on time, and the groups have different sizes: 15 and 35. So we need shares, not counts. The two masks become columns of `jobs`, and `pd.crosstab` with `normalize='index'` makes each row add up to 100. Of the 35 jobs on time, 17.1 percent got a low rating: 6 jobs. Of the 15 late jobs, 86.7 percent: 13 jobs.

**What it tells the business.** Yes. A late job gets a low rating about 6 times out of 7. A job on time gets one about 1 time in 6. This fits the correlation of -0.91 between `wait` and `rating`. The data shows that the two go together. That alone does not prove a cause. But here the wait comes first and the rating after, so cutting late arrivals is the first thing to try.

</details>

### 22. The palest square

*An analyst draws the correlation table as a heatmap in shades of blue, without numbers. The operations head points at the palest square and says: "Wait and rating: almost white. So waiting has almost nothing to do with the rating."*

```python
cols = ['minutes', 'bill', 'wait', 'rating', 'years']
c = jobs[cols].corr()

plt.figure(figsize=(6, 5))
sns.heatmap(c, cmap='Blues')
plt.title('Correlation, in shades of blue')
plt.show()
```

![A heatmap of the correlation table in blues, without numbers: a dark diagonal, a dark pair for minutes and bill, two almost white squares for wait and rating, and medium blue everywhere else](img/practice/q22.png)

Read the colour bar beside the grid first, then the squares. Which reading is right?

- **A.** The head is right: the palest square is the weakest link
- **B.** The palest square is the lowest number, about -0.9. It is one of the two strongest links in the table, and it is negative
- **C.** The palest square means that the cell is empty (NaN)
- **D.** Colours cannot be read at all without `annot=True`

<details><summary>Answer</summary>

**B.** The palest square is the lowest number, about -0.9. It is one of the two strongest links in the table, and it is negative

Check the number, and where the scale starts and ends:

```python
print(round(c.loc['wait', 'rating'], 2))
print(round(c.min().min(), 2), round(c.max().max(), 2))
```

```text
-0.91
-0.91 1.0
```

In `Blues`, dark is a high number and pale is a low number. And the scale does not start at 0. Read the colour bar: it runs from the smallest value in the table to the largest, here from -0.91 to 1. So the palest square is the most negative number, not the number nearest to 0. `wait` and `rating` have -0.91. Together with `minutes` and `bill` (0.92), that is the strongest link in the table. The numbers near 0, in the `years` row for example, are a medium blue: darker than the square the head pointed at. In the check, `c.min()` gives the smallest value of each column, and the second `.min()` gives the smallest of those. With `cmap='coolwarm', vmin=-1, vmax=1` the scale is fixed from -1 to +1 and 0 is in the middle: a strong negative link is dark blue, a strong positive link is dark red, and pale means near 0. That is the safer choice for a correlation table. And `annot=True` writes the numbers, so nobody has to guess from a colour.

**What it tells the business.** Read the scale before the colours. This reading would have sent the team away from its biggest problem: a long wait goes with a low rating, and only `minutes` and `bill` are tied as strongly.

</details>

### 23. Good, bad, or both?

*The quality head sorts the jobs into two groups for a report. Good: a rating of 4 or more. Bad: a rating of 4 or less. The report says: "31 good jobs and 24 bad jobs."*

31 + 24 is 55, but there are only 50 jobs. What does the code print? Where do the 5 extra jobs come from? Are the two events mutually exclusive? Are they exhaustive?

```python
good = jobs['rating'] >= 4
bad = jobs['rating'] <= 4
print(good.sum(), bad.sum(), len(jobs))
print((good & bad).sum())
print((good | bad).sum())
```

<details><summary>Answer</summary>

```text
31 24 50
5
50
```

A clean split:

```python
bad = jobs['rating'] < 4
print(good.sum(), bad.sum(), (good & bad).sum())
```

```text
31 19 0
```

A rating of exactly 4.0 passes both tests: `>= 4` and `<= 4`. Five jobs have it. They sit in both groups and are counted twice: 31 + 24 - 5 = 50. So the two events are **joint**, not mutually exclusive: they can happen together. They are exhaustive: the `|` count is 50, so every job is in at least one group. For a clean split, the two groups must not share a border: `>= 4` and `< 4`. Then the groups are 31 and 19. They add up to 50, the overlap is 0, and the events are mutually exclusive and exhaustive, like an event and its complement.

</details>

## Make your own

Ask the AI assistant in Colab: *"Make a small Pandas DataFrame for a home-services app: 30 jobs with a service, a city, the length of the job, the bill, the wait, a rating and two True/False columns. Let two number columns move together, and let one pair move in opposite directions. Then ask me 6 questions: three about the correlation table and its heatmap, and three about events: count A and B, A or B, and not A. Do not show the answers."* Say each answer aloud, then run the code. For every correlation, draw the scatter plot before you trust the number.
