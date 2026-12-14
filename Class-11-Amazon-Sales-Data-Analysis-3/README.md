# Class 11 · Amazon Sales Data Analysis 3

The eleventh class of Data Foundations: the third topic on the online store. In the last three classes we **built** one table from two files and **cleaned** it. Today we bring the table back with everything done to it so far, save it, and then stop reading tables and start **drawing** them.

First, one task that was left from last class:

| Who asks | The question |
|---|---|
| The analytics team | Save the clean table, to share it |

Then eight questions that a chart answers:

| Who asks | The question |
|---|---|
| The customer experience head | Are our customers happy? All the ratings in one picture |
| Category managers | Which categories fill our catalogue, and which are tiny? |
| The pricing team | Where do our prices and discounts sit? |
| The pricing team | Do costlier products get better ratings? |
| The store head | Month by month: how well rated are the products we sell? |
| Category managers | Which category has the most uneven ratings? |
| The quality team | The same ratings, with their shape |
| The marketing team | Do products that say "durable" rate higher, category by category? |

The chart for each question is in [Which chart answered each question?](#which-chart-answered-each-question). The answers are in [The business questions, answered](#the-business-questions-answered).

**By the end of this class you can:**

- Save a table with `to_csv`, and say what `index=False` does.
- Draw a chart with Matplotlib and name its parts: figure, axes, title, axis labels, ticks, legend.
- Pick a chart from the business question: how many columns, and are they numbers or categories?
- Draw one column: a histogram, a count plot, a KDE plot.
- Draw two columns: a scatter plot, a line plot, a box plot, grouped bars.
- Read the axis before the shape, and say what the chart means for the business.

## How to use this folder

| File | What it is |
|---|---|
| [`index.html`](index.html) | The interactive class page. **Step by step** shows a little at a time (press → or Next). **Show everything** gives the whole class on one page. |
| [`Data-Foundations-Class-11-Amazon-Sales-Data-Analysis-3.ipynb`](Data-Foundations-Class-11-Amazon-Sales-Data-Analysis-3.ipynb) | The same examples as one notebook. Upload it to [Google Colab](https://colab.research.google.com/) and run the cells, nothing to install. |
| [`PRACTICE.md`](PRACTICE.md) | Practice questions on new business data, from warm-up to a Challenge band, each with an explained answer. |
| [`code/`](code/) | Every example from the class as a runnable file, in order. |
| [`img/`](img/) | Every chart of the class as a picture. Each one was drawn by the code shown above it. |

Run the code in Google Colab. The files in `code/` that use the store table need the two data files: the download lines are at the top of each file, and in [Our table so far, in one cell](#our-table-so-far-in-one-cell) below.

Four parts are marked **Extra**. They show one more use of a tool. Nothing after them depends on them.

Searching text (`.str.contains`) and dates (`pd.to_datetime`, `.dt`) were taught last class. Their notes are in [Class 10](../Class-10-Amazon-Sales-Data-Analysis-2-Continued/README.md).

---

## Last class: two quick questions

Last class: `melt` against `pivot_table`, searching text, and real dates. Two questions. Say the answer, then open it.

Every example starts with these two lines:

```python
import numpy as np
import pandas as pd
```

**Question 1.** A hostel keeps its mess bills with one row per student and one column per month: `Jan`, `Feb`. The warden wants the total bill of each month with **one** `groupby`. Which tool first?

| student | Jan | Feb |
|---|---|---|
| Asha | 2100 | 1900 |
| Ravi | 2400 | 2000 |

- A. `pivot_table`
- B. `melt`
- C. `fillna`
- D. `pd.cut`

<details><summary>Answer</summary>

**B, `melt`.** The months are stuck in the column **names**. `melt` turns them into values of one column, `month`. Then `groupby('month')` works.

| student | month | bill |
|---|---|---|
| Asha | Jan | 2100 |
| Ravi | Jan | 2400 |
| Asha | Feb | 1900 |
| Ravi | Feb | 2000 |

</details>

**Question 2.** Goa has two Saturday rows: 10 and 30 orders. No `aggfunc` is given. What does this print?

```python
w = pd.DataFrame({'city': ['Goa', 'Goa', 'Pune', 'Pune'],
                  'day': ['Sat', 'Sat', 'Sat', 'Sun'],
                  'orders': [10, 30, 20, 50]})
g = w.pivot_table(index='city', columns='day',
                  values='orders')
print(g.loc['Goa', 'Sat'])
```

- A. `40`
- B. `10`
- C. `20.0`
- D. `30`

<details><summary>Answer</summary>

```text
20.0
```

**C.** With no `aggfunc`, `pivot_table` takes the **mean**: (10 + 30) / 2. For the total, 40, write `aggfunc='sum'`.

| city | Sat | Sun |
|---|---|---|
| Goa | 20.0 | NaN |
| Pune | 20.0 | 50.0 |

</details>

Today: one last cleaning tool, `to_csv`. Then we stop reading tables and start **drawing** them.

## Our table so far, in one cell

*The analytics team: same store, same data. Bring back the table, with everything we have done to it.*

A new Colab session starts empty. This cell downloads the two files again. Lines that start with `!` are commands for Colab, not Python.

```python
url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
url += "assets/000/101/214/original/amazon_data4.zip"
!wget -q $url
!unzip -o -q amazon_data4.zip
```

And this cell does **everything we have done to the table so far**, in one place.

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

df['contains_durable'] = df['about_product'].str.contains(
    'durable', case=False, na=False)

df['order_timestamp'] = pd.to_datetime(df['order_timestamp'])
df['day_name'] = df['order_timestamp'].dt.day_name()
df['month'] = df['order_timestamp'].dt.month
print(df.shape)
```

```text
(1737, 20)
```

- **From Class 8:** merge the two files, make the prices numbers, add the discount. That gives 17 columns.
- **From Class 10 and its homework:** `contains_durable`, real dates, `day_name` and `month`. Now 20 columns. Today's charts use all three new columns.
- 1,737 rows: every order with its product details. We say **rows**, not orders.
- Homework solutions: on the [Class 10 page](../Class-10-Amazon-Sales-Data-Analysis-2-Continued/index.html), and in the [Class 10 notes](../Class-10-Amazon-Sales-Data-Analysis-2-Continued/README.md#homework-for-this-class).

**Why the business needs this:** real analysis runs over many days. The first cell of each day rebuilds the table, so everyone starts from the same place.

## 1. Saving: `to_csv`

Code for this section: [`code/01_our_table_save.py`](code/01_our_table_save.py).

### `to_csv`: save the clean table

*The analytics team: send the clean table to the pricing team. They should not redo our work.*

We have transformed the table. Close Colab, and all of it is gone. How do we save it, so that we can use it later?

`read_csv` brings a file into Pandas. `to_csv` writes a table out to a file. One switch matters: `index=False`. See it on a tiny table `t`.

```python
t = pd.DataFrame({'item': ['Pen', 'Bag'],
                  'rating': [4.2, 3.9]})

t.to_csv('t.csv')
print(pd.read_csv('t.csv').columns.tolist())

t.to_csv('t.csv', index=False)
print(pd.read_csv('t.csv').columns.tolist())
```

```text
['Unnamed: 0', 'item', 'rating']
['item', 'rating']
```

- `t` has 2 columns. **3** come back from the first file. Without `index=False` the row labels 0 and 1 are saved too, as a column with no name.
- With `index=False` only the real columns are saved.

**Our table.**

- `'clean_amazon_data.csv'`: the name of the new file
- `index=False`: do not save the row labels

```python
df.to_csv('clean_amazon_data.csv', index=False)

check = pd.read_csv('clean_amazon_data.csv')
print(len(check))
print(check['order_timestamp'].dtype)
```

```text
1737
object
```

- All 1,737 rows are in the file. In Colab it appears in the Files panel on the left: download it from there.
- A CSV holds plain text. The dates came back as `object`: after reading the file, run `pd.to_datetime` again.

**Why the business needs this:** cleaning is done once and shared. The next analyst starts from the clean file, not from the two raw ones.

---

## 2. Why a picture, and the parts of a chart

The table is clean. Now eight teams want an answer they can **see**. For each question we pick a chart, draw it on our own data, and say what it tells the business.

Code for this section: [`code/02_first_charts.py`](code/02_first_charts.py).

### Why a picture? The first chart

*The store head: I have two minutes before the meeting. Did sales dip this week? On which day?*

**Why the business needs this:** a manager reads a picture in seconds. Nobody can read a table of 1,737 rows.

Seven days, seven numbers (sales in thousand rupees). **The way we know: print them and read.**

```python
days = [1, 2, 3, 4, 5, 6, 7]
sales = [120, 150, 135, 160, 90, 170, 180]
print(sales)
```

```text
[120, 150, 135, 160, 90, 170, 180]
```

- The answer is in there. You have to read every number and compare it with the one before.
- With 7 numbers that takes a few seconds. Our table has 1,737 rows.

**The same numbers as a picture.** The library is **Matplotlib**. Its drawing tools are in `matplotlib.pyplot`, and everyone calls it `plt`.

**How the libraries stand on each other:** Python → NumPy → Matplotlib → Seaborn.

| Library | What it is |
|---|---|
| Python | the language we write in |
| NumPy | fast lists of numbers (arrays) |
| Matplotlib | draws charts from those numbers |
| Seaborn | ready-made charts from a table |

Each library is built on the one before it. Seaborn draws with Matplotlib, so `plt.title` and `plt.show` work on its charts too.

- `import matplotlib.pyplot as plt`: the drawing tools, named `plt`
- `plt.plot(days, sales)`: a line. The x values first, then the y values
- `plt.show()`: draw it

```python
import matplotlib.pyplot as plt   # the drawing library

plt.plot(days, sales)             # x values, then y values
plt.show()                        # draw the chart
```

![A line chart of seven daily sales values with a dip on day 5](img/01-first-line.png)

- Left to right: the days (x). Bottom to top: the sales (y).
- That is what a chart is for: the eye finds the shape faster than it reads numbers.

**Check yourself.** On which day did sales dip: day 3, day 5 or day 7?

<details><summary>Answer</summary>

**Day 5.** One look. The line drops to 90 and comes back.

</details>

### The parts of a chart

*The store head: this chart has no title and no names on the axes. Days of what? Sales in what? Send it back.*

**Why the business needs this:** a chart travels without you: in a slide, in a mail. The title and the axis names are the only explanation it carries.

**First, the names of the parts.** A finished chart, with a name on each part:

![A chart with its parts labelled: figure, axes, title, line, legend, ticks, x label and y label](img/03-parts-of-a-chart.png)

| The part | What it is |
|---|---|
| Figure | the whole page. `plt.figure(figsize=...)` sets its size |
| Axes | one chart area inside the figure. A figure can hold several |
| Title | what the chart is about: `plt.title` |
| X label, Y label | the name of each axis: `plt.xlabel`, `plt.ylabel` |
| Ticks | the values marked along an axis |
| Legend | the box that says what each line or colour is: `plt.legend`. It needs a `label=` on the line; with none, it prints a warning |

**Now the code.** A chart is built line by line. Each line adds one part.

```python
plt.figure(figsize=(8, 5))            # the page: width, height
plt.plot(days, sales, label='Sales')  # the line, with a name
plt.title('Sales this week')          # the title
plt.xlabel('Day')                     # name of the x axis
plt.ylabel('Sales (thousand rupees)') # name of the y axis
plt.legend()                          # the box with the names
plt.show()
```

![The same line chart with a title, axis names and a legend](img/02-labelled-line.png)

- Six kinds of line: the page, the chart, the title, the axis names, the legend, `show`. The page comes first and `show` comes last.
- `figsize=(8, 5)`: 8 wide and 5 tall. Make it wider when the names are long.

**What is `label='Sales'`, and what does it add to the chart?**

- `label` is the **name of this line**. On its own it draws nothing.
- `plt.legend()` reads the names and shows them in a small box, next to the colour of each line.
- One line: the box is not needed much. **Two lines: the box says which is which.**

```python
target = [130, 130, 130, 130, 130, 130, 130]

plt.figure(figsize=(8, 5))
plt.plot(days, sales, label='Sales')     # name: Sales
plt.plot(days, target, label='Target')   # name: Target
plt.legend()                  # the box that shows the names
plt.show()
```

![Two lines, Sales and Target, with a legend box that names each one](img/02b-two-lines-legend.png)

- Blue is Sales, orange is Target. Only the legend tells us that.
- No `label`, no name in the box. Remove `plt.legend()`, and the names are not shown at all.
- Sales beat the target on five of the seven days.

## 3. Which chart?

### First, meet the charts

*Every team: before I ask for a chart, show me which charts there are.*

Eight charts, on made-up numbers. We draw all of them today, on our own data.

![Eight small charts, each with its name: histogram, KDE plot, count plot, scatter plot, line plot, box plot, violin plot, grouped bar plot](img/03b-chart-gallery.png)

**Five of them do most of the work.** One line for each.

| | The chart | What it shows |
|---|---|---|
| ![A small Histogram](img/t-hist.png) | **Histogram** | One number column, cut into bands. A tall bar means many rows there. |
| ![A small Count plot](img/t-count.png) | **Count plot** | One bar for each category. Its height is the number of rows. |
| ![A small Scatter plot](img/t-scatter.png) | **Scatter plot** | One dot for each row, for two numbers. Do they move together? |
| ![A small Line plot](img/t-line.png) | **Line plot** | A number over time. Up, down or flat? |
| ![A small Box plot](img/t-box.png) | **Box plot** | The middle value and the spread, group by group. |

The other three are close relatives. A **KDE plot** is a smooth histogram. A **violin plot** is a box plot with a shape. **Grouped bars** split each bar once more.

**Why the business needs this:** you cannot ask for a chart you have never seen. These few shapes answer most business questions.

### Ask two questions

*Every team: there are dozens of charts. Which one do I ask for?*

**Why the business needs this:** the chart follows from the question. Pick the chart first and you answer a question nobody asked.


- **Question 1: how many columns** does the business question use? One, two, sometimes three.
- **Question 2:** is each column **numbers** (rating, price) or **categories** (category, day name)?

Cover the last two columns, say the chart, then look.

| The business question uses | It asks | The chart | How it looks |
|---|---|---|---|
| One number column | how are the values spread? | Histogram, KDE plot | ![A small Histogram](img/t-hist.png) ![A small KDE plot](img/t-kde.png) |
| One category column | how many rows in each? | Count plot | ![A small Count plot](img/t-count.png) |
| Two number columns | do they move together? | Scatter plot | ![A small Scatter plot](img/t-scatter.png) |
| A number over time | how did it change? | Line plot | ![A small Line plot](img/t-line.png) |
| A number and a category | how does it differ from group to group? | Box plot, violin plot | ![A small Box plot](img/t-box.png) ![A small Violin plot](img/t-violin.png) |
| A number and two categories | the same, split once more | Grouped bar plot | ![A small Grouped bar plot](img/t-bars.png) |

- Two words you will hear: **univariate** means one column, **bivariate** means two.
- This table is today's map. We draw each chart on our own data.

**Quiz 1.** The marketing team asks: how many rows are in each price band: Low, Medium, High, Very High? Class 9's column `price_range` holds the band of each row. Which chart?

- A. A count plot: one bar per band
- B. A histogram of `price_range`
- C. A scatter plot
- D. A line plot

<details><summary>Answer</summary>

**A. A count plot.** One column, and it holds categories: count the rows in each and draw a bar. A histogram needs a number column: it makes the bands itself. A scatter plot needs two number columns, and a line plot needs time.

![A count plot with four bars: Low is far the tallest, then Medium, High and Very High](img/03c-price-bands-count.png)

On our table, with the bands of Class 9: Low 1,376 rows, Medium 250, High 83, Very High 20.

</details>

## 4. One column: histogram, count plot, KDE plot

Code for this section: [`code/03_histogram.py`](code/03_histogram.py), [`code/04_count_plot.py`](code/04_count_plot.py), [`code/05_kde.py`](code/05_kde.py).

### A histogram: bands, counted and drawn

*The customer experience head: are our customers happy? Before the real table: eight ratings, to see how the chart is made.*

**Why the business needs this:** a histogram answers "where do most values sit?" for any number column: ratings, prices, delivery times.

**The way we know**, from Class 9: cut the numbers into bands, and count the rows in each band.

```python
r = pd.Series([3.2, 3.7, 3.8, 4.1, 4.2, 4.2, 4.3, 4.4])
bands = pd.cut(r, bins=[3.0, 3.5, 4.0, 4.5])   # Class 9
print(bands.value_counts())
```

```text
(4.0, 4.5]    5
(3.5, 4.0]    2
(3.0, 3.5]    1
Name: count, dtype: int64
```

- Three bands. `(4.0, 4.5]` means "above 4.0, up to 4.5": 5 ratings are in it.
- Right, but it is a list of numbers again.

**The tool: a histogram.** It does the same two things, and then draws **one bar per band**. The height of a bar is the count.

The library is **Seaborn**, called `sns`. It is built on Matplotlib and draws a chart from a table in one line.

- **Seaborn draws** the chart, straight from a table column.
- **Matplotlib finishes** it: the size, the title, the axis names, `plt.show()`.

- `sns.histplot(`: a histogram
- `x=r,`: the numbers to spread out
- `bins=[3.0, 3.5, 4.0, 4.5])`: the edges of the bands

```python
import seaborn as sns              # charts from a table

plt.figure(figsize=(6, 4))
sns.histplot(x=r, bins=[3.0, 3.5, 4.0, 4.5])
plt.xlabel('Rating')               # name the x axis
plt.show()
```

![A histogram of eight ratings: bars of height 1, 2 and 5](img/04-histogram-tiny.png)

- The x axis is the rating. The y axis is how many ratings fall in each band.
- A band is called a **bin**. That is why the switch is called `bins`.
- One small difference: a histogram band includes its **left** edge, `pd.cut` its right. Our eight ratings sit on no edge, so the counts agree.

**Check yourself.** How tall are the three bars, from left to right: 1, 2, 5? 5, 2, 1? Or 3, 3, 2?

<details><summary>Answer</summary>

**1, 2, 5**, from left to right: the same three counts that `value_counts()` gave. (It printed them largest first; the chart keeps the bands in order.)

</details>

### How are our ratings spread?

*The customer experience head: now the real table. Are our customers happy?*

**Why the business needs this:** customers are mostly happy, and the unhappy cases are few enough to open one by one. A single average of 4.11 could not say that.

**The way we know**: the summary numbers, from Class 6.

```python
print(df['rating'].describe().round(2))
```

```text
count    1717.00
mean        4.11
std         0.28
min         2.00
25%         4.00
50%         4.10
75%         4.30
max         5.00
Name: rating, dtype: float64
```

- The average is 4.11. The smallest rating is 2.0, the largest 5.0.
- But are there many low ratings, or only a few? Eight numbers do not show the shape.

**The histogram.** This time we give the table and the column name. `bins=15` asks for 15 equal bands.

- `data=df,`: the table
- `x='rating',`: the column to spread out
- `bins=15`: how many bands

```python
plt.figure(figsize=(8, 6))
sns.histplot(data=df, x='rating', bins=15)   # 15 equal bands
plt.show()
```

![A histogram of the ratings: almost all bars between 3.5 and 4.5, a thin tail to the left](img/05-histogram-ratings.png)

- Almost everything is between 3.5 and 4.5. Only 6 rows are rated below 3: the thin tail on the left.
- Each bar is 0.2 wide: 15 bands from 2.0 to 5.0.
- The 20 rows with no rating are left out, without a word.
- Seaborn wrote the column name, `rating`, under the axis. When the column name is clear, that is enough.

**Check yourself.** Where are the tallest bars: near 2, near 3 or near 4?

<details><summary>Answer</summary>

**Near 4.** The two tallest bars cover 4.0 to 4.4: 1,069 of the 1,717 ratings.

</details>

### Finish the chart: a line for the mean, and names

*The customer experience head: good. Now mark the average on it, and label it. This goes into the monthly report.*

**Why the business needs this:** the mean line gives the manager a benchmark: a product, or a whole category, sits left or right of it.

**A styling tip:** `plt.axvline(x)` draws a line going up at one value of x. We put it at the mean.

- `plt.axvline(mean_rating,`: a vertical line at the mean
- `color='red', linestyle='--',`: red and dashed
- `label=f'Mean: ...')`: its name, for the legend

```python
mean_rating = df['rating'].mean()

plt.figure(figsize=(8, 6))
sns.histplot(data=df, x='rating', bins=15,
             color='skyblue')
plt.axvline(mean_rating, color='red',     # a line going up
            linestyle='--',               # dashed
            label=f'Mean: {round(mean_rating, 2)}')
plt.title('How our ratings are spread')
plt.xlabel('Rating')
plt.ylabel('Number of rows')
plt.legend()
plt.show()
```

![The ratings histogram in sky blue with a red dashed line at the mean, 4.11, a title and axis names](img/06-histogram-mean-line.png)

- The red line is the mean, 4.11. The legend says so, because the line has a `label`.
- The line sits inside the tall bars: for the ratings, the mean is a fair summary. (For the prices it will not be.)
- Title, x name, y name: now the chart explains itself.

**Your turn: the number of bins changes the picture.** Run it with `bins=5`, then with `bins=40`.

```python
plt.figure(figsize=(8, 6))
sns.histplot(data=df, x='rating', bins=5)    # try 5, then 40
plt.show()
```

![The ratings histogram with only 5 bars: one very tall bar](img/07-histogram-5-bins.png)

```python
plt.figure(figsize=(8, 6))
sns.histplot(data=df, x='rating', bins=40)
plt.show()
```

![The ratings histogram with 40 bars: a comb with gaps between the bars](img/08-histogram-40-bins.png)

- With 5 bins one bar holds almost everything: the shape is gone.
- With 40 bins there are gaps: ratings have one decimal (4.1, 4.2), and many thin bands hold no value at all.

**Check yourself.** Which one shows the shape best: 5 bins, 15 bins or 40 bins?

<details><summary>Answer</summary>

**15.** There is no perfect number. Try two or three, and keep the one that shows the shape.

</details>

**Quiz 2.** A histogram of delivery times has its tallest bar over 30 to 35 minutes. What does that bar tell us?

- A. The average delivery time is between 30 and 35 minutes
- B. The longest delivery took 35 minutes
- C. More deliveries fall in the 30 to 35 band than in any other band
- D. Every delivery took 30 to 35 minutes

<details><summary>Answer</summary>

**C. More deliveries fall in that band than in any other.** The height of a bar is a count of rows. It says nothing about the average, which a long tail can pull away, and nothing about the longest delivery.

</details>

### A count plot: how many rows in each category?

*Category managers: which categories fill our catalogue, and which have almost nothing?*

**Why the business needs this:** the store is three categories. That is where the listing effort, the offers and the quality checks should go first.

**The way we know**: `value_counts()`, from Class 7.

```python
print(df['category'].value_counts())
```

```text
category
Computers&Accessories    647
Electronics              595
Home&Kitchen             444
OfficeProducts            31
MusicalInstruments         2
HomeImprovement            2
Toys&Games                 1
Car&Motorbike              1
Health&PersonalCare        1
Name: count, dtype: int64
```

- Nine numbers. Three big categories, then 31, then five with 1 or 2 rows.
- Right. But how much bigger is the first than the third? You work it out in your head.

**The tool: a count plot.** It is `value_counts()`, drawn: one bar per category, as tall as its count.

You have seen one. On a shopping app, the bars beside "5 star, 4 star, 3 star" count the reviews in each group.

```python
plt.figure(figsize=(8, 6))
sns.countplot(data=df, x='category')   # one bar per category
plt.show()
```

![A count plot of the nine categories; the long names under the bars run into each other](img/09-countplot-names-overlap.png)

- The bars are right. The names are long and run into each other.
- A chart that cannot be read is not finished.

**AI moment.** Ask the AI in Colab how to fix the labels. Then compare its answer with ours.

> The x-axis labels of my seaborn countplot overlap. How do I rotate them?

**A styling tip:** `plt.xticks(rotation=45)` turns the names.

```python
plt.figure(figsize=(8, 6))
sns.countplot(data=df, x='category', color='skyblue')
plt.xticks(rotation=45)                # turn the names
plt.title('Rows in each category')
plt.xlabel('Category')
plt.ylabel('Number of rows')
plt.show()
```

![The same count plot with the category names turned by 45 degrees, readable now](img/10-countplot-rotated.png)

- Now it reads. Computers&Accessories (647), Electronics (595) and Home&Kitchen (444) are the catalogue.
- OfficeProducts is a small bar (31). Five categories are too small to see: 1 or 2 rows each.
- The 13 rows with no category are not drawn.

**Your turn.** Change `x=` to `y=`. What happens?

```python
plt.figure(figsize=(8, 6))
sns.countplot(data=df, y='category', color='skyblue')
plt.show()
```

![The count plot with the bars lying down and the category names on the left](img/11-countplot-sideways.png)

**Check yourself.** What did `y=` change: the bars lie down, the code stops with an error, or nothing?

<details><summary>Answer</summary>

**The bars lie down**, with the names on the left. Long names fit well there: no rotation needed.

</details>

**For the charts that follow:** five categories have 1 or 2 rows. A chart of them says nothing. Keep the four large ones, with Class 9's `.filter`.

```python
big = df.groupby('category').filter(
    lambda g: len(g) >= 30)        # keep groups of 30+ rows
print(len(df), len(big))
```

```text
1737 1717
```

- `big` has 1,717 rows in 4 categories. The 7 rows of tiny categories and the 13 with no category are out.
- 1,717 again, by chance. These are not the same rows as the 1,717 rows that have a rating.

**Quiz 3.** We run `sns.countplot(data=df, x='day_name')`. What is the height of the Sunday bar?

- A. The average rating of Sunday rows
- B. The total price of Sunday rows
- C. The number of different products sold on Sundays
- D. The number of rows where `day_name` is Sunday

<details><summary>Answer</summary>

**D. The number of rows where `day_name` is Sunday.** A count plot counts rows, like `value_counts()`. It never looks at another column.

</details>

### Extra: the same two charts with Matplotlib alone

**Extra.** The histogram and the bar chart without Seaborn. Nothing after it depends on it.

*The analytics team: a teammate does not have Seaborn. Can the same charts be drawn without it?*

**Why the business needs this:** most real charts use both in one cell: Seaborn draws, Matplotlib adds the title, the names and the fine tuning.

Yes. Matplotlib has `plt.hist` and `plt.bar`. It draws what you give it; it does less of the work for you.

```python
plt.figure(figsize=(8, 6))
plt.hist(df['rating'].dropna(), bins=15,   # no empty cells
         color='skyblue')
plt.title('How our ratings are spread')
plt.show()
```

![The ratings histogram drawn with plt.hist](img/12-matplotlib-hist.png)

- The same picture. `plt.hist` takes the **values** themselves: a column, not a table and a column name.
- `.dropna()` removes the 20 empty cells first, so we know exactly what is drawn. Seaborn did that for us, without a word.

**The bar chart.** Matplotlib does not count. We count with `value_counts()`, and hand over the names and the heights.

- `plt.bar(`: bars
- `counts.index,`: the names, one per bar
- `counts.values,`: the heights

```python
counts = df['category'].value_counts()   # we count

plt.figure(figsize=(8, 6))
plt.bar(counts.index, counts.values,     # names, heights
        color='skyblue')
plt.xticks(rotation=45)
plt.title('Rows in each category')
plt.show()
```

![The category counts drawn with plt.bar, largest first](img/13-matplotlib-bar.png)

- The same bars, and now largest first: `value_counts()` sorts.
- The title, the labels and the rotation are the same lines as before: those were Matplotlib all along.

| | Seaborn (`sns`) | Matplotlib (`plt`) |
|---|---|---|
| You give it | a table and column names | lists, or columns, of values |
| Counting, empty cells | done for you | you do it first |
| Good for | a quick, good-looking chart of a table | full control over every part |

### A KDE plot: a smooth histogram

*The pricing team: is there a "usual" discount in our store? And where do our prices sit: mostly cheap, or spread out?*

**Why the business needs this:** most of our products are cheap, with heavy discounts. An offer for "products under ₹2,000" covers more than three quarters of our rows.

**The way we know: a histogram.** Five bins, on the discount.

```python
plt.figure(figsize=(8, 6))
sns.histplot(data=df, x='calculated_discount',
             bins=5)                # five wide bars
plt.title('How big are our discounts?')
plt.xlabel('Discount (percent)')
plt.show()
```

![A histogram of the discount percent with five wide bars; the two tallest, from 38 to 75 percent, are almost equal](img/13b-histogram-discount-5-bins.png)

- Five wide bars. The two tallest are almost equal: 516 and 526 rows.
- So the usual discount is "somewhere from 38 to 75 percent". That is too wide to plan an offer.
- Take other bins and the bars change. The picture depends on a number we chose.

- A histogram has steps, and its shape changes with the bins.
- **A KDE plot** draws the same shape as **one smooth curve**. KDE stands for kernel density estimate; read it as "a smoothed histogram".

First both together. Seaborn picks the bins, and `kde=True` adds the curve on top of the bars.

```python
plt.figure(figsize=(8, 6))
sns.histplot(data=df, x='calculated_discount',
             kde=True)              # add a smooth curve
plt.title('How big are our discounts?')
plt.xlabel('Discount (percent)')
plt.show()
```

![A histogram of the discount percent with a smooth curve over it, highest near 60 percent](img/14-histogram-with-kde.png)

- The curve follows the tops of the bars, without the steps.
- Now one peak shows, which five bars could not show.
- Its highest point is near 60. About half the rows have a discount of 40 to 70 percent (884 of 1,716).
- Few rows have a discount under 10 percent (79) or over 85 percent (56).

**Only the curve: `sns.kdeplot`.** Now on the price.

- `sns.kdeplot(data=df,`: a smooth curve, from the table
- `x='discounted_price',`: the column
- `fill=True)`: colour the area under it

```python
plt.figure(figsize=(8, 6))
sns.kdeplot(data=df, x='discounted_price',
            fill=True)              # colour under the curve
plt.grid(axis='x', linestyle='--')  # dashed guide lines
plt.title('Where our prices sit')
plt.xlabel('Discounted price (rupees)')
plt.show()
```

![A KDE curve of the discounted price: one tall peak near zero and a long thin tail to the right](img/15-kde-prices.png)

- 78% of the rows cost ₹2,000 or less. Only 50 rows cost more than ₹20,000. The costliest is ₹77,990.
- The y axis says **Density**, not a count. Read the shape: where the curve is high, there are many rows.
- The curve starts a little below 0. No price is negative: that is the smoothing.
- The mean and the median, in a picture: a long tail pulls the mean (₹2,765) far from the median (₹684.5).

**Check yourself.** In Class 9, Low was the biggest price band. So what does the curve look like: one tall peak on the left with a long tail to the right, a hill in the middle, or flat?

<details><summary>Answer</summary>

**One tall peak on the left, then a long thin tail.** Most products are cheap. A few are very costly.

</details>

**Quiz 4.** A KDE plot of delivery times is highest at 30 minutes and has a long thin tail that reaches 120 minutes. What does it say?

- A. Most deliveries take about 30 minutes; a few take much longer
- B. Most deliveries take about 120 minutes
- C. Exactly half of the deliveries take 30 minutes
- D. Every time between 30 and 120 minutes is equally common

<details><summary>Answer</summary>

**A. Most take about 30 minutes; a few take much longer.** The curve is high where there are many rows, and low where there are few. A long thin tail means rare, large values.

</details>

**Block recap.** One column. Numbers: `sns.histplot` (bars; choose `bins`) or `sns.kdeplot` (a smooth curve). Categories: `sns.countplot`. Always finish: title, axis names, `plt.show()`.

## 5. Two columns: scatter plot and line plot

Code for this section: [`code/06_scatter_line.py`](code/06_scatter_line.py).

### Two columns: dots, or a line?

*The pricing team: six products. For each one I have the price and the units sold. Do costly products sell less?*

**Why the business needs this:** before asking "does a higher price hurt sales?", look at the dots. They show the direction, and the products that do not follow it.

Two number columns now. **`plt.scatter(x, y)` puts one dot per row**: across by the first value, up by the second.

```python
price = [200, 500, 800, 1500, 3000, 4000]
sold = [90, 70, 65, 40, 20, 12]

plt.scatter(price, sold)     # one dot per product
plt.xlabel('Price')
plt.ylabel('Units sold')
plt.show()
```

![Six dots falling from top left to bottom right: costlier products sold fewer units](img/16-scatter-tiny.png)

- Each dot is one product. Nothing joins them, because one product does not lead to the next.

**Check yourself.** The dots go down to the right. What does that say: costlier products sold more, costlier products sold fewer, or price and sales are not related?

<details><summary>Answer</summary>

**Costlier products sold fewer.** As the price goes up (right), the units sold go down.

</details>

**Why not `plt.plot`?** A line joins the points **in the order of the list**. The same six products, in another order:

```python
mixed_price = [800, 4000, 200, 3000, 500, 1500]
mixed_sold = [65, 12, 90, 20, 70, 40]

plt.plot(mixed_price, mixed_sold)   # the same six products
plt.show()
```

![The same six products joined by a line in the order of the list: a zigzag that means nothing](img/17-line-wrong-order.png)

- A zigzag. The data is the same; only the order of the rows changed.
- **A line is for an order that means something: time.** Day 1, day 2, day 3.
- For separate things (products, customers, orders): dots.

### A scatter plot: do costlier products get better ratings?

*The pricing team: do costlier products get better ratings? If they do, we push the premium range.*

**Why the business needs this:** a premium price does not come with happier customers here. So price alone cannot be used as a sign of quality.

Two number columns of our table: the price and the rating. One dot per row.

- `x='discounted_price',`: across, the price
- `y='rating',`: up, the rating
- `alpha=0.5`: half see-through dots

```python
plt.figure(figsize=(8, 6))
sns.scatterplot(data=df, x='discounted_price',
                y='rating',
                alpha=0.5)        # see-through dots
plt.title('Price against rating')
plt.xlabel('Discounted price (rupees)')
plt.ylabel('Rating')
plt.show()
```

![A scatter plot of discounted price against rating: a tall column of dots at low prices, ratings between 3.5 and 4.5 at every price](img/18-scatter-price-rating.png)

- The tall column on the left: most products are cheap (the KDE plot said so).
- All 6 ratings below 3 are cheap products, ₹1,299 or less. But most products are cheap, so that is where we would expect them. Six dots prove little.
- `alpha=0.5`: where many dots overlap, the colour gets darker. That shows the crowd.
- One dot far to the right: ₹77,990, rated 4.7. A value far from the rest is an **outlier**.

**Check yourself.** Costlier products: rated higher, lower, or about the same?

<details><summary>Answer</summary>

**About the same.** At every price most ratings sit between 3.5 and 4.5. Price does not buy a better rating.

</details>

**Quiz 5.** A scatter plot has ad spend on x and sales on y. The dots rise from the bottom left to the top right. What does the chart suggest?

- A. Sales fall when ad spend rises
- B. Ad spend and sales are not related
- C. Higher ad spend goes with higher sales
- D. It proves that ads cause the sales

<details><summary>Answer</summary>

**C. Higher ad spend goes with higher sales.** Rising dots: when x is larger, y tends to be larger. The chart shows that the two move together. It cannot prove that one causes the other: a festival week can lift both.

![A scatter plot of ad spend against sales: the dots rise from the bottom left to the top right, and two festival weeks sit at the top right](img/18b-ad-spend-sales.png)

Made-up numbers, one dot for each week. More ad spend goes with more sales. The two orange dots are festival weeks: both numbers are high there.

</details>

### Extra: a third column, as colour

**Extra.** One more column in a scatter plot. Nothing after it depends on it.

*Category managers: which categories are the costly dots?*

**Why the business needs this:** colour splits one cloud of dots into groups. It often shows that "the pattern" belongs to one category only.

- `hue=` takes one more column and gives each of its values a **colour**. Seaborn adds the legend.
- We use `big`: four categories, one colour each.

```python
plt.figure(figsize=(8, 6))
sns.scatterplot(data=big, x='discounted_price',
                y='actual_price',
                hue='category')   # a colour per category
plt.title('Price paid against label price')
plt.xlabel('Price paid (rupees)')
plt.ylabel('Label price (rupees)')
plt.show()
```

![A scatter plot of discounted price against actual price, coloured by category: a rising band, the far right dots are Electronics](img/19-scatter-hue.png)

- A rising band: a higher label price goes with a higher price paid. No surprise, but good to see.
- The dots far to the right are almost all one colour: **Electronics**. The costly products are Electronics.
- Two columns as position, one as colour: three columns in one chart.
- OfficeProducts has only 31 dots. They sit under the others, so its colour is hard to find.

### A line plot: the average rating, month by month

*The store head: month by month: how well rated are the products we sell? Does it change during the year?*

**Why the business needs this:** a line over time shows a slide early, while it is still small. Reading the axis keeps you from raising an alarm over 0.17 of a star.

A number over **time**: a line. You know this chart: a price history, a share price, the steps per day on a fitness band.

First the twelve numbers. `month` is the column we made from the dates.

```python
monthly = df.groupby('month')['rating'].mean()
print(monthly.round(2))
```

```text
month
1     4.14
2     4.11
3     4.10
4     4.12
5     4.09
6     4.14
7     4.17
8     4.15
9     4.09
10    4.07
11    4.03
12    4.00
Name: rating, dtype: float64
```

- A Series: the month numbers are its labels, the averages its values (Class 9). Each average is over the rows of that month.
- Twelve numbers, all near 4.1. Is there a direction? Hard to see.

**The line.** x: the labels of the Series. y: its values.

- `monthly.index`: the months, 1 to 12
- `monthly.values`: the average of each month
- `marker='o'`: a dot on each point

```python
plt.figure(figsize=(10, 6))
plt.plot(monthly.index, monthly.values,   # months, averages
         marker='o')                      # a dot on each
plt.xticks(monthly.index)                 # a tick per month
plt.grid(True, linestyle='--')            # guide lines
plt.title('Average rating by month')
plt.xlabel('Month')
plt.ylabel('Average rating')
plt.show()
```

![A line plot of the average rating per month: up to July, then falling every month to December; the y axis runs from 4.00 to 4.17](img/20-line-monthly-rating.png)

- The line falls after July. It looks like a crash.
- Now read the y axis: it runs from 4.00 to 4.17.
- Matplotlib zooms in on the values it gets. Small changes fill the whole chart.

**Check yourself.** How big is the fall from July to December: about 0.17 of a star, about 1 star, or about 2 stars?

<details><summary>Answer</summary>

**About 0.17 of a star**: from 4.17 in July to 4.00 in December.

</details>

**The same data, with the y axis from 0 to 5**: `plt.ylim(0, 5)`.

```python
plt.figure(figsize=(10, 6))
plt.plot(monthly.index, monthly.values, marker='o')
plt.xticks(monthly.index)
plt.ylim(0, 5)                    # the y axis: from 0 to 5
plt.title('Average rating by month')
plt.show()
```

![The same line with the y axis from 0 to 5: almost flat, just above 4](img/21-line-monthly-ylim.png)

- Almost flat. Both charts are true. One zooms in, one shows the full scale.
- **Always read the axis before the shape.**
- Still, the direction is real: from July the average fell five months in a row, from 4.17 to 4.00.
- Careful with the meaning. A rating belongs to a **product**, not to an order. So the line says: late in the year, the rows are of lower-rated products. It does not say that products got worse.

**Quiz 6.** For which question is a line plot the right chart?

- A. How many rows are in each category?
- B. How did the number of orders change from week to week?
- C. How are the ratings spread?
- D. Do costlier products get better ratings?

<details><summary>Answer</summary>

**B. How the number of orders changed from week to week.** A line needs an order that means something, and time is that order. Rows per category: a count plot. The spread of ratings: a histogram. Price against rating: a scatter plot.

</details>

### Extra: month names on the axis

**Extra.** Names instead of numbers on the x axis. Nothing after it depends on it.

*The store head: 1, 2, 3 on the axis? Write Jan, Feb, Mar.*

**Why the business needs this:** a line chart in the wrong order still draws, and still looks like a trend. Check the order of the x axis first.

The tempting way: group by the month **name**.

```python
df['month_name'] = df['order_timestamp'].dt.month_name()
by_name = df.groupby('month_name')['rating'].mean()
print(by_name.index.tolist()[:4])
```

```text
['April', 'August', 'December', 'February']
```

- `[:4]` keeps only the first four labels: enough to see the order.
- **By the alphabet.** A groupby sorts its labels, and text sorts A to Z.
- A line joins the points in that order: April to August to December. The chart would be wrong.

**The fix:** keep the month **number** for the order, and write the names on the ticks.

- `plt.xticks(`: the marks on the x axis
- `monthly.index,`: where, 1 to 12
- `names)`: what to write there

```python
names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
         'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

plt.figure(figsize=(10, 6))
plt.plot(monthly.index, monthly.values, marker='o')
plt.xticks(monthly.index, names)   # 12 places, 12 names
plt.title('Average rating by month')
plt.show()
```

![The monthly line with month names Jan to Dec on the x axis, in calendar order](img/22-line-month-names.png)

- The same line, in calendar order, with names a manager can read.
- The rule from the dots-or-line part again: a line needs the right order. Numbers and real dates sort right. Month names do not.

## 6. A number by a category: box plot, violin plot (Extra), grouped bars

Code for this section: [`code/07_box_violin_bars.py`](code/07_box_violin_bars.py).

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

![A box plot of nine delivery times: a box from 23 to 45, a line at 26, a whisker up to 67 and one circle at 89](img/23-boxplot-tiny.png)

The same nine numbers, lying down, with a name on each part:

![The same box plot lying down, with labels: smallest 21, 25 percent 23, median 26, 75 percent 45, whisker end 67, outlier 89](img/24-boxplot-parts.png)

| The part | What it shows |
|---|---|
| The box | the middle half of the values: from the 25% mark to the 75% mark (23 to 45) |
| The line in the box | the median (26) |
| The two whiskers | how far the other values reach (down to 21, up to 67) |
| A circle | a value far from the rest: more than one and a half box-lengths beyond the box (89) |

**Check yourself.** One order took 89 minutes. How does the chart show it: as the top of the box, as a separate circle above the rest, or is it left out?

<details><summary>Answer</summary>

**As a separate circle.** A value far from the rest is drawn on its own: an outlier.

</details>

### Ratings by category: four boxes side by side

*Category managers: which category has the most uneven ratings? Where are the badly rated products?*

**Why the business needs this:** the quality team now knows where to look first: the low circles of Home&Kitchen. An average per category would have sent them nowhere.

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

- The four medians are almost the same: 4.1 to 4.3.
- Is that the whole story? A median hides what happens far from the middle.

**One box per category.** `x` is the category, `y` is the number.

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

![Four box plots of rating, one per category: similar medians, Home and Kitchen with the lowest box and many low circles down to 2.3](img/25-boxplot-by-category.png)

- The four middle lines are close together. The medians did not show the difference; the circles do.
- OfficeProducts: a small, tight box, the highest median (4.3), nothing below 4.0. But it has only 31 rows.
- Each circle is one row far from the rest: a product to open and check.
- The boxes stand in the order the categories first appear in the table, not from A to Z.

**Check yourself.** Which category has the longest tail of low ratings: Electronics, Home&Kitchen or OfficeProducts?

<details><summary>Answer</summary>

**Home&Kitchen.** Its box sits lowest (3.9 to 4.2), and its circles go furthest down, to 2.3: its quality is uneven.

</details>

**Quiz 7.** In a box plot, what does the line inside the box show?

- A. The mean of the values
- B. The most common value
- C. The largest value
- D. The median: half the values are below it, half above

<details><summary>Answer</summary>

**D. The median.** The box runs from the 25% mark to the 75% mark, and the line inside is the 50% mark: the middle value. The mean is not drawn.

</details>

### Extra: a violin plot, a box plot with a shape

**Extra.** The same ratings, drawn another way. Nothing after it depends on it.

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

![Four violin plots of rating by category: wide near 4.1 to 4.3, Home and Kitchen with a long thin neck down to about 2.3](img/26-violin-by-category.png)

- Each violin is widest near 4.1 to 4.3: that is where the ratings crowd.
- The dashed lines inside are the 25%, 50% and 75% marks: the box, drawn as lines.
- Home&Kitchen has a long thin neck going down: a few very low ratings. The box plot showed them as circles.
- The tips go a little past the real values (the smoothing again).

| | Box plot | Violin plot |
|---|---|---|
| Shows | the median, the middle half, the outliers one by one | the shape: where the values crowd |
| Best for | a report: clear numbers, clear outliers | comparing shapes, with many rows per group |
| Weak when | two groups have the same box but different shapes | a group has very few rows: the curve is a guess |

### Grouped bars: two categories at once

*The marketing team: do products that say "durable" get better ratings? Show it category by category.*

**Why the business needs this:** the word "durable" in a description does not lift the rating. Marketing should not expect the word alone to do it.

One number (the rating), split by **two** categories: the category, and whether the description says "durable". The column `contains_durable` is from [Our table so far](#our-table-so-far-in-one-cell).

**The way we know**: split the table in two, and group each half.

```python
yes = big[big['contains_durable']]
no = big[big['contains_durable'] == False]
print(yes.groupby('category')['rating'].mean().round(2))
print(no.groupby('category')['rating'].mean().round(2))
```

```text
category
Computers&Accessories    4.15
Electronics              4.13
Home&Kitchen             3.94
Name: rating, dtype: float64
category
Computers&Accessories    4.17
Electronics              4.09
Home&Kitchen             4.06
OfficeProducts           4.31
Name: rating, dtype: float64
```

- Two lists. To compare, you read them line against line.
- The first list has three rows only: no OfficeProducts row says "durable".

**The tool: `sns.barplot` with `hue`.** It takes the **mean** of `y` for each bar. No groupby needed.

- `x='category', y='rating',`: one group of bars per category. The height is the mean rating
- `hue='contains_durable',`: inside each group, one bar per value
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

![Grouped bars of average rating per category, one bar for products that say durable and one for the others: all near 4.1, OfficeProducts has one bar only](img/27-grouped-bars.png)

- Saying "durable" does not go with a higher rating. In Home&Kitchen it is a little lower: 3.94 against 4.06.
- OfficeProducts has one bar: none of its rows says "durable".
- The "durable" bars stand on 262, 70 and 48 ratings. A small gap on 48 ratings is weak evidence.
- A chart shows what goes together. It does not show what causes what.

**Check yourself.** Do the "durable" bars stand taller: clearly taller, about the same height, or much shorter?

<details><summary>Answer</summary>

**About the same height.** Every bar is near 4.1.

</details>

**Block recap.** Two columns. Two numbers: `sns.scatterplot`. A number over time: `plt.plot`. A number by a category: `sns.boxplot` (or `sns.violinplot`). Add `hue` for one more category.

## Recap

- The chart follows from the question: how many columns, and are they numbers or categories?
- One number column: a histogram or a KDE plot. One category column: a count plot.
- Two numbers: a scatter plot. A number over time: a line plot. A number by a category: a box plot.
- Every chart gets a title and names on its axes. Read the axis before the shape.
- A chart shows what goes together, not what causes what.

## Which chart answered each question?

Cover the last column, say the chart, then look.

| Who asked | The question | The chart |
|---|---|---|
| The store head | Month by month: how well rated are the products we sell? | A line plot: `plt.plot` |
| Category managers | Which categories fill our catalogue, and which are tiny? | A count plot: `sns.countplot` |
| The quality team | The same ratings, with their shape | A violin plot: `sns.violinplot` |
| The pricing team | Do costlier products get better ratings? | A scatter plot: `sns.scatterplot` |
| The customer experience head | Are our customers happy? All the ratings in one picture | A histogram: `sns.histplot` |
| The marketing team | Do products that say "durable" rate higher, category by category? | Grouped bars: `sns.barplot` with `hue` |
| The pricing team | Where do our prices and discounts sit? | A KDE plot: `sns.kdeplot` |
| Category managers | Which category has the most uneven ratings? | A box plot: `sns.boxplot` |

## The business questions, answered

| The question | Our answer |
|---|---|
| Are our customers happy? | Mostly yes. Almost every rating is between 3.5 and 4.5, the mean is 4.11, and only 6 rows are below 3. |
| Which categories fill the catalogue? | Three: Computers&Accessories (647 rows), Electronics (595), Home&Kitchen (444). Five categories have 1 or 2 rows. |
| Where do our prices and discounts sit? | Most products are cheap: 78% cost ₹2,000 or less, with a long tail up to ₹77,990. About half the rows have a discount of 40 to 70 percent. |
| Do costlier products get better ratings? | No. Most ratings sit between 3.5 and 4.5 at every price. |
| Month by month: how well rated are the products we sell? | Almost the same all year. A small slide from 4.17 in July to 4.00 in December: lower-rated products in the later rows. |
| Which category has the most uneven ratings? | Home&Kitchen: the lowest box, and low ratings down to 2.3. |
| The same ratings, with their shape | Each category crowds near 4.1 to 4.3. Home&Kitchen has a thin tail of low ratings. |
| Do "durable" products rate higher? | No. The bars are almost equal in every category. |

**Next class:** charts with three and more columns (pair plots, heatmaps), and the first steps in probability.
