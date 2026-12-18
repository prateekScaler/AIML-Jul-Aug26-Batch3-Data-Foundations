# Class 13 · Analyzing Sachin Tendulkar's ODI Career

The thirteenth class of Data Foundations, and a new topic: **probability**. Charts told us what happened. Probability answers a new question: **how likely is it?** The data is new too: 360 one-day innings of Sachin Tendulkar.

**In class (18 December) we reached "Given that: on a die".** Conditional probability, from that part on (the multiplication rule, Bayes), opens the next class. The parts are here for you to read ahead.

One person asks every question in this class: the owner of an IPL team, before an auction.

| The owner asks | The tool |
|---|---|
| How often did he make a century? | an event as a mask, and its share |
| More than 50 runs, or an India win? | the addition rule |
| He is past 50. How likely is a win now? | conditional probability: "given" |
| More than 50 runs and a win? | the multiplication rule |
| India bats first. How likely is a century? | Bayes' theorem |

The answers are in [The owner's questions, answered](#the-owners-questions-answered).

**By the end of this class you can:**

- Say what probability is, and why a few tries say little.
- Use the words experiment, outcome, sample space and event.
- Write an event as a mask, and combine events with `&` (and), `|` (or), `~` (not).
- Tell a marginal probability from a joint one.
- Use the addition rule, and the complement: `1 - P(A)`.
- Work out a conditional probability, and say why P(B | A) is not P(A | B).
- Use the multiplication rule, and say when plain chances may be multiplied.
- Turn a "given" around with Bayes' theorem.

## How to use this folder

| File | What it is |
|---|---|
| [`index.html`](index.html) | The interactive class page. **Step by step** shows a little at a time (press → or Next). **Show everything** gives the whole class on one page. |
| [`Data-Foundations-Class-13-Analyzing-Sachin-Tendulkars-ODI-Career.ipynb`](Data-Foundations-Class-13-Analyzing-Sachin-Tendulkars-ODI-Career.ipynb) | The same examples as one notebook. Upload it to [Google Colab](https://colab.research.google.com/) and run the cells, nothing to install. |
| [`PRACTICE.md`](PRACTICE.md) | Practice questions on new business data, from warm-up to a Challenge band, each with an explained answer. |
| [`code/`](code/) | Every example from the class as a runnable file, in order. |
| [`img/`](img/) | The charts of the class as pictures. Each one was drawn by the code shown above it. |

Run the code in Google Colab. The files in `code/` need the data file: the download lines are at the top of each file.

One part is marked **Extra**. It goes one step further. Nothing after it depends on it.

## Last class: three quick questions

Last class: the box plot, bars, and many columns at once. Three questions. Say the answer, then pick.

**Question 1.** A box plot of delivery times has one circle above the top whisker. What is the circle?

- A. The highest value in the data, always
- B. An outlier: more than one and a half box-lengths above the box
- C. The mean
- D. A mistake in the data

<details markdown="1"><summary>Answer</summary>

**B. An outlier.** The whisker stops at the last value inside the limit. A value beyond it is drawn alone. It may be a real, late delivery: look at it before you call it a mistake.

*Nine delivery times. The box is 22 minutes long. The whisker stops at 67, the last time inside the limit of 78. 89 is past the limit, so it is drawn alone.*

</details>

**Question 2.** A manager wants one bar per city. The height must be the **number of orders** from that city. Which chart?

- A. A histogram
- B. A bar plot
- C. A count plot
- D. A box plot

<details markdown="1"><summary>Answer</summary>

**C. A count plot.** You give it a group, and it counts the rows. A bar plot needs a number column for the height, and it shows the **average** of that number, not how many rows. Below: six orders. The bar plot makes Mumbai look biggest, but Mumbai has only one order. (A histogram cuts a number into ranges.)

*The same six orders, two charts. The count plot answers "how many orders?": Pune 3, Delhi 2, Mumbai 1. The bar plot answers "how big is an average order?", so one large Mumbai order makes the tallest bar.*

</details>

**Question 3.** The correlation of the discount with the rating is -0.15. What do you tell the marketing team?

- A. Bigger discounts cause lower ratings
- B. A strong link, going opposite ways
- C. The two columns have no rows in common
- D. A weak link: the discount says almost nothing about the rating

<details markdown="1"><summary>Answer</summary>

**D. A weak link.** -0.15 is close to 0. And a correlation never says "causes": it says how close the dots are to a straight line.

</details>

Charts are done. Today: a new question. Not "what happened?" but **"how likely is it?"**

## 1. Probability: the first steps

### A new topic: why probability?

*The mail app team: a new mail has arrived. Spam, or not? The model cannot be sure. So what should it tell us?*

**Why the business needs this:** every prediction a business uses is a probability: will this customer leave, is this payment a fraud, will this ticket confirm. To use a model you must read its number.

NumPy (fast arrays) → Pandas (tables) → Charts (pictures of tables) → **Probability (how likely?)** → Machine learning (models that predict)

*Where we are. The first three are done. Probability starts today, as a short refresher before machine learning.*

- A model almost never answers "yes" or "no". It answers with a number: **how likely**.
- **Probability** is that number. It runs from 0 (never) to 1 (always). 0.7 is the same as 70 percent.

**Check yourself.** The spam model says 0.7 for a mail. What does 0.7 mean?

- 70 percent of its words are spam words
- Of 100 mails like this one, about 70 are spam
- The mail is 70 percent read

<details markdown="1"><summary>Answer</summary>

**Of 100 mails like this one, about 70 are spam.** The model learnt that from old mails.

</details>

- The app then needs a rule: above 0.5, or above 0.9, send it to the spam folder. That choice is a business decision.

**You meet probabilities every day.** What does each number tell us? Say it, then look.

| Where | The number | What it tells us |
|---|---|---|
| A keyboard, after "How are" | "you" 71% | 71 times in 100, the next word is "you". |
| A live cricket match | India 64% | Of 100 matches like this, India wins about 64. |
| A waitlisted train ticket (IRCTC) | CNF 75% | Of 100 tickets like this, about 75 get confirmed. |
| A weather app | Rain 80% | Of 10 days like this, it rains on about 8. |

Each one counts the past: **how often it happened, out of how many like it**.

![Four bars for the next word after "How are": you 0.71, things 0.14, they 0.09, we 0.06](img/03-next-word.png)

*Made-up numbers. A keyboard, and an LLM, gives every possible next word a probability. The four add up to 1.*

Read: [IRCTC's confirmation probability (Business Standard, 2018)](https://www.business-standard.com/article/current-affairs/irctc-railway-passengers-know-probability-of-confirmation-of-wait-listed-tickets-top-5-facts-irctc-co-in-118052801340_1.html)

### Today: six questions about one batter

*An IPL team owner: before the auction, I have six questions about this batter. Give me numbers, not feelings.*

- Our data: **Sachin Tendulkar's 360 one-day innings**. Each question needs one idea of probability.
- Read the question. Guess the idea, then look.

|   | The question | The idea we will use |
|---|---|---|
| 1 | How often does he score a century? | a probability: a share of the innings |
| 2 | A century and a duck: can both happen in one innings? | kinds of events: mutually exclusive or joint |
| 3 | How likely is "more than 50 runs" **or** "India wins"? | the addition rule |
| 4 | **Given** he scored more than 50, how likely is an India win? | conditional probability |
| 5 | How likely is "more than 50 runs" **and** "India wins"? | the multiplication rule |
| 6 | **Given** India bats first, how likely is a century? | Bayes' theorem |

By the end, each question gets a number from one or two lines of code. If we do not reach one in class, it is yours to work out at home with these notes.

### Nobody can test everything

*A food company's quality head: lakhs of packets leave our factory every day. Are they all safe? We cannot open each one.*

**Why the business needs this:** quality checks, surveys, exit polls and A/B tests all judge the whole from a sample. Probability is the tool that says how sure the sample makes us.

**Check yourself.** In 2015, Maggi noodles were ordered off the shelves across India: tests had found too much lead. Did the food regulator test every packet in the country?

![A bowl of Maggi noodles and a glass of masala chai](img/02-maggi-chai.jpg)

- Yes, every packet
- No: a few samples
- No test was done

<details markdown="1"><summary>Answer</summary>

**A few samples.** Testing destroys the packet, and there are crores of packets.

</details>

- So a decision about **all** packets was made from **some** packets.

### A coin: ten tosses, and ten thousand

*The match referee: before the final the two captains toss a coin. How do we know the coin is fair?*

**Why the business needs this:** ten customer reviews say little, ten thousand say a lot. The same rule tells a business how much data it needs before it trusts a number.

**Check yourself.** You toss the coin 10 times: 6 heads, 4 tails. Is the coin unfair?

- Yes: heads came more often
- We cannot say from 10 tosses
- No: it is surely fair

<details markdown="1"><summary>Answer</summary>

**We cannot say.** A fair coin gives 6 or more heads in 10 tosses more than one time in three.

</details>

- Ten tosses are too few. The result is still mostly luck.

**Check yourself.** Now 10,000 tosses: 9,000 heads, 1,000 tails. Is the coin unfair?

- Yes
- We cannot say
- No

<details markdown="1"><summary>Answer</summary>

**Yes.** A fair coin lands near 5,000 heads in 10,000 tosses. 9,000 is far too many to be luck.

</details>

![The share of heads of a fair coin over 10,000 tosses: it jumps up and down in the first tosses and settles on the dashed line at 0.5](img/04-coin-tosses.png)

*Simulated tosses. The share of heads is wild at first and then settles at 0.5.*

- The computer tossed a fair coin 10,000 times. After 10 tosses: 6 heads. After 10,000: 4,977 heads.

- **The probability of an event is its share in the long run.** For heads on a fair coin: 1 in 2, or 0.5.
- A few tries can land anywhere. Many tries settle near the probability.

### A new dataset: 360 innings of Sachin Tendulkar

*An IPL team owner: at the auction we may bid crores for a batter. How often did he score big? And did his team win when he did?*

**Why the business needs this:** a team that bids on feelings overpays. A team that knows how often a batter delivers, and what that did for the result, bids with a number.

- To learn the method we use a record everyone knows: Sachin Tendulkar in one-day internationals (ODIs).
- You have the file from the homework? Open your notebook. If not, run the download cell first.

```python
url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
url += "assets/000/101/397/original/Sachin_ODI.csv"
!wget -q $url
```

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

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

### Homework check: what did you find?

*An IPL team owner: you had the file for two days. Tell me about this batter.*

**Why the business needs this:** the owner now has counts. A count becomes useful when we can say how **likely** something is. That is the work of this class.

Say your number first. Then look.

|   | The question | The answer |
|---|---|---|
| 1 | In how many innings did he score 0? | 14 |
| 2 | In how many did he score more than 50? | 119 |
| 3 | How many matches did India win? | 184 of 360. That is 0.51: about half |
| 4 | In how many innings did he hit a six? | 92 |
| 5 | Which team did he face most? | Sri Lanka, 63 times |

**The code for each answer.** A mask, then `.sum()`: every True counts as 1.

```python
# 1. In how many innings did he score 0?
print((sachin_data['runs'] == 0).sum())

# 2. In how many did he score more than 50?
print((sachin_data['runs'] > 50).sum())

# 3. How many matches did India win?
print(sachin_data['Won'].sum())

# 3b. Out of all 360 matches, what part did India win?
print(round(sachin_data['Won'].sum() / len(sachin_data), 2))

# 4. In how many innings did he hit a six?
print((sachin_data['sixes'] > 0).sum())

# 5. Which team did he face most?
print(sachin_data['Opp'].value_counts().head(1))
```

```text
14
119
184
0.51
92
Opp
Sri Lanka    63
Name: count, dtype: int64
```

- 3b: 184 wins out of 360 matches. 184 / 360 = 0.51, so India won about half. This is the first probability of today.
- Question 5 counts the rows for each team, biggest first. `.head(1)` keeps the top one.

**His runs when India won, and when India did not.**

```python
sns.boxplot(data=sachin_data, x='Won', y='runs',
            color='skyblue')
plt.title('His runs: India did not win, India won')
plt.show()
```

![Two box plots of his runs: in matches India did not win the median is 18, in matches India won it is 39](img/05-runs-won.png)

- The median is 39 when India won, and 18 when India did not.
- The two go together. The chart does not say that one caused the other.
- Question 10 of the homework comes back later, with its proper name.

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

<details markdown="1"><summary>Answer</summary>

**In fewer than half.** The median is 30: in half of the innings he scored 30 or less.

</details>

```text
43.2
30.0
```

- He scored more than the mean in only 138 of the 360 innings.

**The picture**, with our chart tools: a histogram and two lines.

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

![A histogram of the runs per innings: the tallest bar is at 0 to 10, then the bars fall away in a long tail to 200; the median line at 30 is left of the mean line at 43.2](img/06-runs-histogram.png)

- The tallest bar is on the left: in 101 innings he scored under 10.
- A long tail runs to the right, up to 200. The 46 centuries pull the mean up, away from the median.
- **An interview point:** outliers move the mean. The median hardly moves.
- The same trap, elsewhere: one very large salary lifts the "average package" of a batch. Ask for the median.

### Roll a die: three words

First on a die: six faces. Then the same words on Sachin's data.

*A die: six faces, 1 to 6.*

| The word | On the die |
|---|---|
| **Experiment**: something with an uncertain result | roll the die once |
| **Outcome**: one possible result | a 4 |
| **Sample space** (S): all the outcomes | S = {1, 2, 3, 4, 5, 6} |

```text
P(something) = outcomes we want / all outcomes
```

**Question 1.** You roll a die once. What is the chance of a 4?

- A. 1/4
- B. 1/6
- C. 4/6
- D. 1/2

<details markdown="1"><summary>Answer</summary>

**B. 1/6.** One outcome we want (the 4), six outcomes in all.

</details>

**Question 2.** You toss a coin once. What is the sample space?

- A. {H, T}
- B. {H}
- C. {H, T, H}
- D. {1, 2}

<details markdown="1"><summary>Answer</summary>

**A. {H, T}.** Two outcomes: heads or tails. Each is listed once.

</details>

### Back to Sachin: his sample space

*An IPL team owner: before he walks in to bat: what can happen?*

**Why the business needs this:** listing what can happen comes before asking how likely it is. A risk that is missing from the list is never planned for.

The same three words, now for one innings.

| The word | On a die | An innings |
|---|---|---|
| **Experiment** | roll it once | he bats in one ODI |
| **Outcome** | a 4 | 47 runs |
| **Sample space** | {1, 2, 3, 4, 5, 6} | 0, 1, 2, 3, and so on |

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

<details markdown="1"><summary>Answer</summary>

**122.** Many scores came more than once: he was out for 0 in 14 innings.

</details>

```text
122
[ 0  1  2  3  4  5  6  7  8  9 10 11]
False
```

- The last line: he never scored exactly 56 in these innings.
- Could he have scored 56? Yes. So 56 is in the sample space. **The data shows the outcomes that did happen. The sample space holds all that can happen.**

### An event: a group of outcomes

An **event** is the outcomes we care about. We give it a capital letter.

*A die: six faces, 1 to 6. A: an even number = {2, 4, 6}.*

```text
P(A) = 3 / 6 = 0.5
```

**More events on the same die.** Say the chance, then look.

| The event | Its outcomes | The chance |
|---|---|---|
| More than 4 | {5, 6} | 2/6 |
| A 7 | { } nothing | 0: **impossible** |
| A number from 1 to 6 | {1, 2, 3, 4, 5, 6} | 6/6 = 1: **sure** |

Every chance is between **0** (never) and **1** (always).

**Question.** You roll a die. What is the chance of a number less than 3?

- A. 1/6
- B. 2/6
- C. 3/6
- D. 4/6

<details markdown="1"><summary>Answer</summary>

**B. 2/6.** Less than 3 is {1, 2}: two outcomes out of six. (3 is not less than 3.)

*A die: six faces, 1 to 6. Green: 1, 2.*

</details>

### Sachin: an event is a mask

*An IPL team owner: I do not care whether he makes 47 or 48. I care about one thing: does he make a century?*

**Why the business needs this:** a business question is almost always an event: "the order is late", "the customer leaves", "the batter makes a century". Naming the event is the first step to measuring it.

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

<details markdown="1"><summary>Answer</summary>

**About 13.** A century in 46 of the 360 innings: 46 / 360 = 0.13.

</details>

```text
46 14 360
0.13
```

- `.sum()` on a mask counts the `True` values.
- That share is our first probability from data: the number of innings where the event happened, divided by all innings.
- A duck: 14 of 360, about 4 in 100.

**The short way to write it: P(A) = 0.13.** Read it as "the probability of A". P stands for probability, A for the event.

### And, or, not: on a die

Two events on one roll. **A** = even {2, 4, 6}. **B** = more than 4 {5, 6}.

*Each number sits where it belongs. 6 is in both circles.*

**Read the picture.** Say the outcomes, then look.

| The words | Written | Outcomes | Chance |
|---|---|---|---|
| A **and** B: both happen | A ∩ B | {6} | 1/6 |
| A **or** B: at least one happens | A ∪ B | {2, 4, 5, 6} | 4/6 |
| **not** A: A does not happen | A′ | {1, 3, 5} | 3/6 |

**The addition rule.** The formula for "or":

```text
P(A or B) = P(A) + P(B) - P(A and B) = 3/6 + 2/6 - 1/6 = 4/6
```

Why take away 1/6? The 6 is in A **and** in B. Adding counts it twice.

```text
P(not A) = 1 - P(A) = 1 - 3/6 = 3/6
```

**Question 1.** You roll a die. What is the chance of **not** getting a 6?

- A. 5/6
- B. 1/6
- C. 0
- D. 1

<details markdown="1"><summary>Answer</summary>

**A. 5/6.** 1 - P(6) = 1 - 1/6. Or count: {1, 2, 3, 4, 5}.

</details>

**Question 2.** A = an odd number {1, 3, 5}. B = less than 3 {1, 2}. What is P(A or B)?

- A. 5/6
- B. 3/6
- C. 4/6
- D. 2/6

<details markdown="1"><summary>Answer</summary>

**C. 4/6.** **Way 1, count:** A or B is {1, 2, 3, 5}. 4 of 6. **Way 2, the addition rule:** 3/6 + 2/6 - 1/6 = 4/6. The 1 is in both, so take it away once. 5/6 forgets that.

*Venn diagram. A: odd: {1, 3, 5}. B: less than 3: {1, 2}. In both: {1}. In neither: {4, 6}.*

</details>

### One more: a deck of 52 cards

52 cards. 4 suits: ♥ hearts, ♦ diamonds, ♣ clubs, ♠ spades. 13 cards in each suit.

*A deck: 4 suits of 13 cards. 13 hearts, 4 kings, and 1 card in both: the king of hearts.*

**Pick one card.** Say the chance, then look.

| The event | The chance |
|---|---|
| A heart | 13/52 = 1/4 |
| A king | 4/52 = 1/13 |
| A heart **and** a king | 1/52: only the king of hearts |
| A heart **or** a king | 16/52 |

- **A heart or a king: two ways.**
- **Count:** 13 hearts, plus the 3 kings that are not hearts. 13 + 3 = 16 cards. 16/52.
- **The addition rule:** 13/52 + 4/52 - 1/52 = 16/52. The king of hearts was in both, so take it away once.

**Question 1.** What is the chance of a red card (♥ or ♦)?

- A. 13/52
- B. 4/52
- C. 1/52
- D. 26/52

<details markdown="1"><summary>Answer</summary>

**D. 26/52 = 1/2.** **Way 1, count:** 26 red cards out of 52. **Way 2, the addition rule:** P(heart) + P(diamond) - P(heart and diamond) = 13/52 + 13/52 - 0 = 26/52. No card is both, so nothing is taken away.

</details>

Why learn the formula when counting is easy? A deck is easy: you can see every card. Real data often gives you only the probabilities, not the cards. The rule still gives the right answer.

**Question 2.** A face card is a J, Q or K. What is the chance of a face card?

- A. 3/52
- B. 12/52
- C. 13/52
- D. 16/52

<details markdown="1"><summary>Answer</summary>

**B. 12/52.** 3 face cards in each of 4 suits: 3 × 4 = 12.

</details>

**Question 3.** What is the chance of **not** a face card?

- A. 40/52
- B. 12/52
- C. 39/52
- D. 48/52

<details markdown="1"><summary>Answer</summary>

**A. 40/52.** 1 - 12/52. Or count: A and 2 to 10 is 10 cards in each suit, 10 × 4 = 40.

</details>

Now the same and, or, not on Sachin's 360 innings. More outcomes, the same ideas.

### A and B: both happen

*An IPL team owner: he scored more than 50, **and** India won. In how many matches?*

**Why the business needs this:** "a big score and a win" is the event the owner pays for. 73 of 360 is the count to start from. Is 73 a lot? The rules answer that.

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

<details markdown="1"><summary>Answer</summary>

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

**From counts to probabilities.** Divide each count by all 360 innings.

```python
total = len(sachin_data)                  # all 360 innings

print(round(event_A.sum() / total, 2))    # P(A)
print(round(event_B.sum() / total, 2))    # P(B)
print(round(len(both) / total, 2))        # P(A and B)
```

```text
0.33
0.51
0.2
```

- P(A) = 119 / 360 = 0.33. P(B) = 184 / 360 = 0.51.
- **P(A and B) = 73 / 360 = 0.2.** In 1 innings out of 5, he scored more than 50 and India won.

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

<details markdown="1"><summary>Answer</summary>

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

**As a probability:** divide by 360.

```python
print(round(len(either) / total, 2))       # P(A or B)
```

```text
0.64
```

- **P(A or B) = 230 / 360 = 0.64.** About 2 innings in 3 are worth a place in the highlights.

**Quiz 1.** A café had 40 customers this morning. 20 bought tea, 15 bought coffee, and 5 of them bought both. How many bought tea **or** coffee?

- A. 35
- B. 20
- C. 15
- D. 30

<details markdown="1"><summary>Answer</summary>

**D. 30.** 20 + 15 counts the 5 who bought both twice. 20 + 15 - 5 = 30. The other 10 customers bought neither.

*Tea only 15, both 5, coffee only 10: 15 + 5 + 10 = 30. Neither: 10.*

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

<details markdown="1"><summary>Answer</summary>

**314.** 360 - 46. An event and its complement always add up to everything.

</details>

```text
314
```

- Here `runs < 100` gives the same rows. `~` earns its place when the event is long: `~(event_A & event_B)` is "not both".
- A and "not A" are mutually exclusive **and** exhaustive.

**Block recap.** Events are masks. **And**: `A & B`, the overlap. **Or**: `A | B`, count the overlap once. **Not**: `~A`, everything else.

### Two events: three kinds

Look at two events together. Is there an overlap?

| The kind | What it means | On a die |
|---|---|---|
| **Mutually exclusive** | cannot happen together: no overlap | {1, 2} and {5, 6} |
| **Joint** | can happen together: they overlap | even and more than 4: both have 6 |
| **Exhaustive** | together they cover all of S | even {2, 4, 6} and odd {1, 3, 5} |
| **Independent** | one does not change the chance of the other | a die and a coin, thrown together |

*Mutually exclusive: the circles do not touch. One roll cannot be in both.*

```text
Mutually exclusive: P(A and B) = 0, so P(A or B) = P(A) + P(B)
```

**Question.** "Even" {2, 4, 6} and "odd" {1, 3, 5}. These two events are:

- A. Joint
- B. Mutually exclusive only
- C. Mutually exclusive and exhaustive
- D. Neither

<details markdown="1"><summary>Answer</summary>

**C. Both kinds.** No number is even and odd: mutually exclusive. Together they cover 1 to 6: exhaustive.

*Venn diagram. even: {2, 4, 6}. odd: {1, 3, 5}. In both: none. In neither: none.*

</details>

**Quiz 2.** A die is rolled once. Event A: an even number. Event B: a number above 3. The two events are:

- A. Joint: 4 and 6 are in both
- B. Mutually exclusive
- C. Exhaustive: they cover all six numbers
- D. Impossible

<details markdown="1"><summary>Answer</summary>

**A. Joint.** A is 2, 4, 6. B is 4, 5, 6. A roll of 4 or 6 makes both happen. They are not exhaustive: 1 and 3 are in neither.

</details>

### Sachin: the same kinds, in our data

*An IPL team owner: a century, a win, a duck. Can two of these happen in the same match?*

**Why the business needs this:** these four words decide which rule of probability applies. Every rule we learn after this starts with one of them.

The kinds from the die, now in our data. Say an example, then look.

| The kind | In our data |
|---|---|
| **Mutually exclusive** | a century and a duck, in one innings |
| **Joint** | he scores more than 50, and India wins |
| **Exhaustive** | under 50 runs (239 innings), and 50 or more (121): 360 in all |
| **Independent** | his score, and a coin you toss at home |

**Question.** India won 184 of the 360 matches. Are "India won" and "the other team won" **exhaustive** events?

```python
print(sachin_data['Won'].value_counts())
```

- A. Yes: one of the two always happens
- B. No: a match can also be tied, or have no result
- C. Yes, because they are mutually exclusive
- D. No, because both can happen in one match

<details markdown="1"><summary>Answer</summary>

**B. No.** In this file 13 matches had no result and 3 were tied. `Won` is `False` for 176 matches, and only 160 of them were lost. Mutually exclusive and exhaustive are two different checks.

</details>

### Given that: on a die

A friend rolls a die and hides it. "It is even." Now, how likely is a 6?

*A die: six faces, 1 to 6. Known: even. Only 2, 4, 6 are left. One of them is a 6..*

**Before and after the news.** Say the chance, then look.

| The question | The room | The chance |
|---|---|---|
| P(6): nothing known | all six faces | 1/6 |
| P(6 \| even): we know it is even | only {2, 4, 6} | 1/3 |

The bar **|** is read "given". This is **conditional probability**: the news makes the room smaller.

```text
P(B | A) = P(A and B) / P(A) = (1/6) / (3/6) = 1/3
```

**Question 1.** A die shows a number more than 3. What is the chance it is a 6?

- A. 1/6
- B. 1/2
- C. 1/3
- D. 2/3

<details markdown="1"><summary>Answer</summary>

**C. 1/3.** More than 3 is {4, 5, 6}. One of these three is a 6.

*A die: six faces, 1 to 6. Green: 6.*

</details>

**Question 2.** You draw a card. It is red. What is the chance it is a heart?

- A. 1/2
- B. 1/4
- C. 1/26
- D. 2/3

<details markdown="1"><summary>Answer</summary>

**A. 1/2.** Given red, the room is the 26 red cards. 13 of them are hearts: 13/26. 1/4 forgets the news.

</details>

**Question 3.** Given a king, the chance of a heart. And given a heart, the chance of a king. The two answers are:

- A. Both 1/4
- B. 1/4, then 1/13
- C. 1/13, then 1/4
- D. Both 1/13

<details markdown="1"><summary>Answer</summary>

**B. 1/4, then 1/13.** Given a king: 4 kings, 1 is a heart. Given a heart: 13 hearts, 1 is a king. Turn the "given" around and the answer changes.

</details>

Next, the same idea on Sachin's data: given that he scored more than 50, how likely is a win?

## 2. The rules for "or" and "not"

### From a count to a probability

*An IPL team owner: 73 matches, 119 innings: I cannot compare counts. Give me each one as a chance.*

**Why the business needs this:** a chance can be compared across players, seasons and teams. A count cannot: 46 centuries means little until you know it is 46 of 360.

- A probability from data: **the innings where it happened, divided by all innings**.
- We have the masks from the last steps: `event_A` (more than 50 runs) and `event_B` (India won).

```python
total = len(sachin_data)

P_A = event_A.sum() / total        # more than 50 runs
P_B = event_B.sum() / total        # India won
P_A_and_B = (event_A & event_B).sum() / total

print(round(P_A, 4), round(P_B, 4), round(P_A_and_B, 4))
```

```text
0.3306 0.5111 0.2028
```

- P(A) = 119 / 360 = 0.33. P(B) = 184 / 360 = 0.51. P(A and B) = 73 / 360 = 0.20.
- In one innings of five he scored more than 50 **and** India won.

**Two names you will hear in interviews.**

| The name | It means | Here |
|---|---|---|
| **Marginal** probability | one event, on its own | P(A) = 0.33, P(B) = 0.51 |
| **Joint** probability | two events together: A **and** B | P(A and B) = 0.20 |

**Your turn.** A century: marginal or joint? More than 50 runs with at least one six?

```python
six = sachin_data['sixes'] > 0      # at least one six

P_C = sachin_data['century'].sum() / total
P_D = (event_A & six).sum() / total
print(round(P_C, 4), round(P_D, 4))
```

**Check yourself.** Which of the two numbers is a **joint** probability?

- `P_C`: a century
- `P_D`: more than 50, and a six
- Both

<details markdown="1"><summary>Answer</summary>

**`P_D`.** It needs two things to be true in the same innings. 68 of 360: 0.19.

</details>

```text
0.1278 0.1889
```

- `P_C` is marginal: one event. 46 of 360: 0.13.

### The addition rule: A or B

*A sports channel: he scores more than 50, **or** India wins. How likely is a match worth showing again?*

**Why the business needs this:** a channel that adds 33% and 51% plans for 84% of matches. The true figure is 64%. Counting the overlap twice inflates every plan built on it.

We counted it: 119 + 184 - 73 = 230 innings. Divide every count by 360, and the same line is a rule.

```text
P(A or B) = P(A) + P(B) - P(A and B)
```

**A or B**: add the two circles, and take the overlap away once.

| Part of the picture | Innings |
|---|---|
| A only: more than 50 runs, India did not win | **46** |
| A and B: more than 50 runs, and India won | **73** |
| B only: India won, 50 runs or fewer | **111** |
| Neither | 130 |
| All innings | 360 |

```python
P_A_or_B = P_A + P_B - P_A_and_B     # the addition rule
print(round(P_A_or_B, 4))

direct = (event_A | event_B).sum() / total
print(round(direct, 4))
```

**Check yourself.** 0.33 + 0.51 - 0.20. And the direct count with `|`. Will the two lines agree?

- Yes: the same number
- No: the rule is only a guess

<details markdown="1"><summary>Answer</summary>

**The same: 0.64.** The rule and the count are two roads to one number.

</details>

```text
0.6389
0.6389
```

- Why learn the rule, then? Often you are given only the three probabilities, not the rows.

- **When nothing is subtracted.** A century and a duck cannot happen together: P(A and B) = 0.
- P(century or duck) = 46 / 360 + 14 / 360 = 0.17. For **mutually exclusive** events, simply add.

**Quiz 3.** In a college, 45% of students like Mathematics, 40% like Physics, and 20% like both. A student is chosen at random. Which statement is true?

- A. The chance that the student likes at least one of the two is 85%
- B. The chance that the student likes exactly one is 65%
- C. The chance that the student likes neither is 35%
- D. Liking both is as likely as liking neither

<details markdown="1"><summary>Answer</summary>

**C. Neither: 35%.** At least one: 45 + 40 - 20 = 65%, not 85%. So neither is 100 - 65 = 35%. Exactly one is 65 - 20 = 45%.

*Maths only 25, both 20, Physics only 20: 65% like at least one. Neither: 35%.*

</details>

### Two coins, and the word "not"

*A commentator: before the match the umpire tosses two coins for fun. At least one head: how likely?*

**Why the business needs this:** "at least one late delivery", "at least one failed payment": these are easier to get from their opposite. The complement saves the counting.

**Check yourself.** Two fair coins. What is the chance of **at least one head**?

- 1/2
- 3/4
- 1

<details markdown="1"><summary>Answer</summary>

**3/4.** Four outcomes, all equally likely: HH, HT, TH, TT. Three of them have a head.

</details>

- With the rule: P(first is H or second is H) = 1/2 + 1/2 - 1/4 = 3/4. The 1/4 is HH, counted twice.

**A shorter road: "not".** "At least one head" is the opposite of "no head at all".

```text
P(not A) = 1 - P(A)
```

- P(no head) = P(TT) = 1/4. So P(at least one head) = 1 - 1/4 = 3/4.
- In our data: P(century) = 0.13, so P(no century) = 1 - 0.13 = 0.87.

**Check yourself.** A website is down 2 days in 100. What is the chance that it is up on a day?

- 0.02
- 0.98
- 0.50

<details markdown="1"><summary>Answer</summary>

**0.98.** Up is "not down": 1 - 0.02.

</details>

- When "at least one" is hard to count, count "none" and subtract from 1.

## 3. Given that: conditional probability

### Given that: the room gets smaller

*An IPL team owner: he has just crossed 50. Now tell me: how likely is an India win?*

**Why the business needs this:** a live win predictor does exactly this. Every ball adds a "given", and the chance of a win is worked out again on a smaller room.

- This was question 10 of the homework. The owner already **knows** something: he scored more than 50.
- So we do not look at all 360 innings. We look only at the 119 where that is true.

*Given A, the 119 innings are the whole room. 73 of them are wins.*

```python
given_A = sachin_data[event_A]     # only the 119 innings

P_B_given_A = given_A['Won'].sum() / len(given_A)
print(len(given_A), round(P_B_given_A, 4))
```

**Check yourself.** India won 51 in 100 of all matches. And in the matches where he scored more than 50?

- About 20 in 100
- About 51 in 100
- About 61 in 100

<details markdown="1"><summary>Answer</summary>

**73 / 119 = 0.61.** Knowing that he scored more than 50 lifts the chance of a win from 0.51 to 0.61.

</details>

```text
119 0.6134
```

- When he scored 50 or less, India won 46 in 100.

- **Conditional probability**, as on the die: P(B | A).
- The bottom of the fraction is no longer 360. It is the size of the given event.

```text
P(B | A) = P(A and B) / P(A)
```

Check: 0.2028 / 0.3306 = 0.6134. The same number, from the probabilities alone.

### P(B | A) is not P(A | B)

*A commentator: he is past 50 again. Will he go on to a century?*

**Why the business needs this:** "most centuries come after a fifty" and "most fifties become centuries" are two different claims. A team that mixes them up overpays for a player who starts well and stops.

**Check yourself.** A bucket has 100 apples. 30 are red. 10 of the red ones are rotten. You pick a **red** apple. How likely is it rotten?

- 10 / 100
- 10 / 30
- 30 / 100

<details markdown="1"><summary>Answer</summary>

**10 / 30.** You are already inside the red apples. The bottom of the fraction is 30, not 100.

</details>

**The same on our data.** Given more than 50 runs: a century? Then turn it around.

```python
P_C_given_A = given_A['century'].sum() / len(given_A)
print(round(P_C_given_A, 4))

given_C = sachin_data[sachin_data['century']]
P_A_given_C = (given_C['runs'] > 50).sum() / len(given_C)
print(len(given_C), round(P_A_given_C, 4))
```

**Check yourself.** Given a century, how likely is "more than 50 runs"?

- 0.39
- 0.13
- 1.0

<details markdown="1"><summary>Answer</summary>

**1.0.** Every century is above 50. But only 46 of the 119 scores above 50 became a century: 0.39.

</details>

```text
0.3866
46 1.0
```

- **P(century | above 50) = 0.39. P(above 50 | century) = 1.** Turning a "given" around changes the answer.

*Given more than 50 runs: 46 of 119 became a century.*

**Quiz 4.** A box has 4 red and 6 blue balls. One ball is drawn, and it is red. It is not put back. What is the chance that the next ball is also red?

- A. 3/9 = 1/3
- B. 4/10
- C. 6/9
- D. 5/9

<details markdown="1"><summary>Answer</summary>

**A. 3/9.** Given the first red ball, the box is smaller: 9 balls, 3 of them red. The "given" changed both numbers of the fraction.

</details>

### The multiplication rule: A and B

*An IPL team owner: more than 50 runs **and** a win. Build that chance from two simpler ones.*

**Why the business needs this:** multiply plain chances only when the events are independent. A wrong multiplication can make a likely thing look almost impossible, as the next case shows.

Take the "given" formula and move one piece across. It becomes a rule for **and**.

```text
P(A and B) = P(A) × P(B | A)
```

In words: first A must happen (0.33). Then, given A, B must happen (0.61).

```python
P_A_and_B = P_A * P_B_given_A       # the multiplication rule
print(round(P_A_and_B, 4))

print(round(P_A * P_B, 4))          # if they were independent
```

**Check yourself.** 0.33 × 0.61. Will it match the 73 / 360 we counted?

- Yes: 0.20
- No: it is smaller
- No: it is larger

<details markdown="1"><summary>Answer</summary>

**0.2028 again.** The count and the rule agree.

</details>

```text
0.2028
0.169
```

- The second line multiplies P(A) by plain P(B): 0.17. That is **wrong here**, because a big score changes the chance of a win.

**Independent events:** one does not change the chance of the other. Then P(B | A) = P(B), and the rule is short.

```text
independent:   P(A and B) = P(A) × P(B)
```

**Check yourself.** Two dice. The first shows 4 and the second shows 6. How likely?

- 1/6
- 1/12
- 1/36

<details markdown="1"><summary>Answer</summary>

**1/36.** One die does not know what the other did: 1/6 × 1/6.

</details>

- **The test for independence:** is P(B | A) equal to P(B)? For our two events: 0.61 against 0.51. Not independent.

**Quiz 5.** A fair coin is tossed twice. A: the first toss is heads. B: the second toss is heads. Which statement is **wrong**?

- A. P(A) = P(B) = 0.5
- B. P(A and B) = P(A) × P(B)
- C. P(not A) = 1 - P(A)
- D. P(A or B) = P(A) + P(B)

<details markdown="1"><summary>Answer</summary>

**D. P(A or B) = P(A) + P(B) is wrong.** Both tosses can be heads, so the overlap must be taken away: 0.5 + 0.5 - 0.25 = 0.75. The two tosses are independent, so multiplying is right.

</details>

### A real case: multiplying what should not be multiplied

**Why the business needs this:** fraud scores, credit scores and risk models multiply many chances. If the signals overlap, such as the same city and the same pin code, the result looks far more certain than it is.

**Check yourself.** A witness describes a robber: a man with a beard and a moustache. One man in 10 has a beard, one in 4 a moustache. Is "beard and moustache" one man in 40?

- Yes: 1/10 × 1/4
- No: most men with a beard also have a moustache
- It cannot be known at all

<details markdown="1"><summary>Answer</summary>

**No.** Given a beard, a moustache is very likely. The two are not independent, so plain chances cannot be multiplied.

</details>

> **Real case · 1968: People v. Collins: one chance in 12 million**
>
> - Los Angeles, June 1964: a woman is robbed. Witnesses describe a blond woman with a ponytail, and a man with a beard and a moustache in a yellow car.
> - At the trial the prosecutor gave six chances: yellow car 1/10, moustache 1/4, ponytail 1/10, blond hair 1/3, beard 1/10, such a couple in a car 1/1000.
> - He multiplied them: **one chance in 12 million** that another couple fits. The jury found the couple guilty.
> - 1968: the Supreme Court of California set the judgment aside. No figure had any evidence behind it, and nobody had shown that the six were independent.
>
> **Multiply plain chances only for independent events. For the others the rule needs the "given": P(A) × P(B | A).**
>
> Read: [the judgment (Stanford Law School)](https://scocal.stanford.edu/opinion/people-v-collins-22583) · [People v. Collins (Wikipedia)](https://en.wikipedia.org/wiki/People_v._Collins)

## 4. Bayes' theorem

### Bayes' theorem: turn the "given" around

*An IPL team owner: the toss is done: India bats first. How likely is a century from him today?*

**Why the business needs this:** a belief should move when news arrives, and by the right amount. Bayes is the rule for that: start from the prior, weigh the news, get the new belief.

- A scout knows this: **of his 46 centuries, 30 came when India batted first.** That is P(first | century) = 0.65.
- The owner asks the other way: P(century | first). We saw that the two are not the same.

"A and B" can be written two ways: P(A) × P(B | A), and P(B) × P(A | B). Set them equal and move one piece.

```text
P(A | B) = P(B | A) × P(A) / P(B)
```

| The piece | Its name | Here |
|---|---|---|
| P(A) | the **prior**: what we believed before the news | P(century) = 0.13 |
| P(B \| A) | the **likelihood**: how well the news fits A | P(first \| century) = 0.65 |
| P(B) | the **evidence**: how common the news is | P(first) = 0.47 |
| P(A \| B) | the **posterior**: what we believe after the news | ? |

```python
event_C = sachin_data['century']      # C: a century
first = sachin_data['Inns'] == 1      # F: India batted first

P_C = event_C.sum() / total
P_F = first.sum() / total
P_F_given_C = (event_C & first).sum() / event_C.sum()

P_C_given_F = P_F_given_C * P_C / P_F     # Bayes
print(round(P_F_given_C, 4), round(P_C_given_F, 4))
```

**Check yourself.** Before the toss: a century in 13 of 100 innings. After "India bats first"?

- Still 13 in 100
- About 18 in 100
- About 65 in 100

<details markdown="1"><summary>Answer</summary>

**0.65 × 0.13 / 0.47 = 0.18.** The news lifts the chance from 13 to 18 in 100.

</details>

```text
0.6522 0.1765
```

- Check by counting: 30 centuries in the 170 innings batting first. 30 / 170 = 0.18. Batting second: 16 / 190 = 0.08.

*Bayes gives 0.1765. So does the count: 30 of 170.*

See it move: [Seeing Theory, Bayesian inference](https://seeing-theory.brown.edu/bayesian-inference/index.html) (Brown University, free)

### A positive test: how worried should she be?

*A hospital's head of screening: our screening test came back positive for a patient. What do I tell her?*

**Why the business needs this:** fraud alerts, medical tests and spam filters all raise false alarms. Bayes tells the business how many alarms are real before it blocks a card or frightens a patient.

- Of 1,000 women who take the test, **10 have the disease**. The test finds 8 of those 10.
- Of the 990 who are healthy, the test is wrongly positive for 95.

**Check yourself.** A woman tests positive. How likely is it that she has the disease?

- About 80 in 100
- About 50 in 100
- About 8 in 100

<details markdown="1"><summary>Answer</summary>

**8 of 103: about 8 in 100.** 103 women test positive. Only 8 of them have the disease.

</details>

- The test is good. But the disease is rare, so the few wrong results among 990 healthy women outnumber the 8 right ones.

*P(disease | positive) = 8 / 103. P(positive | disease) = 8 / 10. Two different numbers.*

> **Real case · 2007: Most doctors got this wrong**
>
> - The psychologist Gerd Gigerenzer gave this question to 160 gynaecologists, with the figures as percentages.
> - Only **21 percent** understood that the answer is about 1 in 10. Most believed 80 to 90 in 100.
> - They were then taught to write the figures as counts of people, as on this page.
> - After that, **87 percent** understood the right numbers.
>
> **P(disease | positive) is not P(positive | disease). Write counts, not percentages, and the answer shows itself.**
>
> Read: [interview with Gerd Gigerenzer (The Psychologist)](https://www.bps.org.uk/psychologist/i-took-plunge-and-chose-risky-option) · [his own account (APS Observer)](https://www.psychologicalscience.org/observer/helping-physicians-understand-screening-tests-will-improve-health-care)

**The same rule in software.** A spam filter asks: given these words, how likely is spam? In 2002 Paul Graham built one this way: on his own mail it missed fewer than 5 spams in 1,000, with no good mail lost.

Read: [A Plan for Spam (Paul Graham, 2002)](https://www.paulgraham.com/spam.html)

**Quiz 6.** In a factory 60% of the workers are skilled and 40% are unskilled. A skilled worker makes a good item 90% of the time, an unskilled worker 60% of the time. An item is picked and it is **defective**. Which statement is true?

- A. It was more likely made by an unskilled worker than by a skilled one
- B. The chance that a skilled worker made it is 60%
- C. The chance that an unskilled worker made it is 40%
- D. Skilled and unskilled are equally likely

<details markdown="1"><summary>Answer</summary>

**A. More likely unskilled.** Take 100 items: 60 from skilled workers, 6 of them defective. 40 from unskilled workers, 16 defective. Of the 22 defective items, 16 are from unskilled workers: 73%.

</details>

### Extra: three events, one branch at a time

*An IPL team owner: India bats first, he makes 50 to 99, and India wins. All three together: how likely?*

**Why the business needs this:** an auction team asks layered questions: at this ground, against this team, batting first. A tree keeps each "given" in its place.

**Extra.** One step further. Nothing after it depends on it.

Three events: chain the multiplication rule. Each step is "given everything before it".

*Top branch: 170/360 × 30/170 × 20/30 = 20/360. Each fraction looks only at the box before it.*

```python
r = sachin_data['runs']
mid = (r >= 50) & (r < 100)        # 50 to 99 runs
won = sachin_data['Won']

print((first & mid).sum(), (first & mid & won).sum())
print(round((first & mid & won).sum() / total, 4))
```

```text
30 20
0.0556
```

- 30 innings: batted first, 50 to 99 runs. India won 20 of them. All three together: 20 / 360 = 0.06.
- Read a branch as a "given": P(win | first and 50 to 99) = 20 / 30 = 0.67. Batting second: 25 / 45 = 0.56.
- Only two choices, first or second, so P(second) = 1 - P(first). With three or more choices, that shortcut is wrong.

### Which rule? Listen for the word

*An IPL team owner: my analysts send me a new question every day. How do I know which rule it needs?*

**Why the business needs this:** the hard part of a probability question at work is never the arithmetic. It is hearing whether the manager said "and", "or" or "given".

Read the question. Find the word. Say the rule, then look.

| The word in the question | The rule |
|---|---|
| **and**, both | multiplication: P(A) × P(B \| A). Independent: P(A) × P(B) |
| **or**, at least one of the two | addition: P(A) + P(B) - P(A and B) |
| **not**, neither, none | the complement: 1 - P(...) |
| **given**, if, among those who | conditional: P(A and B) / P(A), on the smaller room |
| a "given" the wrong way round | Bayes: P(B \| A) × P(A) / P(B) |

**Six steps for any probability question:** read it slowly; count all outcomes; count the ones you want; find the word; pick the rule; work it out one line at a time.

**Quiz 7.** A box has 4 red, 5 blue and 6 green balls. Two balls are drawn, and the first is not put back. Which statement is true?

- A. Both red is as likely as both green
- B. Two balls of the same colour are more likely than two of different colours
- C. One red and one blue is as likely as one blue and one green
- D. The chance of at least one green ball is more than 50%

<details markdown="1"><summary>Answer</summary>

**D. At least one green: 66%.** Use "not": no green is 9/15 × 8/14 = 72/210. So at least one green is 1 - 72/210 = 138/210. Both red is 12/210, both green 30/210. Same colour is 62/210, less than half.

</details>

## Recap

- Probability is a share in the long run, from 0 to 1. From data: the rows where it happened, divided by all rows.
- An event is a mask. `&` is "and", `|` is "or", `~` is "not".
- Or: add, and take the overlap away once. Not: 1 minus.
- Given: the room gets smaller. P(B | A) is not P(A | B).
- And: P(A) × P(B | A). Multiply plain chances only for independent events.
- Bayes turns a "given" around: prior, news, posterior.

## The owner's questions, answered

| The question | The rule | Our answer |
|---|---|---|
| How often a century? | a share | 46 of 360: 0.13 |
| More than 50 runs, or a win? | addition | 0.33 + 0.51 - 0.20 = 0.64 |
| Given more than 50 runs, a win? | conditional | 73 of 119: 0.61, against 0.51 overall |
| More than 50 runs and a win? | multiplication | 0.33 × 0.61 = 0.20 |
| Given India bats first, a century? | Bayes | 0.65 × 0.13 / 0.47 = 0.18 |

Every model you will train gives a probability. These five rules are how you read it, combine it and question it.

<sub>Photo of Maggi and chai: Gannu03, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Veg_maggi_with_masala_chai.jpg), CC BY-SA 4.0.</sub>
