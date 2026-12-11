# Project guide · Food Delivery Restaurant Analysis

You analysed real restaurant data in Classes 1 to 7. This guide helps you turn that work into a project of your own, put it on your resume, and answer interview questions about it.

**How to use this guide**

1. Read "The project in one minute".
2. Build your own notebook with the steps in "Build your own version". Run every line yourself.
3. Copy the resume lines only after your notebook gives you the same numbers.
4. Practise the interview questions. Try each one before you open the answer.

---

## The project in one minute

- **The data:** the Zomato file we used in class. It lists restaurants in Bangalore: **23,193 listings** and **17 columns**, such as the name, area, rating, votes and cost for two people.
- **The problem:** the data is messy. Ratings are text like `4.1/5`. Costs are text like `'800.0'`. Some ratings say `NEW`. One restaurant appears many times.
- **What you did:** you cleaned the columns, counted, filtered, removed repeats, summarised and sorted, with NumPy and Pandas.
- **What you found:** clear answers to questions a food delivery business asks (the table below).

### The business questions, answered

Every number here comes from the class notes. Your notebook should give the same numbers.

| Business question | Answer from the data |
|---|---|
| How many listings, and how many real restaurants? | 23,193 listings, but only **4,605 restaurants** (same name and address). Jalsa alone has 11 listings for 2 outlets. |
| What is the average rating in the city? | **3.9 out of 5**, from 23,046 rated listings. 147 listings are `NEW` and have no rating yet. |
| What does a meal for two cost? | **About ₹756** on average. The cheapest is ₹40, the most expensive ₹6,000. |
| How many listings could get a "Top rated" badge (rating above 4)? | **8,889 listings**, about 38% of the file. |
| How many listings need attention (rating below 3)? | **1,174 listings**, flagged in one line of code. |
| Which areas have the most listings? | 88 areas. **Koramangala 5th Block** leads with 1,783, then BTM (1,456) and Indiranagar (1,350). |
| Which restaurants are the most popular? | By votes: **Byg Brewski Brewing Company**, **Toit** and **Truffles**. |
| How much feedback is in the file? | About **13.9 million votes** in total. |

---

## Build your own version

A project on your resume must be **your** work. Do not copy the class notebook. Build a new one, step by step, and write the explanations in your own words.

### Step 1: Make a repository

- Create a public GitHub repository, for example `zomato-bangalore-analysis`.
- It will hold two files: your notebook (`.ipynb`) and a `README.md`.
- **Do not upload the data file.** It is about 485 MB, and GitHub does not accept files over 100 MB. Your notebook downloads it in its first cell instead (Step 2).

### Step 2: Give your notebook clear sections

Use a markdown heading for each section. An interviewer should understand your notebook by reading only the headings.

| Section | What goes in it |
|---|---|
| 1. The problem | Two or three lines: who needs this analysis and why. For example, "A food delivery app wants to know which restaurants to promote and which need help." |
| 2. The data | Where it comes from, its shape, and the columns you use. |
| 3. Cleaning | Each problem you found, and the line that fixes it. |
| 4. Questions and answers | One business question per sub-heading, the code, then one line on what the answer means. |
| 5. Findings | Five or six short bullet points with the key numbers. |
| 6. What I would do next | Two or three ideas (see Step 5). |

### Step 3: Load and clean the data

This is the cleaning you did in Classes 6 and 7, in one place. Type it yourself, run it, and check the outputs.

```python
import numpy as np
import pandas as pd

url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
url += "assets/000/100/375/original/zomato_dataset.zip"
!wget -q $url
!unzip -o -q zomato_dataset.zip

df = pd.read_csv('zomato_dataset.csv')
print(df.shape)                      # (23193, 17)

# Short column names
df = df.rename(columns={
    'approx_cost(for two people)': 'cost_for_two',
    'votes': 'Total_Votes',
    'rate': 'Ratings'})

# Rating: '4.1/5' -> 4.1 ; 'NEW' becomes NaN
df['only_rating'] = pd.to_numeric(df['Ratings'].str[:-2],
                                  errors='coerce')

# Cost: "'800.0'" -> 800.0
cost = df['cost_for_two'].str.strip("'")
df['cost_for_two'] = pd.to_numeric(cost, errors='coerce')

print(df['only_rating'].mean().round(2))     # 3.9
print(df['cost_for_two'].mean().round(2))    # 755.9
```

Write one line under each fix to say **why** it was needed. For example: "The rating was text, so no average was possible. `NEW` listings have no rating yet, so they become empty cells instead of stopping the conversion."

### Step 4: Answer the business questions

Answer each question from the table above in its own cell. The tools you need:

