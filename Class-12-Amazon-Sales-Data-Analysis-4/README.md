# Class 12 · Amazon Sales Data Analysis 4

The twelfth class of Data Foundations: the fourth topic on the online store, and the start of a new one. Last class we began **drawing** the table. These notes finish the charts that compare groups, draw **many columns at once**, and then take the first steps in **probability** on a new dataset: 360 one-day innings of Sachin Tendulkar.

**In class (16 December) we reached the heatmap.** The next three parts (the number without the picture, stacked bars, which chart) finish the charts: read them on your own. Probability opens the next class.

The questions in these notes:

| Who asks | The question |
|---|---|
| The operations team | Most deliveries are quick. How late are the late ones? |
| Category managers | Which category has the most uneven ratings? |
| The marketing team | Do products that say "durable" rate higher, category by category? |
| The pricing team | Prices, discount, rating: which of them move together? Every pair, in one picture |
| The pricing team | The same answer as numbers, with a colour for each |
| The quality team | Inside each price band, how are the ratings split? |
| An IPL team owner | Before we bid for a batter: how often did he score big, and did his team win then? |

Rows 1 to 3 are the charts of [Class 11](../Class-11-Amazon-Sales-Data-Analysis-3/README.md) that the class did not reach. Rows 4 to 6 are charts for three and more columns. Row 7 is the new topic.