| Question | Tools |
|---|---|
| Real restaurants, not listings | `drop_duplicates(subset=['name', 'address'])`, `len` |
| "Top rated" badge | a True / False column: `df['only_rating'] > 4`, then `.sum()` |
| Listings that need attention | `df.loc[df['only_rating'] < 3, 'flag'] = -1`, then `value_counts()` |
| Busiest areas | `nunique()`, `value_counts().head()` |
| Totals and averages | `sum`, `count`, `mean`, `.agg` |
| Most popular restaurants | `sort_values(by='Total_Votes', ascending=False)` on the table without repeats |

**One trap to explain in your notebook:** sort the raw file by votes and the top three rows are all Byg Brewski Brewing Company, because the same restaurant is listed many times. Remove the repeats first, then sort. Interviewers like this kind of detail: it shows you checked your answer instead of trusting the first output.

### Step 5: Make it stronger with what you learn next

These are good "next steps" for your notebook, using tools from Classes 8 onwards. Add them only when you have learned them and can explain every line.

- **Compare groups with `groupby`.** On the table without repeats, restaurants that take table bookings have an average rating of **4.14**, against **3.77** for those that do not. They are also more expensive: about ₹1,315 for two, against ₹530. Ask why. It could be that booking places are bigger, sit-down restaurants.
- **Make price bands with `pd.cut`.** Bands of ₹0–300, ₹300–600, ₹600–1,000 and ₹1,000–6,000: the top band has the highest average rating (4.17).
- **Draw charts** once charts are taught: a histogram of ratings, a bar chart of the busiest areas, and a box plot of cost by band.

Be careful with words like "because". These numbers show that two things **go together**, not that one **causes** the other.

### Step 6: Write the README of your repository

A short README makes your repository look finished. Fill in this template with your own words:

```markdown
# Zomato Bangalore Restaurant Analysis

Exploratory data analysis of 23,193 Zomato restaurant listings in
Bangalore, using Python, NumPy and Pandas.

## Questions
- What is the average rating and cost for two in the city?
- How many listings are real restaurants, and how many are repeats?
- Which areas and restaurants are the most popular?

## What I did
- Cleaned text ratings ("4.1/5", "NEW") and costs ("'800.0'") into numbers.
- Removed repeated listings: 23,193 listings became 4,605 restaurants.
- Counted, filtered, flagged and ranked listings to answer each question.

## Key findings
- Average rating 3.9 / 5; average cost for two about ₹756.
- 38% of listings are rated above 4; 1,174 are rated below 3.
- Koramangala 5th Block has the most listings (1,783).

## How to run
Open the notebook in Google Colab and run all cells. The first cell
downloads the data.
```

### Before you share it: a checklist

- [ ] Every cell runs from top to bottom in a fresh Colab session (Runtime → Restart and run all).
- [ ] Every number in your README and resume matches your notebook.
- [ ] Each section has a short explanation in your own words.
- [ ] No phone numbers, addresses or review texts are printed in your notebook. The file has them; you do not need them.
- [ ] The repository has a README and a clear name.

---

## Put it on your resume

### Where it goes

In a **Projects** section, with a link to your GitHub repository. Put the project name, the tools and one line of context, then two to four bullet points.

### The title and one line

> **Zomato Bangalore Restaurant Analysis** · Python, NumPy, Pandas · [GitHub link]
>
> Exploratory analysis of 23,193 restaurant listings to answer business questions for a food delivery app.

### Bullet points: pick two to four

A good bullet says **what you did**, **with what**, and **what you found**. Change the words to match what you really did.

- Cleaned a 23,193-row restaurant dataset with Pandas, converting text ratings and costs to numbers and handling 147 unrated listings as missing values.
- Found that the file held only 4,605 unique restaurants by removing repeated listings, which changed the ranking of the most popular restaurants.
- Calculated city-level metrics (average rating 3.9, average cost for two about ₹756) and flagged 8,889 top-rated and 1,174 low-rated listings for the business.
- Ranked 88 areas by number of listings and the top restaurants by votes to show where demand is highest.

Only after you add the Step 5 work:

- Compared restaurant groups with `groupby`: places that take table bookings average 4.14 against 3.77 for others, at more than twice the cost for two.

### Rules for honest bullets

- **Claim only what you did** and can explain line by line. Interviewers ask about every number.
- **Do not inflate it.** This is exploratory data analysis. Do not write "machine learning model" or "predicted" unless you really built one.
- **Do not copy these bullets word for word.** Many classmates will read this guide. Make yours specific to your notebook.
- Keep the numbers exactly as your notebook prints them.

---

## Talk about it: a 60-second walkthrough

Interviewers often say "Tell me about a project." Practise this out loud, in your own words:

> "I analysed about 23,000 Zomato restaurant listings from Bangalore to answer questions a food delivery app would ask: which areas have the most restaurants, what customers pay and how they rate them.
>
> The data was messy. Ratings were text like '4.1/5', some said 'NEW', and costs had quote marks around them. I converted both to numbers with Pandas, and made the unrated listings empty values, so they did not break the averages.
>
> The most interesting part was that the 23,000 listings were only about 4,600 real restaurants. The same restaurant was listed many times. If I had not removed the repeats, the 'most popular' list would have shown one restaurant three times.
>
> In the end the average rating was 3.9 and a meal for two cost about ₹756. Next, I would compare groups, for example restaurants with and without table booking, and add charts."

The shape is simple: **the question → what was hard → what you found → what you would do next.**

---

## Interview questions

Try each question first, out loud or on paper. Then open the answer.

### A. Questions about your project

**1. Why did you choose this dataset?**

<details><summary>Model answer</summary>

It is real business data with real problems: text where numbers should be, missing values and repeated rows. That is what data work looks like in practice. And the questions are easy to explain to anyone: where to eat, what it costs, how good it is.

</details>

**2. What was the hardest part?**

<details><summary>Model answer</summary>

Cleaning. The rating column was text like `4.1/5`, and 147 rows said `NEW`. A direct conversion to numbers failed on those rows. I used `pd.to_numeric` with `errors='coerce'`, so the unrated listings became empty values (NaN) and the rest converted. Then I checked that the average used only the 23,046 rated listings.

</details>

**3. How did you handle missing values?**

<details><summary>Model answer</summary>

The ratings that said `NEW` became NaN. I did not fill them with 0 or with the average: a new restaurant has no rating yet, and a made-up value would change the average. Pandas' `mean()` skips NaN, so the average is over the real ratings only.

</details>

**4. You said 23,193 listings but 4,605 restaurants. How do you know?**

<details><summary>Model answer</summary>

`df.duplicated()` found no fully identical rows: each listing differs in some column, such as the listing type or the city section it is listed under. But a restaurant is the same when its **name and address** are the same. So I used `drop_duplicates(subset=['name', 'address'])` and got 4,605. I checked one example: Jalsa had 11 listings but only 2 outlets.

</details>

**5. Why does removing repeats matter for your results?**

<details><summary>Model answer</summary>

Without it, counts and rankings are wrong. Sorting the raw file by votes put the same restaurant in the top three rows. After removing repeats, the top three were three different restaurants: Byg Brewski Brewing Company, Toit and Truffles.

</details>

**6. Is the average cost the right number to quote?**

<details><summary>Model answer</summary>

It is a start, but a few expensive restaurants (up to ₹6,000) pull the average up. The **median** cost for two is ₹600, lower than the average of about ₹756. For a "typical" meal I would quote the median, and mention the average when the total spend matters.

</details>

**7. What would you do next with more time?**

<details><summary>Model answer</summary>

Compare groups with `groupby`, for example online ordering against no online ordering, or table booking against none. Make price bands with `pd.cut`. Add charts: a histogram of ratings and a bar chart of the busiest areas. And I would be careful to say "goes together with", not "causes".

</details>

**8. How would a business use your results?**

<details><summary>Model answer</summary>

A "Top rated" badge for the 8,889 listings above 4. A follow-up list for the 1,174 listings below 3. More delivery partners in the busiest areas, such as Koramangala 5th Block. And honest restaurant counts for planning, using 4,605 restaurants rather than 23,193 listings.

</details>

### B. NumPy and Pandas questions

**9. Why use a NumPy array instead of a Python list?**

<details><summary>Model answer</summary>

An array holds one type in one block of memory, so maths on the whole array runs in fast compiled code without a Python loop. `prices * 2` works on every element at once. A list would need a loop, and it can mix types.

</details>

**10. What is the difference between `shape`, `ndim` and `size`?**

<details><summary>Model answer</summary>

For a 2D array with 3 rows and 4 columns: `shape` is `(3, 4)`, `ndim` is 2 (the number of dimensions) and `size` is 12 (the number of elements).

</details>

**11. What is broadcasting?**

<details><summary>Model answer</summary>

NumPy lets arrays of different shapes work together when their shapes fit. Line up the shapes from the right; each pair of sizes must be equal, or one of them must be 1. A size of 1 is stretched to match. For example, `(2, 1)` and `(3,)` give `(2, 3)`.

</details>

**12. What does `axis=0` mean in `sum`?**

<details><summary>Model answer</summary>