The tool for each question is in [Which tool answered each question?](#which-tool-answered-each-question). The answers are in [The business questions, answered](#the-business-questions-answered).

**By the end of this class you can:**

- Read a box plot: the median, the middle half, the whiskers, the outliers.
- Compare groups with one box per category, and with grouped bars (`hue`).
- Draw every pair of number columns with `sns.pairplot`.
- Say what a correlation is, get it with `.corr()`, and colour a table of correlations with `sns.heatmap`.
- Say why a correlation must be checked against a picture.
- Count two category columns with `pd.crosstab`, and draw stacked bars.
- Say what probability is, and use the words experiment, outcome, sample space and event.
- Write an event as a mask, and combine events with `&` (and), `|` (or), `~` (not).

## How to use this folder

| File | What it is |
|---|---|
| [`index.html`](index.html) | The interactive class page. **Step by step** shows a little at a time (press → or Next). **Show everything** gives the whole class on one page. |
| [`Data-Foundations-Class-12-Amazon-Sales-Data-Analysis-4.ipynb`](Data-Foundations-Class-12-Amazon-Sales-Data-Analysis-4.ipynb) | The same examples as one notebook. Upload it to [Google Colab](https://colab.research.google.com/) and run the cells, nothing to install. |
| [`PRACTICE.md`](PRACTICE.md) | Practice questions on new business data, from warm-up to a Challenge band, each with an explained answer. |
| [`code/`](code/) | Every example from the class as a runnable file, in order. |
| [Data Visualization Cheat Sheet (PDF)](https://drive.google.com/file/d/1EDV3aiBRzw8zgGD7i0wj3mmCWOt541P4/view) | Every chart with its code, on a few pages. Opens in Google Drive. |
| [`img/`](img/) | Every chart of the class as a picture. Each one was drawn by the code shown above it. |

Run the code in Google Colab. The files in `code/` need the data files: the download lines are at the top of each file, and in [Our table so far, in one cell](#our-table-so-far-in-one-cell) below.

Two parts are marked **Extra**. They go one step further. Nothing after them depends on them. [On your own: several charts on one page](#on-your-own-several-charts-on-one-page), at the end, was not covered in class: study it yourself.

**Homework before the next class:** [get the Sachin data and explore it](#homework-get-ready-for-the-next-class). The whole next class uses it.

---

## Last class: three quick questions

- Last class we started **drawing** the table: histogram, count plot, KDE plot, scatter plot, line plot.
- Three questions. Say the answer, then pick.

**Question 1.** The HR team has the salary of 800 employees in one column. They ask: where do most salaries sit? Which chart?

- A. A count plot
- B. A histogram
- C. A scatter plot
- D. A line plot

<details><summary>Answer</summary>

**B. A histogram.** One column, and it holds numbers: cut it into bands and draw one bar per band. A count plot is for a category column. A scatter plot needs two number columns, and a line plot needs time.

![A histogram of 800 salaries: the tallest bars are in the middle, near 42 thousand rupees](img/r1-salary-histogram.png)

*Made-up numbers. The tallest bars show where most salaries sit.*

</details>

**Question 2.** A food app plots the delivery distance (x) against the rating of the order (y). The dots form a flat band: ratings between 3.5 and 4.5 at every distance. What does the chart say?

- A. A longer distance goes with a lower rating
- B. A longer distance goes with a higher rating
- C. The distance does not go with the rating
- D. The distance causes the rating

<details><summary>Answer</summary>

**C. The distance does not go with the rating.** If the two moved together, the band would rise or fall. A flat band means: knowing the distance tells you nothing about the rating.

![A scatter plot of delivery distance against rating: a flat band of dots near 4 at every distance](img/r2-flat-scatter.png)

*Made-up numbers. The band is flat from left to right.*

</details>

**Question 3.** A line chart of the average rating per week falls from the top of the chart to the bottom. The y axis runs from 4.30 to 4.40. How big is the fall?

- A. About 4 stars
- B. About 1 star
- C. It cannot be read from a chart
- D. About 0.1 of a star

<details><summary>Answer</summary>

**D. About 0.1 of a star.** Matplotlib zooms in on the values it gets, so a small change fills the whole chart. Read the axis before the shape.

![The same six weekly averages drawn twice: with the y axis from 4.30 to 4.40 the line falls steeply, with the y axis from 0 to 5 it is almost flat](img/r3-two-axes.png)

*The same six numbers. Left: the chart as Matplotlib draws it. Right: the full scale.*

</details>

**Read ahead: the first ideas of probability.** They are explained in the last part of this page, and the next class starts with them. Say what you think each one means, then look.

| The idea | In one line |
|---|---|
| **Probability** | how likely something is, from 0 (never) to 1 (always) |
| **Experiment, outcome** | an action whose result we cannot know before, and one of its results |
| **Sample space** | all the results that can happen |
| **Event** | the results we care about: "a century" |
| **Mutually exclusive, joint** | two events that cannot happen together, and two that can |
| **And, or, not** | both happen; at least one happens; it does not happen |

See it move: [Seeing Theory, chapter 1](https://seeing-theory.brown.edu/basic-probability/index.html) (Brown University, free): toss a coin 100 times on the screen.

Today: the four charts we did not reach, then charts for **many columns at once**, then a new topic: **probability**.

## The same numbers, two scales

**Chart 1, the steep line:** we say nothing about the axes. Matplotlib picks the scale.

```python
import matplotlib.pyplot as plt

weeks  = [1, 2, 3, 4, 5, 6]
rating = [4.40, 4.38, 4.37,
          4.34, 4.32, 4.30]

plt.plot(weeks, rating, marker='o')
plt.show()
```

![Six weekly ratings as Matplotlib draws them: the y axis runs from 4.30 to 4.40 and the line falls steeply](img/r4-scale-default.png)

- Matplotlib fits the axis to the values: 4.30 to 4.40. The fall looks steep.

**Chart 2, the flat line:** one new line, `plt.ylim(0, 5)`.

```python
import matplotlib.pyplot as plt

weeks  = [1, 2, 3, 4, 5, 6]
rating = [4.40, 4.38, 4.37,
          4.34, 4.32, 4.30]

plt.plot(weeks, rating, marker='o')
plt.ylim(0, 5)     # y axis: 0 to 5
plt.show()
```

![The same six ratings with the y axis from 0 to 5: the line is almost flat](img/r5-scale-ylim.png)

- **ylim** is short for **y limits**: where the axis starts, where it ends.
- Same six numbers. Now the fall is almost flat.

**The x axis works the same way**: `plt.xlim(start, end)`.

```python
import matplotlib.pyplot as plt

weeks  = [1, 2, 3, 4, 5, 6]
rating = [4.40, 4.38, 4.37,
          4.34, 4.32, 4.30]

plt.plot(weeks, rating, marker='o')
plt.ylim(4, 5)     # y axis: 4 to 5
plt.xlim(3, 6)     # x axis: 3 to 6
plt.xticks([3, 4, 5, 6])
plt.show()
```

![The same ratings with the x axis from week 3 to week 6 and the y axis from 4 to 5: weeks 1 and 2 are not on the chart](img/r6-scale-xlim.png)

- Only weeks 3 to 6 are on the chart. Weeks 1 and 2 are still in the list, but **the reader cannot see them**.
- `plt.xticks([...])` picks the marks that are written. Without it we get 3.0, 3.5, 4.0.

**Check yourself.** A bar chart of week 1 (4.40) and week 6 (4.30). Should its y axis start at 0?

- Yes, always for bars
- No, zoom in to show the difference
- It does not matter

<details><summary>Answer</summary>

**Yes.** We read a bar by its **height**. Cut the bottom off, and 4.40 looks six times as big as 4.30.

</details>

![Two bar charts of 4.40 and 4.30: with the y axis from 4.28 the first bar is six times as tall, with the y axis from 0 the bars are almost equal](img/r7-bars-cut.png)

*The same two numbers in both charts.*

- A line is read by its direction, so a line may zoom in.

**Before you show a chart to anyone:**

| Check | Why |
|---|---|
| Bars: start the y axis at 0 | the height is the message |
| A line that zooms in: say the range in the title | or a small fall looks like a crash |
| Two charts to compare: the same `ylim` on both | or the same height means two different numbers |
| `xlim` leaves something out: say so | the missing weeks may tell a different story |
| Write `ylim` and `xlim` before `plt.show()` | after it, the chart is already drawn |

The scale is **your** choice. Choose the one that shows the true size of the change.

## Our table so far, in one cell

*The analytics team: same store, same data. Bring back the table, with everything we have done to it.*

**Why the business needs this:** real analysis runs over many days. The first cell of each day rebuilds the table, so everyone starts from the same place.

A new Colab session starts empty. This cell downloads the two files again. Lines that start with `!` are commands for Colab, not Python.

```python
url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
url += "assets/000/101/214/original/amazon_data4.zip"
!wget -q $url
!unzip -o -q amazon_data4.zip
```

And this cell does **everything we have done to the table so far**, in one place. It also brings in the two chart libraries.

```python
import numpy as np  # np.nan marks an empty cell
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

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

df['contains_durable'] = df['about_product'].str.contains(
    'durable', case=False, na=False)  # ignore capitals

df['order_timestamp'] = pd.to_datetime(df['order_timestamp'])
df['day_name'] = df['order_timestamp'].dt.day_name()  # weekday
df['month'] = df['order_timestamp'].dt.month  # month number

big = df.groupby('category').filter(
    lambda g: len(g) >= 30)        # the 4 large categories
print(df.shape, big.shape)
```

```text
(1737, 20) (1717, 20)
```

- `df`: 1,737 rows and 20 columns, the same table as last class.
- `big`: only the four large categories, 1,717 rows. Five categories have 1 or 2 rows; a chart of them says nothing.
- `plt` is Matplotlib, `sns` is Seaborn. Seaborn draws, Matplotlib finishes: the title, the names, `plt.show()`.

## 1. The charts from last class: a number by a category

### Four categories, almost the same median

*Category managers: which category has the most uneven ratings? Where are the badly rated products?*

**The way we know**: one number per category.

```python
print(big.groupby('category')['rating'].median())
```

```text
category
Computers&Accessories    4.2
Electronics              4.1
Home&Kitchen             4.1
OfficeProducts           4.3
Name: rating, dtype: float64
```

- Almost the same: 4.1 to 4.3. So are all four equally good?
- A median is **one** value, the middle one. It says nothing about the bad products.

**More numbers, then**: `describe()` for each category.

```python
print(big.groupby('category')['rating'].describe().round(2))
```

```text
                       count  mean   std  min  25%  50%  75%  max
category                                                         
Computers&Accessories  638.0  4.16  0.24  3.0  4.0  4.2  4.3  5.0
Electronics            590.0  4.09  0.26  2.8  4.0  4.1  4.3  4.7
Home&Kitchen           438.0  4.05  0.32  2.3  3.9  4.1  4.2  4.8
OfficeProducts          31.0  4.31  0.15  4.0  4.2  4.3  4.4  4.5
```

- 32 numbers. The answer is in there, but nobody **sees** it.
- How many products are badly rated? Is the lowest one alone, or one of many? The table does not say.

We need a **picture** of the spread: a **box plot**. First we learn to read one, on nine numbers. Then we come back to the managers.

### A box plot: five numbers as a picture

*The operations team: most deliveries are quick. But how late are the late ones? Nine orders, in minutes.*

**Why the business needs this:** "usually 26 minutes, half the orders between 23 and 45, one took 89": a box plot says all of it at once. The circle is the order to investigate.

**The way we know**: `describe()`.

```python
mins = pd.Series([25, 23, 45, 34, 21, 23, 26, 67, 89])
print(mins.describe())
```

```text
count     9.000000
mean     39.222222
std      23.836830
min      21.000000
25%      23.000000
50%      26.000000
75%      45.000000
max      89.000000
dtype: float64
```

- `50%` is the **median**, the middle value (Class 10): 26 minutes.
- `25%` and `75%`: a quarter of the orders took 23 or less, three quarters took 45 or less.
- The mean, 39, is pulled up by the two slow orders.

**The tool: a box plot.** It draws these numbers.

```python
plt.figure(figsize=(4, 6))
plt.boxplot(mins)            # five numbers, drawn
plt.ylabel('Minutes')
plt.show()
```

**Check yourself.** One order took 89 minutes. How will the chart show it?

- As the top of the box
- As a separate circle, above the rest
- It is left out

<details><summary>Answer</summary>

**As a separate circle.** A value far from the rest is drawn on its own: an outlier.

</details>

![A box plot of nine delivery times: a box from 23 to 45, a line at 26, a whisker up to 67 and one circle at 89](img/01-boxplot-tiny.png)

![The same box plot lying down, with labels: smallest 21, 25 percent 23, median 26, 75 percent 45, whisker end 67, outlier 89](img/02-boxplot-parts.png)

*The same nine numbers, lying down, with a name on each part.*

| The part | What it shows |
|---|---|
| The box | the middle half of the values: from the 25% mark to the 75% mark (23 to 45) |
| The line in the box | the median (26) |
| The two whiskers | how far the other values reach (down to 21, up to 67) |
| A circle | a value far from the rest: more than one and a half box-lengths beyond the box (89) |

### Whisker or outlier: where is the line?

- A **whisker** is the thin line that comes out of the box. The name comes from a cat: the long hairs on its face.
- 67 is far. 89 is far. Why is one on the whisker, and the other a circle?

**Check yourself.** What decides it?

- The largest value is always the circle
- A limit: one and a half box-lengths from the box
- We choose it by eye

<details><summary>Answer</summary>

The box is 45 − 23 = **22** long. One and a half boxes: 1.5 × 22 = **33**.

</details>

![The box plot of the nine times with a dashed line at 78: the box is 22 long, one and a half boxes is 33, the whisker ends at 67 inside the limit and 89 is a circle outside it](img/02b-whisker-rule.png)

*The whisker does not go up to 78. It stops at the last real value before it: 67.*

- The limit is 45 + 33 = **78**.
- 67 is **inside** the limit. 89 is **outside**.

**The same rule in code:**

```python
q1 = mins.quantile(0.25)      # the 25% mark
q3 = mins.quantile(0.75)      # the 75% mark
box = q3 - q1                 # how long the box is
limit = q3 + 1.5 * box

print(box, limit)
print(mins[mins <= limit].max())     # the whisker ends here
print(mins[mins > limit].tolist())   # the circles
```

```text
22.0 78.0
67
[89]
```

- On the low side: 23 − 33 = −10. No order is below that, so the whisker stops at the smallest value, 21.

**Check yourself.** Change one order: 67 becomes 75. The box stays the same. What happens to the chart?

- 75 becomes a circle
- The box gets longer
- The whisker stretches to 75

<details><summary>Answer</summary>

**The whisker stretches to 75.** 75 is still below the limit, 78.

</details>

**Whisker**: the last value inside the limit. **Outlier**: any value past the limit.

### Why one and a half boxes? Why not 1, or 2?

- Take **1,000 ordinary delivery times**. Nothing went wrong with any of them.
- A good limit should raise almost no alarm here.

**Check yourself.** We draw the limit at 1 box, at 1.5 boxes and at 2 boxes. Which one gives the most circles?

- 2 boxes
- 1 box
- All the same

<details><summary>Answer</summary>

**1 box: 43 circles.** Too strict: 43 false alarms on ordinary orders.

</details>

![The same 1,000 made-up delivery times drawn three times: 43 circles with a limit of 1 box, 7 with 1.5 boxes, 1 with 2 boxes](img/02d-why-one-and-a-half.png)

*Made-up times, the same 1,000 in all three charts.*

- **2 boxes: 1 circle.** Too loose: an order must be very strange to be noticed.
- **1.5 boxes: 7 circles in 1,000.** Few false alarms, and strange orders still stand out.

- No formula proves 1.5. It is a **balance** that people agreed on.
- You can change it: `plt.boxplot(mins, whis=2)`.

1.5 is a balance: not too many false alarms, not too many missed.

### Ratings by category: four boxes side by side

*Category managers: which category has the most uneven ratings? Where are the badly rated products?*

**Why the business needs this:** the quality team now knows where to look first: the low circles of Home&Kitchen. An average per category would have sent them nowhere.

**Back to the managers.** Now we can read a box plot, so draw one box per category. `x` is the category, `y` is the number.

- `x='category',`: one box for each value
- `y='rating',`: the numbers inside each box
- `data=big`: the four large categories

```python
plt.figure(figsize=(10, 6))
sns.boxplot(data=big, x='category',   # one box per category
            y='rating',               # of this number
            color='skyblue')
plt.title('Ratings by category')
plt.show()
```

**Check yourself.** Which category has the longest tail of low ratings?

- Electronics
- Home&Kitchen
- OfficeProducts

<details><summary>Answer</summary>

**Home&Kitchen.** Its box sits lowest (3.9 to 4.2), and its circles go furthest down, to 2.3: its quality is uneven.

</details>

![Four box plots of rating, one per category: similar medians, Home and Kitchen with the lowest box and many low circles down to 2.3](img/03-boxplot-by-category.png)

- The four middle lines are close together. The medians did not show the difference; the circles do.
- OfficeProducts: a small, tight box, the highest median (4.3), nothing below 4.0. But it has only 31 rows.
- Each circle is one row far from the rest: a product to open and check.
- The boxes stand in the order the categories first appear in the table, not from A to Z.

**Quiz 1.** In a box plot, what does the line inside the box show?

- A. The mean of the values
- B. The most common value
- C. The largest value
- D. The median: half the values are below it, half above

<details><summary>Answer</summary>

**D. The median.** The box runs from the 25% mark to the 75% mark, and the line inside is the 50% mark: the middle value. The mean is not drawn.

</details>

**When to use a box plot:** you have **one number** and **several groups**, and you ask "which group is uneven, and what is far from the rest?" For one group and its shape, use a histogram.

### Extra: a violin plot, a box plot with a shape

**Extra.** One more use of the tools. Nothing after it depends on it.

*The quality team: the same ratings. Where exactly do they pile up inside each category?*

**Why the business needs this:** two categories can have the same median and the same box, and still look different inside. The violin shows it.

- A box plot shows five numbers. It does not show **where the values crowd**.
- **A violin plot** is a KDE curve for each group, turned on its side and mirrored. Wide means many rows there.

```python
plt.figure(figsize=(10, 6))
sns.violinplot(data=big, x='category', y='rating',
               inner='quartile',     # lines at 25, 50, 75%
               color='skyblue')
plt.title('Ratings by category')
plt.show()
```

![Four violin plots of rating by category: wide near 4.1 to 4.3, Home and Kitchen with a long thin neck down to about 2.3](img/04-violin-by-category.png)

- Each violin is widest near 4.1 to 4.3: that is where the ratings crowd.
- The dashed lines inside are the 25%, 50% and 75% marks: the box, drawn as lines.
- Home&Kitchen has a long thin neck going down: a few very low ratings. The box plot showed them as circles.
- The tips go a little past the real values (the smoothing again).

|   | Box plot | Violin plot |
|---|---|---|
| Shows | the median, the middle half, the outliers one by one | the shape: where the values crowd |
| Best for | a report: clear numbers, clear outliers | comparing shapes, with many rows per group |
| Weak when | two groups have the same box but different shapes | a group has very few rows: the curve is a guess |

### Extra: the bell curve and the box plot

**Extra.** One more use of the tools. Nothing after it depends on it.

**Why the business needs this:** banks look twice at a payment far outside your usual range. A delivery team looks first at the orders past the limit.

- Many things pile up near the middle, with few values far away: heights, or delivery times on a normal day. Drawn as a curve, that is a **bell**: the **normal distribution**.
- **Standard deviation** (`std`, Class 3): how far from the mean the values usually are.

**Check yourself.** Put the box plot on top of the bell. Where do the whiskers end?

- At the mean
- At 1 standard deviation
- Near 2.7 standard deviations

<details><summary>Answer</summary>

**Near 2.7 standard deviations** on each side.

</details>

![A box plot drawn above a bell curve with mean 30 and standard deviation 5: the box from 26.6 to 33.4 covers the middle half, the limits are at 16.5 and 43.5, and the small red tails outside them are the outliers](img/02c-bell-and-box.png)

*Made-up orders: mean 30 minutes, standard deviation 5.*

- Between the two limits: **99.3%** of the values. Outside: about **7 in 1,000**.
- So on bell-shaped data a circle means: **this almost never happens**.

- **Does a box plot need a bell?** No. It uses positions (the 25% and 75% marks), not the mean or `std`.
- Try the bell rule on our nine orders:

```python
print(mins.mean(), mins.std())
print(mins.mean() + 2.7 * mins.std())
```

```text
39.22222222222222 23.836829580387665
103.58166208926892
```

- This limit is about 104, so **89 would look normal**.
- Why: 89 itself pulls the mean and the `std` up. It hides itself.
- The box hardly moves for one huge value. That is why a box plot finds it.

**Why it matters: an outlier is a question, not a mistake.**

| We find | We do |
|---|---|
| A typing mistake: 890 minutes for 89 | correct it, or remove it and say so |
| A real, rare event: rain, a lost rider | keep it, and find the reason |
| Another kind of order: from a far city | study it as its own group |

### Grouped bars: two categories at once

*The marketing team: do products that say "durable" get better ratings? Show it category by category.*

**Why the business needs this:** the word "durable" in a description does not lift the rating. Marketing should not expect the word alone to do it.

- One number (the rating), split by **two** categories: the category, and whether the description says "durable".
- **The way we know** has two moves: **split** the rows into two tables, then take the **average per category** in each.

![Five rows split by the durable column into two tables, then the average rating per category in each](img/05a-split-then-average.png)

*Five made-up rows. In Kitchen, durable: (4.0 + 3.8) / 2 = 3.9.*

**First, the durable ones:**

```python
# the rows where contains_durable is True
durable = big[big['contains_durable'] == True]

# their average rating, per category
print(durable.groupby('category')['rating'].mean().round(2))
```

```text
category
Computers&Accessories    4.15
Electronics              4.13
Home&Kitchen             3.94
Name: rating, dtype: float64
```

- Three rows only: no OfficeProducts row says "durable".

**Then the others.** The same code, with `False`:

```python
# the rows where contains_durable is False
others = big[big['contains_durable'] == False]

# their average rating, per category
print(others.groupby('category')['rating'].mean().round(2))
```

```text
category
Computers&Accessories    4.17
Electronics              4.09
Home&Kitchen             4.06
OfficeProducts           4.31
Name: rating, dtype: float64
```

- Now compare the two lists, line against line: 4.15 and 4.17, 4.13 and 4.09 ... Slow. A chart does it at a glance.

- **The tool: `sns.barplot` with `hue`.** It takes the **mean** of `y` for each bar. No groupby needed.
- `hue` takes one more column and gives each of its values a **colour**.

- `x='category', y='rating',`: one group of bars per category; height: the mean rating
- `hue='contains_durable',`: inside each group: one bar per value
- `errorbar=None`: no extra marks on the bars

A styling tip: `loc=` says where the legend goes. The tops of the bars carry the answer, so we keep the legend away from them.

```python
plt.figure(figsize=(10, 6))
sns.barplot(data=big, x='category', y='rating',
            hue='contains_durable',   # two bars per category
            errorbar=None)            # plain bars
plt.legend(title='Says durable?',
           loc='lower right')         # off the bar tops
plt.title('Average rating: durable or not')
plt.ylabel('Average rating')
plt.show()
```

**Check yourself.** Do the "durable" bars stand taller?

- Yes, clearly taller
- No: about the same height
- Much shorter

<details><summary>Answer</summary>

**About the same height.** Every bar is near 4.1.

</details>

![Grouped bars of average rating per category, one bar for products that say durable and one for the others: all near 4.1, OfficeProducts has one bar only](img/05-grouped-bars.png)

- Saying "durable" does not go with a higher rating. In Home&Kitchen it is a little lower: 3.94 against 4.06.
- OfficeProducts has one bar: none of its rows says "durable".
- The "durable" bars stand on 262, 70 and 48 ratings. A small gap on 48 ratings is weak evidence.
- A chart shows what goes together. It does not show what causes what.

**Block recap.** A number by a category: `sns.boxplot` (or `sns.violinplot`). Add `hue` for one more category: grouped bars. That is two columns, and sometimes three. Next: many columns at once.

**When to use a bar plot:** to compare **one number** (an average, a total) across **groups**. One bar per group: the taller the bar, the bigger the number.

### Bar plot: average or total? And is it a histogram?

**The code.** `x`: the groups. `y`: the number. Seaborn takes the **average** by itself.

```python
plt.figure(figsize=(8, 4))
sns.barplot(data=big, x='category',
            y='discounted_price',    # the number
            errorbar=None, color='skyblue')
plt.title('Average price')
plt.show()
```

![A bar plot of the average price paid per category: Electronics is by far the tallest](img/05b-bar-average.png)

- An average Electronics order: about ₹5,550. An average Computers&Accessories order: about ₹690.

**I want the total.** Add one line: `estimator='sum'`.

```python
plt.figure(figsize=(8, 4))
sns.barplot(data=big, x='category',
            y='discounted_price',
            estimator='sum',         # total, not average
            errorbar=None, color='skyblue')
plt.title('Total sales')
plt.show()
```

![The same bar plot with the total per category](img/05c-bar-total.png)

- Electronics brings in the most: about ₹32.6 lakh. The small `1e6` at the top means: times 10 lakh (1,000,000).
- Average answers "how costly is one order?". Total answers "where does the money come from?".

A bar plot and a histogram both have bars. What is the difference?

![Left: a bar plot with four separate bars, one per category. Right: a histogram of ratings, bars side by side along a number line](img/05d-bar-or-histogram.png)

|   | Count plot | Bar plot | Histogram |
|---|---|---|---|
| You give | a group | a group and a number | a number |
| Height is | how many rows | the average or the total | how many rows in each range |
| It answers | how many orders per category? | what is the average price per category? | where do most ratings sit? |
| Code | `sns.countplot(x=)` | `sns.barplot(x=, y=)` | `sns.histplot(x=)` |

**Count plot**: how many in each group. **Bar plot**: how much in each group. **Histogram**: how the numbers are spread.

## 2. Many columns at once

### A pair plot: every pair of columns, in one grid

*The pricing team: price paid, label price, discount, rating. Which of these move together? I do not want six separate charts.*

**Why the business needs this:** one line of code shows which pairs deserve a closer look. Here: the two prices move together, and the rating moves with nothing.

- Four number columns make **six pairs**. **The way we know**: one scatter plot for each pair. Six cells.
- **The tool: `sns.pairplot`.** Give it the columns. It draws every pair.

- `cols = [...]`: the number columns to compare
- `df[cols]`: the table with only those columns (Class 6)
- `sns.pairplot(data=...)`: one small chart for every pair

```python
cols = ['discounted_price', 'actual_price',
        'calculated_discount', 'rating']

sns.pairplot(data=df[cols])   # every pair, in one grid
plt.show()
```

**Check yourself.** Four columns. How many small charts will it draw?

- 4
- 6
- 16

<details><summary>Answer</summary>

**16: a grid of 4 by 4.** Each row is one column of the table, and each column of the grid is one too.

</details>

![A grid of 16 small charts for four columns: histograms on the diagonal, scatter plots everywhere else; the two prices form a rising band, the ratings stay near 4 in every chart](img/06-pairplot.png)

- On the diagonal a column meets itself. A scatter plot would be a straight line, so Seaborn draws its **histogram** there.
- Every pair appears twice: above the diagonal, and below it with the two axes swapped. Six pairs, drawn twice, plus four histograms.
- **Read one chart:** the name on its left is the y axis, the name under it is the x axis.
- `actual_price` against `discounted_price`: a tight rising band. A higher label price goes with a higher price paid.
- The `rating` row: nothing rises and nothing falls. The ratings sit near 4 at every price and at every discount.

**A cleaner version.** Three switches.

- `corner=True`: draw only the lower half: no repeats
- `diag_kind='kde'`: a smooth curve in place of each histogram
- `plot_kws={'alpha': 0.5}`: switches for the small scatter plots: see-through dots

```python
sns.pairplot(data=df[cols],
             corner=True,              # the lower half only
             diag_kind='kde',          # curves on the diagonal
             plot_kws={'alpha': 0.5})  # see-through dots
plt.show()
```

![The same pair plot with only the lower half of the grid, smooth curves on the diagonal and see-through dots](img/07-pairplot-corner.png)

- Ten charts in place of sixteen. Nothing is lost: the upper half was a mirror.
- The see-through dots show the crowd: dark where many rows overlap. Most rows are cheap products.
- The curves on the diagonal are the KDE plots of last class: one tall peak for each price, a hill near 60 for the discount.

### Correlation: "they move together", as one number

*The pricing team: "a tight rising band" is a feeling. Give me a number that I can put in a report.*

**Why the business needs this:** a number can be compared and ranked. "Price and sales: -0.96" goes into a report; "the dots go down" does not.

- Six products from last class: the price, and the units sold. The dots went down to the right.
- **The tool: `.corr()`.** It takes two number columns and gives **one number**, from -1 to +1. The number is called the **correlation**.

```python
t = pd.DataFrame({'price': [200, 500, 800, 1500, 3000, 4000],
                  'sold': [90, 70, 65, 40, 20, 12]})
print(round(t['price'].corr(t['sold']), 2))
```

**Check yourself.** Costlier products sold fewer. Where will the number be?

- Near +1
- Near 0
- Near -1

<details><summary>Answer</summary>

**-0.96: near -1.** The minus sign says: when one goes up, the other goes down.

</details>

```text
-0.96
```

- The size, 0.96 of 1, says: the dots are close to a straight line.

**How to read the number.**

![Five small scatter plots with their correlation: plus 1 is a rising straight line, plus 0.7 a rising cloud, 0 a cloud with no direction, minus 0.7 a falling cloud, minus 1 a falling straight line](img/08-correlation-scale.png)

*Made-up dots. The number above each picture is its correlation.*

| The number | Read it as |
|---|---|
| Near **+1** | they rise together, close to a straight line |
| Near **0** | no straight-line link: knowing one tells you little about the other |
| Near **-1** | one rises, the other falls, close to a straight line |
| In between | a rule of thumb: 0.7 and more is strong, under 0.3 is weak. The sign gives the direction |

### Every pair of our columns, as a number

*The pricing team: now our own table. One number for every pair of columns.*

**Why the business needs this:** this table ranks every pair at once. The pricing team reads one row to see what moves with the rating: almost nothing.

- Called on a **table**, `.corr()` takes every pair of its columns. The result is a table too.
- `rating_count` is new here: how many ratings the product has.

- `df[corr_cols]`: five number columns
- `.corr()`: the correlation of every pair
- `.round(2)`: two decimals, to read it

```python
corr_cols = ['rating', 'discounted_price', 'actual_price',
             'rating_count', 'calculated_discount']
corr_matrix = df[corr_cols].corr()
corr_matrix.round(2)
```

**Check yourself.** The first number is `rating` with `rating`. What is the correlation of a column with itself?

- 0
- 1
- 5

<details><summary>Answer</summary>

**1.** A column moves exactly with itself. So the diagonal is all 1.

</details>

- The table is a mirror: `rating` with `actual_price` is the same number as `actual_price` with `rating`.
- The largest one off the diagonal: **0.96**, the label price with the price paid.
- The `rating` row: 0.10, 0.11, 0.11, -0.15. All weak.
- 25 numbers. Finding the large ones takes reading. A picture is faster.

|   | rating | discounted_price | actual_price | rating_count | calculated_discount |
|---|---|---|---|---|---|
| rating | 1.00 | 0.10 | 0.11 | 0.11 | -0.15 |
| discounted_price | 0.10 | 1.00 | 0.96 | -0.03 | -0.25 |
| actual_price | 0.11 | 0.96 | 1.00 | -0.04 | -0.13 |
| rating_count | 0.11 | -0.03 | -0.04 | 1.00 | 0.01 |
| calculated_discount | -0.15 | -0.25 | -0.13 | 0.01 | 1.00 |

### A heatmap: the numbers, as colours

*The pricing team: 25 numbers again. Colour them, so that my eye finds the strong ones.*

**Why the business needs this:** discounts do not buy better ratings, and neither does a high price. To lift ratings the store must work on the product and the service.

**The tool: `sns.heatmap`.** Give it a table of numbers. It draws one coloured square per number.

```python
sns.heatmap(corr_matrix)      # one coloured square per number
plt.show()
```

![A heatmap of the correlation table with no numbers: a light diagonal, one more light pair of squares for the two prices, the rest dark](img/09-heatmap-plain.png)

- Light squares are high, dark squares are low. The bar on the right is the scale.
- The light diagonal is the row of 1s. One more pair is light: the two prices.
- But what is the exact value of a square? The colour alone does not say.

**Finish it.** Three switches, and a title.

- `annot=True`: write the number in each square
- `fmt='.2f'`: the format: two decimals
- `cmap='Blues'`: the colour map: light is low, dark is high

```python
plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix,
            annot=True,       # write the number in each square
            fmt='.2f',        # with two decimals
            cmap='Blues')     # light is low, dark is high
plt.title('How our number columns move together')
plt.show()
```

**Check yourself.** Leave out the diagonal. Which pair has the darkest square?

- `rating` and `actual_price`
- `actual_price` and `discounted_price`
- `rating_count` and `rating`

<details><summary>Answer</summary>

**The two prices: 0.96.** A higher label price goes with a higher price paid, almost on a line.

</details>

![The correlation heatmap in blues with the number in each square: the diagonal and the two prices (0.96) are dark, everything else is pale](img/10-heatmap-blues.png)

- `rating` with the two prices: 0.10 and 0.11. Costlier products are not rated higher. The scatter plot of last class said the same.
- `rating` with the discount: -0.15. A bigger discount goes with a slightly lower rating. It is weak.
- `rating_count`: near 0 with everything. A much-rated product is not a better-rated product.

**AI moment.** Ask the AI in Colab to explain the heatmap. Then check each sentence against the numbers. Does it say "causes" anywhere?

> "Explain this correlation heatmap to a manager in three plain sentences."

**Your turn: another colour map.** `coolwarm` gives negative numbers their own colour.

```python
plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, fmt='.2f',
            cmap='coolwarm',  # blue below 0, red above 0
            vmin=-1, vmax=1)  # the colours cover -1 to +1
plt.show()
```

![The same heatmap with a blue to red colour map from minus 1 to plus 1: positive squares are red, negative squares are light blue, squares near 0 are grey](img/11-heatmap-coolwarm.png)

- Red is above 0, blue is below 0, grey is near 0. The sign is visible at once.
- `vmin=-1, vmax=1` fixes the scale to the full range of a correlation. Without it, the colours stretch to the numbers in this table.
- `plt.colormaps()` lists every colour map by name.

**Quiz 2.** Two columns have a correlation of -0.9. What does this say?

- A. A strong link: when one goes up, the other goes down, close to a straight line
- B. A weak link between the two
- C. No link between the two
- D. A strong link that follows a curve

<details><summary>Answer</summary>

**A. A strong link, going opposite ways.** 0.9 is close to 1: strong. The minus sign: one rises while the other falls. Correlation measures how close the dots are to a straight line, not to a curve.

</details>

**In class (16 December) we reached this point.** The next three parts finish the charts: read them on your own. The next class starts with **probability**.

### Can we trust the number without the picture?

*The store head: if the number says it all, why draw anything? Just send me the correlations.*

**Why the business needs this:** one outlier can create a "strong link" or hide a real one. A decision on prices should never rest on a number nobody has drawn.

- A statistician, Francis Anscombe, made **four small tables**, each with 11 rows of x and y.
- In all four the correlation of x and y is **0.82**. The averages are the same too.

**Check yourself.** The four correlations are equal. Will the four scatter plots look alike?

- Yes: the same number, the same picture
- No: they can look very different

<details><summary>Answer</summary>

**They look nothing alike.**

</details>

![Four scatter plots with the same correlation, 0.82: a rising cloud, a curve, a straight line with one point far above it, and a column of points with one point far to the right](img/12-anscombe.png)

*Four tables of 11 rows each. The same correlation. Four different stories.*

- Table 1: a rising cloud. Here 0.82 is a fair summary.
- Table 2: a clean curve. A straight-line number is the wrong tool for it.
- Table 3: a perfect line and one outlier, which pulls the number down.
- Table 4: no link at all. One far point makes the whole 0.82.

> **Real case · 1973: Anscombe's quartet: same numbers, different pictures**
>
> - Francis Anscombe published the four tables in 1973, in a paper called "Graphs in Statistical Analysis".
> - The mean of x, the mean of y and the correlation agree across all four tables.
> - His point: a calculation and a graph should be read together.
>
> **First the pair plot, then the number. A correlation is a summary of a picture you have looked at.**
>
> Read: [Anscombe's quartet (Wikipedia)](https://en.wikipedia.org/wiki/Anscombe%27s_quartet)

### Stacked bars: the parts of a whole

*The quality team: take each price band. Inside it, how are the ratings split: below 4, around 4, above 4.2?*

**Why the business needs this:** complaints and refunds will come mostly from products under ₹20,000. That is where the quality checks should start.

- Two **category** columns now. We make both with `pd.cut` (Class 9): a price band and a rating band.
- **`pd.crosstab`** counts the rows for every pair of the two: a `pivot_table` that counts.

- `pd.crosstab(`: count the rows for each pair
- `df['price_range'],`: the rows of the result
- `df['rating_category'])`: the columns of the result

```python
df['price_range'] = pd.cut(df['actual_price'],  # a new column
    bins=[0, 5000, 20000, 50000, 140000],
    labels=['Low', 'Medium', 'High', 'Very High'])

df['rating_category'] = pd.cut(df['rating'],
    bins=[0, 3.9, 4.2, 5.0],
    labels=['Below 4', '4.0 to 4.2', 'Above 4.2'])

counts = pd.crosstab(df['price_range'],
                     df['rating_category'])
print(counts)
```

```text
rating_category  Below 4  4.0 to 4.2  Above 4.2
price_range                                    
Low                  318         612        428
Medium                57         135         58
High                   5          38         39
Very High              0           7         12
```

- One row per price band, one column per rating band. 318 rows are Low priced **and** rated below 4.
- Twelve numbers. To compare the bands you would add up each row first.

- **The tool: stacked bars.** One bar per row of the table. Its parts are stacked on top of each other.
- A table draws itself with `.plot`. Matplotlib does the drawing, so the `plt` lines work as before.

```python
counts.plot(kind='bar',       # a table can draw itself
            stacked=True,     # the parts on top of each other
            figsize=(10, 6))
plt.title('Ratings inside each price band')
plt.xlabel('Price band')
plt.ylabel('Number of rows')
plt.legend(title='Rating')
plt.xticks(rotation=0)        # the names stay level
plt.show()
```

**Check yourself.** Which bar will be the tallest?

- Low
- Medium
- Very High

<details><summary>Answer</summary>

**Low: 1,358 rows.** The height of a bar is the number of rows in that price band.

</details>

![Stacked bars of the number of rows per price band, split by rating band: the Low bar is far the tallest (1,358 rows), Medium is short, High and Very High are tiny](img/15-stacked-counts.png)

- The colours split each bar by rating. In Low all three colours are thick.
- High (82 rows) and Very High (19) are so short that their split cannot be read.
- A stacked bar of counts answers "how many?" first. For "what share?" the bars must be made equal.

**Each bar to 100.** `normalize='index'` turns each row into shares of that row.

```python
share = pd.crosstab(df['price_range'],
                    df['rating_category'],
                    normalize='index') * 100   # each row: 100
print(share.round(1))
```

```text
rating_category  Below 4  4.0 to 4.2  Above 4.2
price_range                                    
Low                 23.4        45.1       31.5
Medium              22.8        54.0       23.2
High                 6.1        46.3       47.6
Very High            0.0        36.8       63.2
```

- Each row now adds up to 100. In the Low band, 23.4 percent of the rows are rated below 4.

```python
share.plot(kind='bar', stacked=True, figsize=(10, 6))
plt.title('Ratings inside each price band, in percent')
plt.xlabel('Price band')
plt.ylabel('Percent of the rows of the band')
plt.legend(title='Rating',
           bbox_to_anchor=(1, 1))   # outside, on the right
plt.xticks(rotation=0)
plt.show()
```

**Check yourself.** In which price bands is a rating below 4 rare?

- Low and Medium
- High and Very High
- It is the same in every band

<details><summary>Answer</summary>

**High and Very High.** Below 4: about 23 percent in Low and Medium, 6 percent in High, none in Very High.

</details>

![The same stacked bars with every bar 100 percent tall: the share of ratings below 4 shrinks from about 23 percent in Low and Medium to 6 percent in High and 0 in Very High](img/16-stacked-percent.png)

- Above 4.2: 31.5 percent in Low, 63.2 percent in Very High.
- So the low ratings sit in the cheap products. The correlation of 0.11 was too coarse to show that.
- Careful: Very High has only 19 rows. Its bar is as tall as the others, and far less sure.
- With many groups a stacked bar gets hard to read. Then use grouped bars.

### Which chart? The map, with today's rows

*Every team: I have seen a dozen charts in two classes. Give me the short list.*

**Why the business needs this:** a chart is only as good as the question it answers. Pick the question first, then the chart, then check the picture against the numbers.

Last class the map ended at two columns. Today's rows: **say the chart**, then look.

| The business question uses | It asks | The chart |
|---|---|---|
| Several number columns | which pairs move together? | A pair plot |
| The same, as one number per pair | which links are strong? | `.corr()`, drawn as a heatmap |
| A number and two categories | how does it differ, group by group? | Grouped bars: `hue` |
| Two category columns | how is each group split? | Stacked bars |
| Two or more charts for one report | how do I put them on one page? | Subplots (on your own: after the Recap) |

**Four habits**, whatever the chart:

- **One story per chart.** Decide what the chart must show, then draw.
- **Keep it simple.** A title, names on the axes, few colours.
- **Know your reader.** A manager reads bars faster than a violin.
- **Try more than one.** The stacked counts hid what the percent bars showed.

- **Keep this open while you work:** [Data Visualization Cheat Sheet (PDF)](https://drive.google.com/file/d/1EDV3aiBRzw8zgGD7i0wj3mmCWOt541P4/view). Every chart with its code, on a few pages.
- It writes `df.corr()`. If the table also has text columns, write `df.corr(numeric_only=True)`.

**Quiz 3.** Which of these is **not** a correct reading during data exploration?

- A. A high standard deviation means that the values are more spread out
- B. If the mean and the median differ, the values may have a long tail on one side
- C. If the correlation is 0, the two columns have nothing to do with each other
- D. Outliers move the mean a lot, and the median much less

<details><summary>Answer</summary>

**C. A correlation of 0 does not mean "no link".** It means no **straight-line** link. The two columns can still be tied together by a curve. The other three readings are correct.

![Seven points on a U-shaped curve, y equals x squared; the correlation is exactly 0](img/17-zero-correlation-curve.png)

*y is fully decided by x here (y = x × x), and the correlation is 0. Zero means "no straight line", not "no link".*

</details>

**Block recap.** Many columns. Pictures of every pair: `sns.pairplot`. One number per pair: `.corr()`, coloured with `sns.heatmap`. Two categories: `pd.crosstab` and stacked bars.

## 3. Probability: the first steps

### A new topic: why probability?

*The mail app team: a new mail has arrived. Spam, or not? The model cannot be sure. So what should it tell us?*

**Why the business needs this:** every prediction a business uses is a probability: will this customer leave, is this payment a fraud, will this ticket confirm. To use a model you must read its number.

NumPy (fast arrays) → Pandas (tables) → Charts (pictures of tables) → **Probability (how likely?)** → Machine learning (models that predict)

*Where we are. The first three are done. Probability comes next, as a short refresher before machine learning.*

- A model almost never answers "yes" or "no". It answers with a number: **how likely**.
- **Probability** is that number. It runs from 0 (never) to 1 (always). 0.7 is the same as 70 percent.

**Check yourself.** The spam model says 0.7 for a mail. What does 0.7 mean?

- 70 percent of its words are spam words
- Of 100 mails like this one, about 70 are spam
- The mail is 70 percent read

<details><summary>Answer</summary>

**Of 100 mails like this one, about 70 are spam.** The model learnt that from old mails.

</details>

- The app then needs a rule: above 0.5, or above 0.9, send it to the spam folder. That choice is a business decision.

**You meet probabilities every day.**

| Where | What the number says |
|---|---|
| A keyboard, and an LLM | after "How are", the most likely next word is "you". An LLM picks every word it writes this way |
| A live cricket match | the win predictor on the screen: "India 64%" |
| A waitlisted train ticket | IRCTC shows a "CNF Probability", worked out from the bookings of earlier years (added in 2018) |
| A weather app | "80% chance of rain": on 10 days like this one, it rained on about 8 |

![Four bars for the next word after "How are": you 0.71, things 0.14, they 0.09, we 0.06](img/18-next-word.png)

*Made-up numbers. A keyboard, and an LLM, gives every possible next word a probability. The four add up to 1.*

Read: [IRCTC's confirmation probability (Business Standard, 2018)](https://www.business-standard.com/article/current-affairs/irctc-railway-passengers-know-probability-of-confirmation-of-wait-listed-tickets-top-5-facts-irctc-co-in-118052801340_1.html)

### Nobody can test everything

*A food company's quality head: lakhs of packets leave our factory every day. Are they all safe? We cannot open each one.*

**Why the business needs this:** quality checks, surveys, exit polls and A/B tests all judge the whole from a sample. Probability is the tool that says how sure the sample makes us.

**Check yourself.** In 2015, Maggi noodles were ordered off the shelves across India: tests had found too much lead. Did the food regulator test every packet in the country?

- Yes, every packet
- No: a few samples
- No test was done

<details><summary>Answer</summary>

**A few samples.** Testing destroys the packet, and there are crores of packets.

</details>

- So a decision about **all** packets was made from **some** packets.

> **Real case · 2015: Maggi noodles: a decision from a sample**
>
> - A sample picked up in Barabanki, Uttar Pradesh, was tested at the Central Food Laboratory in Kolkata: **17.2 ppm** of lead.
> - The limit was **2.5 ppm**. (ppm: parts in a million.)
> - 5 June 2015: the food regulator, FSSAI, ordered the noodles off the shelves.
> - 13 August 2015: the Bombay High Court set that order aside and asked for fresh tests. The company had questioned the lab results.
>
> **The fight was about the samples: how many, from where, tested how. When you judge the whole from a part, probability tells you how far to trust the part.**
>
> Read: [Maggi noodles safety concerns in India (Wikipedia)](https://en.wikipedia.org/wiki/Maggi_noodles_safety_concerns_in_India) · [the FSSAI order](https://mail.fssai.gov.in/upload/advisories/2018/02/5a93f6a4ded6dOrder_Nestle.pdf)

### A coin: ten tosses, and ten thousand

*The match referee: before the final the two captains toss a coin. How do we know the coin is fair?*

**Why the business needs this:** ten customer reviews say little, ten thousand say a lot. The same rule tells a business how much data it needs before it trusts a number.

**Check yourself.** You toss the coin 10 times: 6 heads, 4 tails. Is the coin unfair?

- Yes: heads came more often
- We cannot say from 10 tosses
- No: it is surely fair

<details><summary>Answer</summary>

**We cannot say.** A fair coin gives 6 or more heads in 10 tosses more than one time in three.

</details>

- Ten tosses are too few. The result is still mostly luck.

**Check yourself.** Now 10,000 tosses: 9,000 heads, 1,000 tails. Is the coin unfair?

- Yes
- We cannot say
- No

<details><summary>Answer</summary>

**Yes.** A fair coin lands near 5,000 heads in 10,000 tosses. 9,000 is far too many to be luck.

</details>

![The share of heads of a fair coin over 10,000 tosses: it jumps up and down in the first tosses and settles on the dashed line at 0.5](img/19-coin-tosses.png)

*Simulated tosses. The share of heads is wild at first and then settles at 0.5.*

- The computer tossed a fair coin 10,000 times. After 10 tosses: 6 heads. After 10,000: 4,977 heads.

- **The probability of an event is its share in the long run.** For heads on a fair coin: 1 in 2, or 0.5.
- A few tries can land anywhere. Many tries settle near the probability.

### A new dataset: 360 innings of Sachin Tendulkar

*An IPL team owner: at the auction we may bid crores for a batter. How often did he score big? And did his team win when he did?*

**Why the business needs this:** a team that bids on feelings overpays. A team that knows how often a batter delivers, and what that did for the result, bids with a number.

- To learn the method we use a record everyone knows: Sachin Tendulkar in one-day internationals (ODIs).
- One more download cell, then `read_csv`.

```python
url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
url += "assets/000/101/397/original/Sachin_ODI.csv"
!wget -q $url
```

```python
sachin_data = pd.read_csv('Sachin_ODI.csv')
print(sachin_data.shape)
sachin_data.head()
```

```text
(360, 14)
```

- **One row is one innings.** 360 innings, 14 columns, from February 1995 to March 2012.
- This is a part of his ODI career, not all of it: he played 463 ODIs and made 49 centuries. This file has 46 of them.

|   | runs | NotOut | mins | bf | fours | sixes | sr | Inns | Opp | Ground | Date | Winner | Won | century |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 13 | 0 | 30 | 15 | 3 | 0 | 86.66 | 1 | New Zealand | Napier | 1995-02-16 | New Zealand | False | False |
| 1 | 37 | 0 | 75 | 51 | 3 | 1 | 72.54 | 2 | South Africa | Hamilton | 1995-02-18 | South Africa | False | False |
| 2 | 47 | 0 | 65 | 40 | 7 | 0 | 117.50 | 2 | Australia | Dunedin | 1995-02-22 | India | True | False |
| 3 | 48 | 0 | 37 | 30 | 9 | 1 | 160.00 | 2 | Bangladesh | Sharjah | 1995-04-05 | India | True | False |
| 4 | 4 | 0 | 13 | 9 | 1 | 0 | 44.44 | 2 | Pakistan | Sharjah | 1995-04-07 | Pakistan | False | False |

**The columns we use.** Say what each holds, then look.

| The column | What it holds |
|---|---|
| `runs` | the runs he scored in that innings |
| `Opp`, `Ground`, `Date` | the other team, the place, the day |
| `Inns` | 1 if India batted first, 2 if India batted second |
| `Won` | `True` if India won the match |
| `century` | `True` if he scored 100 or more |

Career figures: [ESPNcricinfo](https://www.espncricinfo.com/story/sachin-tendulkar-odi-stats-analysis-way-ahead-of-the-pack-598341)

### His usual innings: the mean, or the median?

*An IPL team owner: give me one number: how many runs does he make in a usual innings?*

**Why the business needs this:** a team that plans for 43 runs every innings will be let down more often than not. The honest "usual" figure is the median, 30, with a real chance of a big score.

Two candidates. The **mean**: add all the runs, divide by 360. The **median**: sort the 360 scores, take the middle one.

```python
print(sachin_data['runs'].mean().round(1))
print(sachin_data['runs'].median())
```

**Check yourself.** The mean is 43.2. Did he reach 43 in half of his innings?

- Yes: that is what a mean says
- No: in fewer than half
- No: in more than half

<details><summary>Answer</summary>

**In fewer than half.** The median is 30: in half of the innings he scored 30 or less.

</details>

```text
43.2
30.0
```

- He scored more than the mean in only 138 of the 360 innings.

**The picture**, with last class's tools: a histogram and two lines.

```python
plt.figure(figsize=(8, 5))
sns.histplot(data=sachin_data, x='runs', bins=20)
plt.axvline(sachin_data['runs'].mean(), color='red',
            linestyle='--', label='Mean: 43.2')
plt.axvline(sachin_data['runs'].median(), color='green',
            label='Median: 30')
plt.legend()
plt.title('Runs per innings')
plt.show()
```

![A histogram of the runs per innings: the tallest bar is at 0 to 10, then the bars fall away in a long tail to 200; the median line at 30 is left of the mean line at 43.2](img/20-runs-histogram.png)

- The tallest bar is on the left: in 101 innings he scored under 10.
- A long tail runs to the right, up to 200. The 46 centuries pull the mean up, away from the median.
- **An interview point:** outliers move the mean. The median hardly moves.
- The same trap, elsewhere: one very large salary lifts the "average package" of a batch. Ask for the median.

### Three words: experiment, outcome, sample space

*An IPL team owner: before he walks in to bat: what can happen?*

**Why the business needs this:** listing what can happen comes before asking how likely it is. A risk that is missing from the list is never planned for.

Probability has three starting words. A coin first, then an innings.

| The word | It means | A coin | An innings |
|---|---|---|---|
| **Experiment** | an action whose result we cannot know before | toss it once | he bats in one ODI |
| **Outcome** | one result | heads | 47 runs |
| **Sample space** | all the results that can happen | heads, tails | 0, 1, 2, 3, and so on |

**The outcomes in our data.** `.unique()` gives each different score once (Class 6).

```python
sample_space = sachin_data['runs'].unique()
print(len(sample_space))
print(np.sort(sample_space)[:12])
print(56 in sample_space)
```

**Check yourself.** 360 innings. How many **different** scores?

- 360
- 200
- 122

<details><summary>Answer</summary>

**122.** Many scores came more than once: he was out for 0 in 14 innings.

</details>

```text
122
[ 0  1  2  3  4  5  6  7  8  9 10 11]
False
```

- The last line: he never scored exactly 56 in these innings.
- Could he have scored 56? Yes. So 56 is in the sample space. **The data shows the outcomes that did happen. The sample space holds all that can happen.**

### An event: the outcomes we care about

*An IPL team owner: I do not care whether he makes 47 or 48. I care about one thing: does he make a century?*

**Why the business needs this:** a business question is almost always an event: "the order is late", "the customer leaves", "the batter makes a century". Naming the event is the first step to measuring it.

- An **event** is a group of outcomes: the ones that answer our question.
- Event A, "a century": the outcomes 100, 101, 102, and so on. Event B, "a duck": the one outcome 0.
- In code an event is a **mask**: `True` for the innings where it happened (Class 6).

```python
A = sachin_data['runs'] >= 100     # event A: a century
B = sachin_data['runs'] == 0       # event B: a duck
print(A.sum(), B.sum(), len(sachin_data))
print(round(A.sum() / len(sachin_data), 2))
```

**Check yourself.** In about how many of 100 innings did he make a century?

- About 5
- About 13
- About 46

<details><summary>Answer</summary>

**About 13.** A century in 46 of the 360 innings: 46 / 360 = 0.13.

</details>

```text
46 14 360
0.13
```

- `.sum()` on a mask counts the `True` values.
- That share is our first probability from data: the number of innings where the event happened, divided by all innings.
- A duck: 14 of 360, about 4 in 100.

### Two events together: four words

*An IPL team owner: a century, a win, a duck. Can two of these happen in the same match?*

**Why the business needs this:** these four words decide which rule of probability applies. Next class each rule starts with one of them.

Take two events. Four words describe how they sit together. Say an example, then look.

| The word | It means | In our data |
|---|---|---|
| **Mutually exclusive** | they cannot both happen in one try | a century and a duck, in one innings |
| **Joint** | they can both happen in one try | he scores more than 50, and India wins |
| **Exhaustive** | together they cover every outcome | under 50 runs (239 innings), and 50 or more (121): 360 in all |
| **Independent** | one happening does not change the chance of the other | his score, and a coin you toss at home |

**Quiz 4.** A die is rolled once. Event A: an even number. Event B: a number above 3. The two events are:

- A. Joint: 4 and 6 are in both
- B. Mutually exclusive
- C. Exhaustive: they cover all six numbers
- D. Impossible

<details><summary>Answer</summary>

**A. Joint.** A is 2, 4, 6. B is 4, 5, 6. A roll of 4 or 6 makes both happen. They are not exhaustive: 1 and 3 are in neither.

</details>

**Question.** India won 184 of the 360 matches. Are "India won" and "the other team won" **exhaustive** events?

```python
print(sachin_data['Won'].value_counts())
```

- A. Yes: one of the two always happens
- B. No: a match can also be tied, or have no result
- C. Yes, because they are mutually exclusive
- D. No, because both can happen in one match

<details><summary>Answer</summary>

**B. No.** In this file 13 matches had no result and 3 were tied. `Won` is `False` for 176 matches, and only 160 of them were lost. Mutually exclusive and exhaustive are two different checks.

</details>

### A and B: both happen

*An IPL team owner: he scored more than 50, **and** India won. In how many matches?*

**Why the business needs this:** "a big score and a win" is the event the owner pays for. 73 of 360 is the count to start from. Is 73 a lot? Next class answers that.

- Two events, two masks. **A and B** is the part where both are `True`.
- In code: `&` between the two masks (Class 3). In maths it is written A ∩ B and called the **intersection**.

Two circles inside a box. The box is all 360 innings. Circle A: more than 50 runs (119 innings). Circle B: India won (184 innings). Where the circles overlap, both happened.

| Part of the picture | Innings |
|---|---|
| A only: more than 50 runs, India did not win | 46 |
| A and B: more than 50 runs, and India won | 73 |
| B only: India won, 50 runs or fewer | 111 |
| Neither | 130 |
| All innings | 360 |

- `event_A & event_B`: True only where both masks are True
- `sachin_data[...]`: keep those rows
- `== True`: True with no quote marks: a Boolean, not the text "True"

```python
event_A = sachin_data['runs'] > 50       # A: more than 50
event_B = sachin_data['Won'] == True     # B: India won

both = sachin_data[event_A & event_B]    # A and B
print(event_A.sum(), event_B.sum(), len(both))
```

**Check yourself.** 119 innings with more than 50 runs. 184 wins. How many innings are in both?

- 303
- 119
- 73

<details><summary>Answer</summary>

**73.** In 73 innings he scored more than 50 and India won.

</details>

```text
119 184 73
```

- It cannot be more than 119: "both" is a part of each circle.

**A and B** is only the overlap of the two circles:

| Part of the picture | Innings |
|---|---|
| A only: more than 50 runs, India did not win | 46 |
| A and B: more than 50 runs, and India won | **73** |
| B only: India won, 50 runs or fewer | 111 |
| Neither | 130 |
| All innings | 360 |

```python
both[['Opp', 'Ground', 'runs', 'century']].head()
```

- The first five of the 73 rows. Each is a match to show in a highlights reel.

|   | Opp | Ground | runs | century |
|---|---|---|---|---|
| 5 | Sri Lanka | Sharjah | 112 | True |
| 12 | Kenya | Cuttack | 127 | True |
| 13 | West Indies | Gwalior | 70 | False |
| 23 | Pakistan | Sharjah | 118 | True |
| 30 | Pakistan | Toronto | 89 | False |

**Another way you will see:** filter two tables, then keep the rows found in both with an inner `merge` (Class 8).

```python
rows_A = sachin_data[sachin_data['runs'] > 50]
rows_B = sachin_data[sachin_data['Won'] == True]
print(len(pd.merge(rows_A, rows_B, how='inner')))
```

```text
73
```

- The same 73. With no `on=`, the merge matches on every column, so it works only while no two rows of the table are identical.
- The mask with `&` is shorter and safer. Use it.

### A or B: at least one happens

*A sports channel: now the wider list: he scored more than 50, **or** India won. Any match worth a place in the highlights.*

**Why the business needs this:** "or" lists are how a business builds an audience: bought last month or opened the app this week. Counting the overlap twice inflates the audience and the budget.

- **A or B**: at least one of the two is `True`. Both together also counts.
- In code: `|` between the two masks. In maths: A ∪ B, the **union**.

```python
either = sachin_data[event_A | event_B]   # A or B
print(len(either))
```

**Check yourself.** A has 119 innings, B has 184. How many are in "A or B"?

- 303
- 230
- 73

<details><summary>Answer</summary>

**230, not 303.** Adding 119 and 184 counts the 73 innings of the overlap twice.

</details>

```text
230
```

- 119 + 184 - 73 = 230. Count the overlap once.

**A or B** is everything inside the two circles: 46 + 73 + 111 = 230.

| Part of the picture | Innings |
|---|---|
| A only: more than 50 runs, India did not win | **46** |
| A and B: more than 50 runs, and India won | **73** |
| B only: India won, 50 runs or fewer | **111** |
| Neither | 130 |
| All innings | 360 |

**Another way you will see:** glue the two filtered tables with `pd.concat`, then drop the repeats (Class 7).

```python
stacked = pd.concat([rows_A, rows_B])     # 119 + 184 rows
print(len(stacked), len(stacked.drop_duplicates()))
```

```text
303 230
```

- 303 rows after the glue: the 73 are in it twice. `drop_duplicates()` brings it to 230.
- Forget that step and every later count is wrong. The `|` mask cannot make this mistake.

**Quiz 5.** A café had 40 customers this morning. 20 bought tea, 15 bought coffee, and 5 of them bought both. How many bought tea **or** coffee?

- A. 35
- B. 20
- C. 15
- D. 30

<details><summary>Answer</summary>

**D. 30.** 20 + 15 counts the 5 who bought both twice. 20 + 15 - 5 = 30. The other 10 customers bought neither.

</details>

### Not A: the event does not happen

*An IPL team owner: and the other side: in how many innings did he **not** make a century?*

**Why the business needs this:** the misses matter as much as the hits. An owner who looks only at the 46 centuries forgets the 314 innings without one.

- **Not A**: every outcome outside A. In maths: A′, the **complement**.
- In code: `~` in front of a mask. It turns every `True` into `False`, and every `False` into `True`.

| A: a century | not A: no century | All innings |
|---|---|---|
| 46 | **314** | 360 |

A and "not A" never overlap, and together they fill the box: 46 + 314 = 360.

```python
century = sachin_data['runs'] >= 100
no_century = sachin_data[~century]        # not a century
print(len(no_century))
```

**Check yourself.** 46 centuries in 360 innings. How many rows will `no_century` have?

- 46
- 314
- 360

<details><summary>Answer</summary>

**314.** 360 - 46. An event and its complement always add up to everything.

</details>

```text
314
```

- Here `runs < 100` gives the same rows. `~` earns its place when the event is long: `~(event_A & event_B)` is "not both".
- A and "not A" are mutually exclusive **and** exhaustive.

**Block recap.** Events are masks. **And**: `A & B`, the overlap. **Or**: `A | B`, count the overlap once. **Not**: `~A`, everything else.

## Recap

- A box plot draws five numbers: the median, the middle half, the reach, and the outliers as circles.
- Many columns: a pair plot shows every pair, `.corr()` gives each pair one number, a heatmap colours the numbers.
- A correlation is a straight-line summary. Look at the picture before you trust it.
- Probability is a share in the long run, from 0 to 1. A few tries say little.
- An event is a mask. `&` is "and", `|` is "or", `~` is "not".

## Which tool answered each question?

Cover the last column, say the tool, then look.

| Who asked | The question | The tool |
|---|---|---|
| The pricing team | Prices, discount, rating: which of them move together? Every pair, in one picture | A pair plot: `sns.pairplot` |
| The operations team | Most deliveries are quick. How late are the late ones? | A box plot: `plt.boxplot` |
| The quality team | Inside each price band, how are the ratings split? | Stacked bars: `pd.crosstab`, then `.plot(kind='bar', stacked=True)` |
| Category managers | Which category has the most uneven ratings? | One box per category: `sns.boxplot` |
| An IPL team owner | Before we bid for a batter: how often did he score big, and did his team win then? | Events, with **and** (`&`), **or** (`\|`), **not** (`~`) |
| The pricing team | The same answer as numbers, with a colour for each | `.corr()` and a heatmap: `sns.heatmap` |
| The marketing team | Do products that say "durable" rate higher, category by category? | Grouped bars: `sns.barplot` with `hue` |

## The business questions, answered

| The question | Our answer |
|---|---|
| How late are the late deliveries? | Usually 26 minutes, half of them between 23 and 45. One took 89: the circle to investigate. |
| Which category has the most uneven ratings? | Home&Kitchen: the lowest box, and low ratings down to 2.3. |
| Do "durable" products rate higher? | No. The bars are almost equal in every category. |
| Which columns move together? | The label price and the price paid: 0.96. The rating moves with nothing: 0.10, 0.11, -0.15. |
| Inside each price band, how are the ratings split? | Ratings below 4 are about 23 percent of the rows under ₹20,000, 6 percent in the High band, and none in Very High. |
| How often did he score big, and did his team win then? | A century in 46 of 360 innings (0.13). More than 50 runs and a win: 73 innings. More than 50, or a win: 230. |

**Next class:** probability from its first step, then its rules, on the same 360 innings. "Given that he scored more than 50, how often did India win?"

## Homework: get ready for the next class

### Homework 1: download the Sachin data, and keep it

**Homework before the next class.** The whole next class uses this data. We have not opened it in class yet: this part works on its own.

Open a new Colab notebook. Name it **Sachin ODI**. Run these two cells.

```python
url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
url += "assets/000/101/397/original/Sachin_ODI.csv"
!wget -q $url
```

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sachin_data = pd.read_csv('Sachin_ODI.csv')
print(sachin_data.shape)
```

```text
(360, 14)
```

- You see `(360, 14)`? The data is ready: 360 innings, 14 columns.
- You see `FileNotFoundError`? Run the download cell again.

**Keep a copy.** Colab deletes its files when the session ends. This cell saves the file on your own computer:

```python
from google.colab import files
files.download('Sachin_ODI.csv')
```

Next time: upload it with the folder icon on the left, or run the download cell again.

Come to the next class with the notebook open and `(360, 14)` on the screen.

### Homework 2: explore it, ten minutes a part

**Homework before the next class.** The whole next class uses this data. We have not opened it in class yet: this part works on its own.

Write the code first. The last column is a hint. Then open the answer.

**Part A. Count.**

|   | Find out | Start with |
|---|---|---|
| 1 | In how many innings did he score 0? | a mask, then `.sum()` |
| 2 | In how many did he score more than 50? | a mask |
| 3 | How many matches did India win? What share is that? | `.sum()`, then `.mean()` on `Won` |
| 4 | In how many innings did he hit a six? | the column `sixes` |
| 5 | Which three teams did he face most? | `value_counts` |

<details><summary>Answer</summary>

```python
s = sachin_data.copy()             # work on a copy

print((s['runs'] == 0).sum())                  # 1
print((s['runs'] > 50).sum())                  # 2
print(s['Won'].sum(), s['Won'].mean().round(2))  # 3
print((s['sixes'] > 0).sum())                  # 4
print(s['Opp'].value_counts().head(3))         # 5
```

```text
14
119
184 0.51
92
Opp
Sri Lanka    63
Australia    61
Pakistan     59
Name: count, dtype: int64
```

</details>

**Part B. Clean and group.**

|   | Find out | Start with |
|---|---|---|
| 6 | In which year did he score the most runs? | `pd.to_datetime`, `.dt.year`, `groupby` |
| 7 | `mins` (minutes at the crease) is stored as text. Why? What is its median? | `value_counts`, then `pd.to_numeric` |

<details><summary>Answer</summary>

```python
s = sachin_data.copy()

s['Date'] = pd.to_datetime(s['Date'])          # 6
s['year'] = s['Date'].dt.year
total = s.groupby('year')['runs'].sum()
print(total.sort_values(ascending=False).head(2))

print((s['mins'] == '-').sum())                # 7
mins = pd.to_numeric(s['mins'], errors='coerce')
print(mins.median())
```

```text
year
1998    1894
1996    1580
Name: runs, dtype: int64
22
55.0
```

- In 22 innings the minutes are missing, and a `-` is written there. One dash makes the whole column text.

</details>

**Part C. Draw.** 8: his runs when India won, and when India did not win. One box for each.

<details><summary>Answer</summary>

```python
print(sachin_data.groupby('Won')['runs'].median())

sns.boxplot(data=sachin_data, x='Won', y='runs',
            color='skyblue')
plt.title('His runs: India did not win, India won')
plt.show()
```

```text
Won
False    18.0
True     39.0
Name: runs, dtype: float64
```

![Two box plots of his runs: in matches India did not win the median is 18, in matches India won it is 39](img/21-homework-runs-won.png)

- The median is 39 when India won, and 18 when India did not. The two go together. The chart does not say that one caused the other.

</details>

**Part D. The question for the next class.** 9: make this table.

```python
s = sachin_data.copy()
s['over_50'] = s['runs'] > 50
print(pd.crosstab(s['over_50'], s['Won']))
```

```text
Won      False  True 
over_50              
False      130    111
True        46     73
```

- He scored more than 50 in 46 + 73 = 119 innings.
- **10: look only at those 119.** In what share of them did India win? Compare it with question 3. Bring your answer to class.

- **Want to read further?** We start with events, and, or, not. After them come four rules: the **addition rule** (A or B), the **multiplication rule** (A and B), **conditional probability** ("given that"), and **Bayes' theorem**.
- [Seeing Theory, chapter 2](https://seeing-theory.brown.edu/compound-probability/index.html) shows them with pictures you can move.

Question 10 is conditional probability. You will have done it before you learn its name.

## On your own: several charts on one page

### On your own 1: two charts on one page (subplots)

*The store head: for the monthly report I want the ratings by category and the ratings by month. Side by side, on one page.*

**Why the business needs this:** a report page compares charts side by side. One figure with subplots keeps them the same size and prints as one picture.

**On your own.** We did not cover this in class. Read it, run each cell in Colab, and answer the question.

- A **figure** is the page. It can hold several charts: **subplots**.
- `plt.subplot(rows, columns, which)`: cut the page into a grid, and pick one place. The places are counted from 1, row by row.

`plt.subplot(1, 2, ...)`: one row, two columns.

| place 1 | place 2 |
|---|---|

- `plt.subplot(1, 2, 1)`: a grid of 1 row and 2 columns: draw in place 1
- `plt.subplot(1, 2, 2)`: the same grid: now place 2
- `plt.tight_layout()`: space the charts so that nothing overlaps

Every `plt` or `sns` line goes to the place picked last.

```python
monthly = df.groupby('month')['rating'].mean()

plt.figure(figsize=(14, 6))        # one wide page

plt.subplot(1, 2, 1)               # 1 row, 2 columns: chart 1
sns.boxplot(data=big, x='category', y='rating',
            color='skyblue')
plt.xticks(rotation=45)
plt.title('Ratings by category')

plt.subplot(1, 2, 2)               # the same grid: chart 2
plt.bar(monthly.index, monthly.values, color='skyblue')
plt.xticks(monthly.index)
plt.title('Average rating by month')

plt.tight_layout()                 # keep the charts apart
plt.show()
```

![One figure with two charts side by side: four box plots of rating by category on the left, twelve bars of the average rating by month on the right, all near 4.1](img/13-subplots.png)

- One page, two charts. Each has its own title and its own axes.
- Left: the box plot of ratings by category. Right: the twelve monthly averages as bars.
- The bars start at 0, so all twelve look equal: 4.0 to 4.2. The line chart of last class zoomed in and showed the small slide. Read the axis.

**Check yourself.** A bigger report: `plt.subplot(2, 3, 5)`. Where does this chart go?

- Row 1, the last place
- Row 2, the middle place
- Row 2, the first place

<details><summary>Answer</summary>

**Row 2, the middle place.** Two rows of three: 1, 2, 3 in the first row, then 4, 5, 6.

</details>

`plt.subplot(2, 3, 5)`: two rows, three columns. The places are counted row by row.

| 1 | 2 | 3 |
|---|---|---|
| 4 | **5** | 6 |

### On your own 2: the same dots, coloured two ways

*The marketing team: price against rating again. Colour the dots by category, and next to it by "durable".*

**Why the business needs this:** colouring one chart two ways tests two ideas at once. Here it shows quickly that "durable" explains nothing, and the category explains the price.

**On your own.** We did not cover this in class. Read it, run each cell in Colab, and answer the question.

- A second way to make subplots: `plt.subplots(1, 2)` gives back the figure and a list of its chart areas, the **axes**.
- A Seaborn chart takes `ax=`: the place to draw in. The title is then set on that place: `axes[0].set_title(...)`.

- `fig, axes = plt.subplots(1, 2)`: the page, and its two chart areas
- `ax=axes[0]`: draw this chart in the first area
- `axes[0].set_title(...)`: the title of that area

```python
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

sns.scatterplot(data=big, x='discounted_price', y='rating',
                hue='category', ax=axes[0])        # left
axes[0].set_title('Colour: the category')

sns.scatterplot(data=big, x='discounted_price', y='rating',
                hue='contains_durable', ax=axes[1])   # right
axes[1].set_title('Colour: says durable?')

plt.tight_layout()
plt.show()
```

![Two scatter plots of price against rating side by side: the left one coloured by category, the right one coloured by whether the description says durable](img/14-subplots-two-hues.png)

- The same dots twice. Only the colour changes, so the eye can compare.
- Left: the costly dots are Electronics. Right: the two colours are mixed everywhere, so "durable" marks no special group.
- Cheap products have high ratings and low ratings: the widest spread is on the left edge of each chart.