Travel **down** the rows, so you get one answer per column. `axis=1` travels **across** the columns, giving one answer per row.

</details>

**13. What is the difference between a Series and a DataFrame?**

<details><summary>Model answer</summary>

A Series is one column of values with labels (the index). A DataFrame is a table: several columns that share the same index. One column taken out of a DataFrame, such as `df['votes']`, is a Series.

</details>

**14. What is the difference between `loc` and `iloc`?**

<details><summary>Model answer</summary>

`iloc` selects by **position** (0, 1, 2, ...), like NumPy. `loc` selects by **label**: index names and column names. `df.loc[df['only_rating'] < 3, 'flag'] = -1` uses `loc` with a condition to change many rows at once.

</details>

**15. Why did `astype(float)` fail on the rating column, and what did you use instead?**

<details><summary>Model answer</summary>

Some values could not become numbers: `NEW` became `N` after cutting `/5`, and `astype(float)` stops at the first bad value with a ValueError. `pd.to_numeric(..., errors='coerce')` converts what it can and puts NaN in the rest.

</details>

**16. What is the difference between `unique`, `nunique` and `value_counts`?**

<details><summary>Model answer</summary>

`unique()` lists each different value once. `nunique()` counts them (88 areas). `value_counts()` says how many times each value appears, largest first (Koramangala 5th Block: 1,783).

</details>

**17. How do you find and remove duplicate rows?**

<details><summary>Model answer</summary>

`df.duplicated()` gives True for each row that repeats an earlier one; `.sum()` counts them. `df.drop_duplicates()` removes them. Use `subset=[...]` to say which columns decide "the same", for example name and address.

</details>

**18. What does `inplace=True` do, and why do many people avoid it?**

<details><summary>Model answer</summary>

It changes the table itself instead of returning a new one, and the method returns `None`. People prefer `df = df.method(...)` because it is clearer, and `df = df.method(..., inplace=True)` by mistake leaves `df` as `None`.

</details>

### C. Predict the output

Each answer was checked by running the code.

**19.**

```python
import numpy as np
a = np.array([800, 300, 600])
print(a / 2)
```

<details><summary>Answer</summary>

```text
[400. 150. 300.]
```

Division works on every element. The result is `float64` (note the dots), even though `a` held whole numbers.

</details>

**20.**

```python
import pandas as pd
s = pd.to_numeric(pd.Series(['4.1', 'NEW', '3.9']), errors='coerce')
print(s.mean(), s.count(), len(s))
```

<details><summary>Answer</summary>

```text
4.0 2 3
```

`NEW` becomes NaN. `mean()` and `count()` skip it: (4.1 + 3.9) / 2 = 4.0, from 2 values. `len` counts all 3 rows.

</details>

**21.**

```python
d = pd.DataFrame({'name': ['Jalsa', 'Jalsa', 'Toit'],
                  'area': ['Banashankari', 'Marathahalli', 'Indiranagar']})
print(d.duplicated().sum(), d.duplicated(subset=['name']).sum())
```

<details><summary>Answer</summary>

```text
0 1
```

No full row repeats, so the first count is 0. Looking only at `name`, the second Jalsa repeats the first, so the second count is 1.

</details>

**22.**

```python
m = np.array([[1, 2, 3],
              [4, 5, 6]])
print(m.sum(axis=0), m.sum(axis=1))
```

<details><summary>Answer</summary>

```text
[5 7 9] [ 6 15]
```

`axis=0` goes down: one total per column. `axis=1` goes across: one total per row.

</details>

**23.**

```python
v = pd.Series([3, 1, 2])
v.sort_values()
print(v.tolist())
```

<details><summary>Answer</summary>

```text
[3, 1, 2]
```

`sort_values()` returns a **new** sorted Series and leaves `v` unchanged. To keep the result, write `v = v.sort_values()`.

</details>

**24.**

```python
x = np.array([[10], [20]]) + np.array([1, 2, 3])
print(x.shape)
print(x)
```

<details><summary>Answer</summary>

```text
(2, 3)
[[11 12 13]
 [21 22 23]]
```

Broadcasting: `(2, 1)` and `(3,)` line up from the right as `(2, 1)` and `(1, 3)`, and both stretch to `(2, 3)`.

</details>

**25.**

```python
c = pd.Series(["'800.0'", "'300.0'"])
print(c.str.strip("'").astype(float).sum())
```

<details><summary>Answer</summary>

```text
1100.0
```

`str.strip("'")` removes the quote marks, `astype(float)` makes numbers, and `sum` adds them: 800 + 300.

</details>

---

**Your notes for each class** are in the [course map](../../README.md): go back to Classes 6 and 7 for the full cleaning steps.
