# Class 13 · Practice

22 questions on probability. First a warm-up: a probability as a share, the sample space, an event as a mask, and the words and, or, not. Then marginal and joint probabilities, the addition rule and the complement. Then the word "given": conditional probability, the multiplication rule and the test for independence. Then Bayes' theorem. All on new data: SeatSetu, a small company that sells bus tickets, on its app and at counters in bus stands. The company, its name and its numbers are invented. Each question starts with what someone in the business is asking. The parts go from a warm-up to a **Challenge** part, where you question a number before you trust it.

There are five kinds of question: say what the code prints, fill a blank, write the code, spot the mistake, and pick one of four options. For each one: read it, say your answer aloud, and only then open it. Every answer here was checked by running the code on the versions that Colab has. Every picture was drawn by the code shown with it.

In real work a table comes from a file, with `pd.read_csv`. Here there is no file, so you copy the table from this page.

The questions use the table below. **Run this cell once, before the questions.** It also brings in NumPy, Pandas, Matplotlib and Seaborn. 4 questions need no table: they say so, and you can do them on paper. No question changes the table, and each question makes what it needs. So the parts do not need each other.

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

tickets = pd.DataFrame({
    'city': [
        'Jaipur', 'Nagpur', 'Nagpur', 'Indore', 'Jaipur',
        'Indore', 'Jaipur', 'Indore', 'Indore', 'Jaipur',
        'Jaipur', 'Indore', 'Indore', 'Nagpur', 'Indore',
        'Jaipur', 'Indore', 'Jaipur', 'Jaipur', 'Indore',
        'Indore', 'Jaipur', 'Indore', 'Nagpur', 'Jaipur',
        'Jaipur', 'Jaipur', 'Jaipur', 'Nagpur', 'Jaipur',
        'Nagpur', 'Nagpur', 'Indore', 'Nagpur', 'Nagpur',
        'Jaipur', 'Jaipur', 'Indore', 'Jaipur', 'Jaipur',
        'Nagpur', 'Nagpur', 'Indore', 'Jaipur', 'Indore',
        'Jaipur', 'Jaipur', 'Jaipur', 'Jaipur', 'Nagpur',
        'Indore', 'Indore', 'Indore', 'Jaipur', 'Jaipur',
        'Indore', 'Jaipur', 'Indore', 'Jaipur', 'Indore'],
    'channel': [
        'App', 'App', 'App', 'App', 'App', 'Counter', 'App',
        'Counter', 'App', 'Counter', 'App', 'App', 'Counter',
        'Counter', 'App', 'App', 'Counter', 'App', 'Counter',
        'App', 'App', 'Counter', 'App', 'App', 'App', 'App',
        'Counter', 'Counter', 'App', 'App', 'App', 'Counter',
        'App', 'App', 'App', 'Counter', 'App', 'App',
        'Counter', 'App', 'Counter', 'Counter', 'Counter',
        'App', 'Counter', 'App', 'Counter', 'App', 'App',
        'App', 'App', 'App', 'Counter', 'App', 'App', 'App',
        'App', 'App', 'Counter', 'App'],
    'pay': [
        'UPI', 'UPI', 'UPI', 'Card', 'Card', 'Cash', 'Card',
        'UPI', 'UPI', 'UPI', 'UPI', 'UPI', 'UPI', 'UPI',
        'UPI', 'Card', 'Cash', 'UPI', 'Cash', 'UPI', 'UPI',
        'Cash', 'UPI', 'Card', 'UPI', 'UPI', 'Cash', 'Cash',
        'UPI', 'UPI', 'UPI', 'Cash', 'Card', 'UPI', 'Card',
        'Cash', 'UPI', 'Card', 'Cash', 'UPI', 'UPI', 'UPI',
        'Cash', 'UPI', 'UPI', 'Card', 'Cash', 'UPI', 'UPI',
        'UPI', 'Card', 'Card', 'Cash', 'UPI', 'UPI', 'UPI',
        'UPI', 'Card', 'UPI', 'UPI'],
    'early': [
        False, True, False, True, False, False, True, True,
        False, False, True, True, True, False, False, True,
        False, False, True, False, True, True, True, False,
        False, True, False, False, True, False, True, False,
        False, False, True, False, True, True, False, False,
        False, False, False, True, False, True, False, False,
        True, True, False, False, False, False, True, False,
        False, False, False, True],
    'cancelled': [
        False, True, False, False, False, False, False, True,
        False, False, True, False, False, False, False, True,
        False, False, False, False, False, False, False,
        False, False, True, False, False, False, False, True,
        False, False, False, False, False, False, True, True,
        True, False, False, False, False, False, False,
        False, False, False, False, False, False, False,
        False, True, False, False, True, False, True],
    'late': [
        False, True, False, True, True, True, False, True,
        False, True, False, False, False, True, False, False,
        False, True, False, False, False, False, False, True,
        True, True, False, False, False, False, True, True,
        False, True, True, False, False, False, False, False,
        False, True, False, False, False, False, False,
        False, False, True, False, True, False, False, False,
        False, False, False, False, False],
    'fare': [
        360, 620, 1250, 430, 340, 690, 450, 500, 320, 950,
        550, 920, 920, 900, 500, 360, 460, 380, 360, 740,
        430, 650, 430, 840, 420, 550, 520, 750, 780, 420,
        1100, 840, 350, 980, 840, 520, 380, 740, 420, 450,
        680, 840, 860, 580, 920, 880, 700, 360, 580, 780,
        320, 590, 690, 340, 620, 920, 620, 740, 360, 690]})
```

- `tickets`: one row is one ticket, in the order the tickets were sold. The columns: the `city` the bus leaves from, the `channel` (`App` if the ticket was booked on the app, `Counter` if it was bought at a counter in the bus stand), `pay` (how it was paid: UPI, card or cash), `early` (True if the ticket was booked 3 or more days before the trip), `cancelled` (True if the passenger cancelled the ticket), `late` (True if the bus left more than 15 minutes late) and the `fare` in rupees. `late` is about the bus, so a cancelled ticket has it too.

The cell is long, so check it once: 60 rows and 7 columns. Then look at the first rows.

```python
print(tickets.shape)
print(tickets.head(8))
```

```text
(60, 7)
     city  channel   pay  early  cancelled   late  fare
0  Jaipur      App   UPI  False      False  False   360
1  Nagpur      App   UPI   True       True   True   620
2  Nagpur      App   UPI  False      False  False  1250
3  Indore      App  Card   True      False   True   430
4  Jaipur      App  Card  False      False   True   340
5  Indore  Counter  Cash  False      False   True   690
6  Jaipur      App  Card   True      False  False   450
7  Indore  Counter   UPI   True       True   True   500
```

Before you start, note three things. There are 60 tickets, so shares are easy to work out: 6 tickets are a share of 0.1, and 15 tickets are 0.25. No cell is empty. And a probability is written the short way, as in class: P(A) for one event, P(A and B), P(A or B), and P(B \| A) for "B, given A". Most answers are rounded to 4 decimals with `round`.

## Part A · Warm-up: a share, the sample space, events, and / or / not

*This part uses a probability as a share, `.unique()` for the sample space, an event as a mask with `.sum()`, and the three ways to join events: `&` (and), `|` (or), `~` (not).*

### 1. Ten tickets, or sixty?

*The operations head asks: how often does a bus leave late? A new intern opens the table, looks at the first 10 tickets and reports: "6 in 10. Most of our buses leave late."*

What does this print? Which share should the head trust more, and why? About how many of the next 2,000 tickets will be on a bus that leaves late?

```python
first = tickets.head(10)
print(first['late'].sum(), len(first))
print(first['late'].sum() / len(first))

n = len(tickets)
print(tickets['late'].sum(), n)
print(tickets['late'].sum() / n)
print(tickets['late'].sum() / n * 2000)
```

<details markdown="1"><summary>Answer</summary>

```text
6 10
0.6
18 60
0.3
600.0
```

`tickets['late']` holds True and False, and `.sum()` counts the True values. In the first 10 tickets, 6 buses left late: a share of 0.6. In all 60 tickets, 18 did: a share of 0.3. Both lines are correct counts. But a probability is the share **in the long run**. Ten tickets are too few: the share can land almost anywhere, the way 10 tosses of a fair coin can give 6 heads. With the first 20 tickets the share is already 0.4, and with all 60 it is 0.3. So the head should trust 0.3 more than 0.6. And 60 tickets are still a small sample: read 0.3 as "about 3 in 10". The last line uses the share to plan: 0.3 × 2,000 = 600 tickets. About 600, not exactly 600.

**What it tells the business.** "Most of our buses leave late" would start an alarm in every depot. The better figure, about 3 in 10, is still a problem, but a smaller one. Before you repeat a share, ask how many rows it comes from.

</details>

### 2. How was it paid?

*The payments head asks: in which ways can a ticket be paid? The team picks one ticket and reads its `pay` column.*

```python
space = tickets['pay'].unique()
print(space)
print(len(space))
```

```text
['UPI' 'Card' 'Cash']
3
```

In the words of probability, what is "the ticket was not paid in cash"?

- **A.** An outcome: one result of the experiment
- **B.** The sample space: all the results that can happen
- **C.** An experiment: an action whose result we cannot know before
- **D.** An event: a group of outcomes. Here the group is UPI and Card

<details markdown="1"><summary>Answer</summary>

**D.** An event: a group of outcomes. Here the group is UPI and Card

The event as a mask:

```python
not_cash = tickets['pay'] != 'Cash'
print(not_cash.sum(), len(tickets))
print(not_cash.sum() / len(tickets))
```

```text
48 60
0.8
```

Picking one ticket and reading how it was paid is the **experiment**: we cannot know the result before. One result, such as UPI, is an **outcome**. All the results that can happen are the **sample space**: here UPI, Card and Cash. `.unique()` gives each of them once. An **event** is a group of outcomes that answers a question. "Not paid in cash" is the group UPI and Card: two of the three outcomes. In code an event is a mask: True for the 48 tickets inside it. Its probability is the share: 48 / 60 = 0.8. One caution: `.unique()` shows the outcomes that did happen in these 60 tickets. If the app adds a wallet next month, the sample space grows, and this data cannot know that.

</details>

### 3. Premium and budget

*The pricing head has two labels. A ticket is "premium" when the fare is 800 rupees or more. It is "budget" when the fare is under 400 rupees. The question: what is the chance of each?*

**Write the code.** Make the two events as masks. Count the tickets in each, and work out the two probabilities. Then answer with two more counts: can a ticket be in both events? Do the two events cover every ticket?

<details markdown="1"><summary>Answer</summary>

The code:

```python
n = len(tickets)
premium = tickets['fare'] >= 800
budget = tickets['fare'] < 400

print(premium.sum(), budget.sum(), n)
print(premium.sum() / n, budget.sum() / n)
print((premium & budget).sum(), (premium | budget).sum())
```

```text
15 12 60
0.25 0.2
0 27
```

An event is a mask. `tickets['fare'] >= 800` is True for the 15 premium tickets, and `tickets['fare'] < 400` is True for the 12 budget tickets. `.sum()` counts the True values, and the share is the probability: 15 / 60 = 0.25 and 12 / 60 = 0.2. One ticket in four is premium, and one in five is budget. No fare is under 400 and also 800 or more, so the `&` count is 0: the two events cannot happen together. They are **mutually exclusive**. The `|` count is 27, not 60. The other 33 tickets cost between 400 and 799 rupees and are in neither event. So the two events are not **exhaustive**: together they do not cover every ticket.

</details>

### 4. Early, or on the app

*The marketing head plans an offer. Event A: the ticket was booked early. Event B: it was booked on the app. The head has three counts and needs three more.*

```python
A = tickets['early']
B = tickets['channel'] == 'App'
print(A.sum(), B.sum(), (A & B).sum())
```

```text
24 40 20
```

Work out the three numbers from 24, 40 and 20 before you run it. Say in words what each line counts.

```python
print((A | B).sum())
print((~(A | B)).sum())
print((A & ~B).sum())
```

<details markdown="1"><summary>Answer</summary>

```text
44
16
4
```

`A | B` is True where at least one of the two is True. Adding 24 and 40 gives 64, more than the 60 tickets in the table. The 20 tickets that are early and on the app are in both counts, so take them away once: 24 + 40 - 20 = 44. `~` turns True into False and False into True. So `~(A | B)` is "neither": 60 - 44 = 16 tickets that were not booked early and not booked on the app. `A & ~B` is "A and not B": early, but not on the app. 24 tickets are early and 20 of those are app tickets, so 4 are left: early tickets from a counter. The brackets matter: `~(A | B)` flips the whole "or".

**What it tells the business.** An offer for "early or app" tickets reaches 44 of the 60, not 64. And only 4 early tickets came from a counter: the passengers who plan ahead already use the app.

</details>

### 5. Sixty out of sixty?

*The operations head asks: how many tickets cost more than 700 rupees **and** were on a bus that left late? Those passengers paid the most, and then waited. An analyst writes one line and reports: "All 60 of them."*

**Spot the mistake.** The code runs with no error. But only 18 buses left late, so 60 cannot be right. What went wrong? Fix it.

```python
costly_late = tickets['fare'] > 700 & tickets['late']
print(costly_late.sum(), len(tickets))
```

<details markdown="1"><summary>Answer</summary>

```text
60 60
```

The fix:

```python
costly_late = (tickets['fare'] > 700) & tickets['late']
print(costly_late.sum(), tickets['late'].sum())
print(costly_late.sum() / len(tickets))
```

```text
9 18
0.15
```

Python works out `&` before `>`, the way it works out `*` before `+`. So the line does not ask "a fare above 700, and late". It first works out `700 & tickets['late']`, and that is False in every row. Then it asks which fares are above False. False counts as 0, and every fare is above 0, so all 60 rows are True. There is no error, only a wrong answer. Brackets around the comparison fix the order: first the mask `tickets['fare'] > 700`, then `&` with the mask `tickets['late']`. The answer is 9 tickets: a probability of 9 / 60 = 0.15. One check would have caught the mistake at once: "A and B" is a part of A and a part of B. It can never be more than the 18 late tickets.

**What it tells the business.** If the company says sorry to these passengers with a voucher, it needs 9 vouchers, not 60. When a count looks too large, compare it with the count of each event alone.

</details>

## Part B · Marginal and joint, the addition rule, the complement

*This part uses marginal and joint probabilities, the addition rule P(A or B) = P(A) + P(B) - P(A and B), and the complement P(not A) = 1 - P(A).*

### 6. A number that cannot be right

*A report from the Nagpur office lands on the desk of the operations head. It has three lines: "P(late) = 0.30. P(Nagpur) = 0.20. P(late and Nagpur) = 0.35."*

The head has not opened the data yet. Which reading of the report is right?

- **A.** Nothing is wrong: three probabilities do not have to add up to 1
- **B.** The third line is wrong: "late and Nagpur" is a part of "Nagpur", so its probability cannot be above 0.20
- **C.** The third line is wrong: for "and" the two chances are added, so it must be 0.30 + 0.20 = 0.50
- **D.** All three lines are wrong: 0.30 + 0.20 + 0.35 is not 1

<details markdown="1"><summary>Answer</summary>

**B.** The third line is wrong: "late and Nagpur" is a part of "Nagpur", so its probability cannot be above 0.20

The real numbers:

```python
n = len(tickets)
late = tickets['late']
nagpur = tickets['city'] == 'Nagpur'

print(late.sum() / n, nagpur.sum() / n)
print((late & nagpur).sum() / n)
```

```text
0.3 0.2
0.15
```

P(late) and P(Nagpur) are **marginal** probabilities: one event each, on its own. P(late and Nagpur) is a **joint** probability: both events in the same ticket. The joint event is the overlap of the two. Every ticket in it is a Nagpur ticket, and every ticket in it is a late ticket. So a joint probability can never be above either of its two marginal ones: here it cannot be above 0.20. A report that says 0.35 has a mistake in it, and you can say so before you open the data. The real numbers: 18 late tickets, 12 Nagpur tickets, and 9 that are both. 9 / 60 = 0.15. Option C adds the two chances. Adding belongs to "or", not to "and", and 0.50 would be above both marginal probabilities too. Options A and D are about adding up to 1. The three numbers do not have to do that: they are not three separate parts of the table.

</details>

### 7. Half of all tickets?

*The support head plans the call centre. A ticket brings a call when the bus leaves late (a complaint) or when the ticket is cancelled (a refund). An analyst adds the two chances and says: "Half of all tickets will bring a call."*

**Spot the mistake.** Is 0.5 right? Work out the correct chance in two ways: with the addition rule, and with a direct count.

```python
n = len(tickets)
late = tickets['late']
cancelled = tickets['cancelled']

P_L = late.sum() / n
P_C = cancelled.sum() / n
print(round(P_L + P_C, 4))
```

<details markdown="1"><summary>Answer</summary>

```text
0.5
```

The fix:

```python
P_both = (late & cancelled).sum() / n
print(round(P_both, 4))
print(round(P_L + P_C - P_both, 4))
print(round((late | cancelled).sum() / n, 4))
```

```text
0.0667
0.4333
0.4333
```

A ticket can be on a late bus **and** be cancelled: 4 tickets are. Adding 0.3 and 0.2 counts those 4 tickets twice. The addition rule takes the overlap away once: P(A or B) = P(A) + P(B) - P(A and B) = 0.3 + 0.2 - 0.0667 = 0.4333. The direct count with `|` gives the same number: 26 of the 60 tickets. The rule and the count are two roads to one number. The rule is the one you need when you have only the three probabilities, and not the rows.

**What it tells the business.** Say the app sells 3,000 tickets a month. A plan built on 0.5 staffs the call centre for 1,500 calls. The right figure is about 1,300. Counting the overlap twice makes every plan built on it too large.

</details>

### 8. Card or cash

*The finance head explains: money paid by UPI reaches the company on the same day. Money paid by card or in cash arrives later. The question: what is the chance that a ticket is paid by card or in cash?*

**Fill the blank** so that the last line counts the tickets paid by card or in cash. The line before it adds two chances and takes nothing away. Why is that right here?

```python
n = len(tickets)
card = tickets['pay'] == 'Card'
cash = tickets['pay'] == 'Cash'

print((card & cash).sum())
print(round(card.sum() / n + cash.sum() / n, 4))
print(round((card ________ cash).sum() / n, 4))
```

<details markdown="1"><summary>Answer</summary>

The blank is `|`.

```text
0
0.4
0.4
```

The blank is the "or" sign between two masks: True where at least one of them is True. One ticket has one way of paying, so no ticket is paid by card and also in cash: the `&` count is 0. The two events are **mutually exclusive**. The addition rule still holds: P(A or B) = P(A) + P(B) - P(A and B). Here the last piece is 0, so nothing is taken away: 0.2 + 0.2 = 0.4. Simply adding is right only for mutually exclusive events. The two events are not exhaustive: 36 tickets were paid by UPI. That gives one more road to the answer. "Card or cash" is "not UPI", so 1 - 0.6 = 0.4.

</details>

### 9. A clean ticket

*The quality head calls a ticket "clean" when nothing went wrong: the bus did not leave late, and the ticket was not cancelled. The question: what is the chance of a clean ticket?*

The first line prints 0.4333: the chance that at least one of the two things went wrong. Say the other three lines before you run it.

```python
n = len(tickets)
late = tickets['late']
cancelled = tickets['cancelled']

P_problem = (late | cancelled).sum() / n
print(round(P_problem, 4))
print(round(1 - P_problem, 4))
print(round((~(late | cancelled)).sum() / n, 4))
print(round((~late & ~cancelled).sum() / n, 4))
```

<details markdown="1"><summary>Answer</summary>

```text
0.4333
0.5667
0.5667
0.5667
```

"Clean" is the opposite of "late or cancelled": its **complement**. An event and its complement never overlap, and together they cover everything. So P(not A) = 1 - P(A): 1 - 0.4333 = 0.5667. The third line counts the same thing directly: `~` flips the whole "or" mask, and 34 tickets are left. The fourth line says it in other words: "not late and not cancelled". "Neither of the two" and "not the first and not the second" are the same 34 tickets. One trap: 1 - 0.3 - 0.2 = 0.5 is wrong. It takes the 4 tickets that are both late and cancelled away twice.

**What it tells the business.** About 57 tickets in 100 go through with no problem. That is the number for the quality dashboard, and the number to raise.

</details>

### 10. A charging point, a blanket, or neither

*The product team asked 200 passengers what they want on the bus. 120 want a charging point. 90 want a blanket. 50 of them want both. One of the 200 passengers is picked at random.*

This question needs no table. What is the chance that the passenger wants **neither** of the two?

- **A.** 0.20: 160 passengers want at least one of the two, so 40 want neither
- **B.** 0: 120 + 90 is already more than 200, so nobody is left
- **C.** 0.75: 50 passengers want both, so the other 150 want neither
- **D.** 0.45: 110 passengers want one of the two, so the other 90 want neither

<details markdown="1"><summary>Answer</summary>

**A.** 0.20: 160 passengers want at least one of the two, so 40 want neither

Check:

```python
at_least_one = 120 + 90 - 50
print(at_least_one, 200 - at_least_one)
print((200 - at_least_one) / 200)
```

```text
160 40
0.2
```

Listen for the word. "Neither" is the complement of "at least one of the two", so find that first. It is an "or": add the two groups, and take the overlap away once. 120 + 90 - 50 = 160 passengers want a charging point or a blanket. That leaves 200 - 160 = 40 who want neither: 40 / 200 = 0.2. With probabilities: 0.60 + 0.45 - 0.25 = 0.80, and 1 - 0.80 = 0.20. Option B forgets the overlap: 120 + 90 counts the 50 passengers who want both twice. Option C mixes up "neither" and "not both": 150 passengers do not want both, but 110 of them still want one of the two. Option D takes the overlap away twice: 110 is the number who want exactly one, and the 50 who want both are missing from it.

</details>

## Part C · Given that: conditional probability, the multiplication rule, independence

*This part uses conditional probability P(B \| A) = P(A and B) / P(A), the multiplication rule P(A and B) = P(A) × P(B \| A), and the test for independence: compare P(B \| A) with P(B).*

### 11. The Nagpur room

*Complaints about late buses keep coming from Nagpur. The operations head asks: a ticket is from Nagpur. How likely is it that the bus left late? And is that different in the other cities?*

**Write the code.** Work out P(late) for all tickets. Then keep only the Nagpur tickets, and work out the share of late buses in that smaller table. Last, draw one bar per city with `sns.barplot`, with `late` on the y-axis.

<details markdown="1"><summary>Answer</summary>

The code:

```python
P_L = tickets['late'].sum() / len(tickets)

given_N = tickets[tickets['city'] == 'Nagpur']
P_L_given_N = given_N['late'].sum() / len(given_N)
print(len(given_N), given_N['late'].sum())
print(round(P_L, 4), round(P_L_given_N, 4))

plt.figure(figsize=(6, 4))
sns.barplot(data=tickets, x='city', y='late',
            color='skyblue', errorbar=None)
plt.title('Late buses by city')
plt.xlabel('City')
plt.ylabel('Share of tickets with a late bus')
plt.show()
```

```text
12 9
0.3 0.75
```

![Three bars of the share of tickets with a late bus: Jaipur 0.19, Nagpur 0.75 and Indore 0.19](img/practice/q11.png)

"The ticket is from Nagpur" is something we already know. So we do not look at all 60 tickets. We look only at the 12 Nagpur tickets: the room gets smaller. 9 of those 12 buses left late, so P(late \| Nagpur) = 9 / 12 = 0.75. Read the upright line as "given". The bottom of the fraction is 12, the size of the given event, not 60. Over all tickets, P(late) = 18 / 60 = 0.3. Knowing the city lifts the chance from 0.3 to 0.75. The chart shows one "given" for each city. `sns.barplot` draws the mean of `late` for each city. True counts as 1 and False as 0, so the mean of a True/False column is the share of its True values. Each bar is P(late \| that city): 0.19 for Jaipur, 0.75 for Nagpur and 0.19 for Indore.

**What it tells the business.** The delays belong to one city, not to the whole network. From Nagpur, 3 buses in 4 left late. From Jaipur and Indore, about 1 in 5 did. The overall figure of 0.3 hides both facts. One caution: Nagpur has only 12 tickets here. Check more tickets before anyone is blamed.

</details>

### 12. The bottom of the fraction

*The refunds head asks: a ticket was booked early. How likely is it that the passenger cancels it?*

**Fill the blank** with the bottom of the fraction for P(cancelled \| early). The line above it prints three candidates: 24, 12 and 60. What does each of the two wrong ones give?

```python
n = len(tickets)
early = tickets['early']
cancelled = tickets['cancelled']

both = (early & cancelled).sum()
print(both, early.sum(), cancelled.sum(), n)
print(round(both / ________, 4))
print(round(cancelled.sum() / n, 4))
```

<details markdown="1"><summary>Answer</summary>

The blank is `early.sum()`.

```text
9 24 12 60
0.375
0.2
```

"Given that the ticket was booked early" makes the room smaller: only the 24 early tickets count. 9 of them were cancelled, so P(cancelled \| early) = 9 / 24 = 0.375. The bottom of the fraction is the size of the **given** event. The same top with another bottom answers another question. 9 / 60 = 0.15 is the joint probability P(early and cancelled): both things, out of all tickets. 9 / 12 = 0.75 is P(early \| cancelled): of the cancelled tickets, the share that was booked early. The formula says the same with probabilities: P(B \| A) = P(A and B) / P(A) = 0.15 / 0.4 = 0.375. The last line is the plain chance of a cancellation: 0.2. So an early ticket is cancelled almost twice as often as a usual one. For the 36 tickets that were not booked early, the chance is 3 / 36 = 0.08.

**What it tells the business.** A passenger who books early has more days in which the plan can change. If the app offers free cancellation, the early tickets will ask for most of the refunds.

</details>

### 13. Most cancelled tickets come from the app

*The product head reads one line in the cancellations report: "Most cancelled tickets were booked on the app." The head asks: "So most app tickets get cancelled?"*

The two rooms print first: the 40 app tickets, then the 12 cancelled tickets. Say the last two numbers before you run it. Which one is P(cancelled \| app), and which one is P(app \| cancelled)?

```python
app = tickets[tickets['channel'] == 'App']
print(app['cancelled'].value_counts())

gone = tickets[tickets['cancelled']]
print(gone['channel'].value_counts())

print(round(app['cancelled'].sum() / len(app), 4))
print(round((gone['channel'] == 'App').sum() / len(gone), 4))
```

<details markdown="1"><summary>Answer</summary>

```text
cancelled
False    30
True     10
Name: count, dtype: int64
channel
App        10
Counter     2
Name: count, dtype: int64
0.25
0.8333
```

Both questions are about the same 10 tickets: booked on the app, and cancelled. The room is different. Given the app, the room is the 40 app tickets: P(cancelled \| app) = 10 / 40 = 0.25. Given a cancellation, the room is the 12 cancelled tickets: P(app \| cancelled) = 10 / 12 = 0.83. So the report is true: most cancelled tickets, 10 of 12, were booked on the app. And the reading of the head is false: only 1 app ticket in 4 gets cancelled. P(B \| A) is not P(A \| B). Turning a "given" around changes the bottom of the fraction, and so the answer. In the code, `tickets[tickets['cancelled']]` keeps the rows where the column is True, and `.value_counts()` shows how each room is split.

**What it tells the business.** 0.83 sounds like an alarm, but 0.25 is the number that describes the app. A part of the 0.83 is simple: 40 of the 60 tickets are app tickets, so most of anything comes from the app. Still, an app ticket is cancelled more often than a counter ticket: 10 of 40 against 2 of 20. One possible reason: on the app a cancellation is one tap, and at a counter the passenger must go back to the bus stand.

</details>

### 14. Build it from two chances

*The operations head asks: what is the chance that a ticket is from Nagpur **and** the bus leaves late? An analyst has three probabilities ready and wants to build the answer by multiplying two of them.*

**Fill the blank.** Which one goes with `P_N`: the plain `P_L`, or `P_L_given_N`? The last line counts the answer directly, as a check. What does the wrong choice give?

```python
n = len(tickets)
nagpur = tickets['city'] == 'Nagpur'
late = tickets['late']

P_N = nagpur.sum() / n
P_L = late.sum() / n
P_L_given_N = (nagpur & late).sum() / nagpur.sum()
print(round(P_N, 4), round(P_L, 4), round(P_L_given_N, 4))

print(round(P_N * ________, 4))
print(round((nagpur & late).sum() / n, 4))
```

<details markdown="1"><summary>Answer</summary>

The blank is `P_L_given_N`.

```text
0.2 0.3 0.75
0.15
0.15
```

The multiplication rule: P(A and B) = P(A) × P(B \| A). First the ticket must be from Nagpur: 0.2. Then, given Nagpur, the bus must leave late: 0.75. 0.2 × 0.75 = 0.15, and the direct count agrees: 9 of the 60 tickets. The plain `P_L` gives 0.2 × 0.3 = 0.06, less than half of the true number. Plain chances may be multiplied only when the events are **independent**: when one does not change the chance of the other. Here it does. A Nagpur ticket has a late bus 75 times in 100, not 30 times in 100.

</details>

### 15. Does the app make buses late?

*A product manager counts: 12 late tickets were booked on the app, and only 6 at a counter. "Twice as many. Something in the app must be wrong." The operations head asks for a proper test: does the way a ticket is booked change the chance of a late bus?*

**Write the code.** Work out P(late), P(late \| app) and P(late \| counter). Are "late" and "booked on the app" independent? Then multiply the plain chances P(app) and P(late), and compare the result with the counted P(app and late). Last, draw one bar per channel with `sns.barplot`, with `late` on the y-axis.

<details markdown="1"><summary>Answer</summary>

The code:

```python
n = len(tickets)
late = tickets['late']
app = tickets['channel'] == 'App'

P_L = late.sum() / n
P_L_given_app = (app & late).sum() / app.sum()
P_L_given_counter = (~app & late).sum() / (~app).sum()
print(round(P_L, 4), round(P_L_given_app, 4),
      round(P_L_given_counter, 4))

P_app = app.sum() / n
print(round(P_app * P_L, 4))
print(round((app & late).sum() / n, 4))

plt.figure(figsize=(5, 4))
sns.barplot(data=tickets, x='channel', y='late',
            color='skyblue', errorbar=None)
plt.title('Late buses by channel')
plt.xlabel('Booked on')
plt.ylabel('Share of tickets with a late bus')
plt.show()
```

```text
0.3 0.3 0.3
0.2
0.2
```

![Two bars of the share of tickets with a late bus, App and Counter: both are 0.3 tall](img/practice/q15.png)

The test for independence: is P(B \| A) equal to P(B)? Here P(late \| app) = 12 / 40 = 0.3, and P(late) = 18 / 60 = 0.3. Knowing that a ticket was booked on the app does not change the chance of a late bus. At a counter it is the same: 6 / 20 = 0.3. The two events are **independent**. The manager compared two counts, 12 and 6. But the app also sold twice as many tickets: 40 against 20. Compare shares, not counts. For independent events the plain chances may be multiplied: P(app) × P(late) = 0.6667 × 0.3 = 0.2, the same as the count, 12 / 60. In the chart the two bars have the same height: that is what independence looks like. In `~app`, the `~` turns "app" into "not app": the counter tickets. One caution for real data: two shares are almost never exactly equal. Take "late" and "cancelled": P(cancelled \| late) = 4 / 18 = 0.22, against P(cancelled) = 0.2. With only 18 late tickets, one ticket more or less moves the first number by about 0.06. Shares this close are treated as independent until more data says something else.

**What it tells the business.** Nothing in the app makes buses late, so the app team can stop looking. The delays have a city, not a channel: the place to look is Nagpur.

</details>

## Part D · Bayes' theorem

*This part uses Bayes' theorem, P(A \| B) = P(B \| A) × P(A) / P(B), with its four pieces: prior, likelihood, evidence and posterior.*

### 16. From the report to the passenger

*The delay report says two things: 18 of the 60 tickets were on a bus that left late, and half of those late tickets were from Nagpur. A passenger in Nagpur asks it the other way round: "I am booking from Nagpur. How likely is a late bus?"*

**Write the code.** Work out the three pieces: the prior P(late), the likelihood P(Nagpur \| late) and the evidence P(Nagpur). Put them into Bayes' theorem to get P(late \| Nagpur). Then check the answer with a direct count.

<details markdown="1"><summary>Answer</summary>

The code:

```python
n = len(tickets)
late = tickets['late']
nagpur = tickets['city'] == 'Nagpur'

P_L = late.sum() / n                       # the prior
P_N_given_L = (late & nagpur).sum() / late.sum()
P_N = nagpur.sum() / n                     # the evidence
print(round(P_L, 4), round(P_N_given_L, 4), round(P_N, 4))

P_L_given_N = P_N_given_L * P_L / P_N      # Bayes
print(round(P_L_given_N, 4))
print(round((late & nagpur).sum() / nagpur.sum(), 4))
```

```text
0.3 0.5 0.2
0.75
0.75
```

The report gives P(Nagpur \| late) = 0.5: of the late tickets, half are from Nagpur. The passenger needs P(late \| Nagpur): the "given" the other way round. Bayes' theorem turns it: P(A \| B) = P(B \| A) × P(A) / P(B). The pieces have names. The **prior** is what we believe before the news: P(late) = 0.3. The **likelihood** says how well the news fits: P(Nagpur \| late) = 0.5. The **evidence** says how common the news is: P(Nagpur) = 0.2. The answer is the **posterior**: 0.5 × 0.3 / 0.2 = 0.75. The count agrees: 9 late buses in the 12 Nagpur tickets. The news "from Nagpur" lifts the chance of a late bus from 0.3 to 0.75. Why use Bayes when we can count? Often you have only a report with these three numbers, and not the rows.

**What it tells the business.** Reading the 0.5 of the report as the answer would be the wrong way round, and too low. Half of the late tickets are from Nagpur, but Nagpur sells only one ticket in five. So the delays are packed into a small city: 3 buses in 4 leave late there.

</details>

### 17. The reminder SMS

*The app sends a reminder SMS two hours before the bus leaves. Of every 1,000 passengers, 800 get the SMS. The other 200 do not: the phone number in their account is old. Of the passengers who get the SMS, 5 in 100 miss the bus. Of those who do not get it, 30 in 100 miss the bus. A passenger has just missed the bus.*

This question needs no table. Work with counts of people, not with percentages. How likely is it that this passenger did **not** get the SMS?

- **A.** 0.30: of the passengers without an SMS, 30 in 100 miss the bus
- **B.** 0.20: 200 of the 1,000 passengers did not get the SMS
- **C.** 0.60: 100 passengers miss the bus, and 60 of them did not get the SMS
- **D.** 0.06: 60 of the 1,000 passengers got no SMS and missed the bus

<details markdown="1"><summary>Answer</summary>

**C.** 0.60: 100 passengers miss the bus, and 60 of them did not get the SMS

Check, with counts of people:

```python
missed_with_sms = 800 * 5 / 100
missed_no_sms = 200 * 30 / 100
print(missed_with_sms, missed_no_sms)

missed = missed_with_sms + missed_no_sms
print(missed, missed_no_sms / missed)
```

```text
40.0 60.0
100.0 0.6
```

Write the story as counts of people. Of the 800 passengers with an SMS, 5 in 100 miss the bus: 40 people. Of the 200 without one, 30 in 100 miss the bus: 60 people. So 100 passengers miss the bus, and 60 of them had no SMS: 60 / 100 = 0.6. We know that this passenger missed the bus, so the room is those 100 people, not all 1,000. Option A is the "given" the wrong way round: 0.30 is P(missed \| no SMS), and the question asks for P(no SMS \| missed). Option B is the prior: what we believed before we knew that the bus was missed. Option D is the joint probability: no SMS and missed, out of everyone. Bayes' theorem gives the same answer: 0.30 × 0.20 / 0.10 = 0.6. The prior is 0.20, the likelihood is 0.30, and the evidence is 0.10, because 100 of the 1,000 passengers miss the bus.

**What it tells the business.** One passenger in five has an old phone number, and that small group makes three of every five missed buses. Asking for the phone number again at the time of booking would be a cheap fix.

</details>

### 18. One piece of news

*The refunds head keeps money aside for refunds. Before anything is known about a ticket, the chance that it gets cancelled is 0.2. Then one piece of news arrives about a ticket: it was booked early. Or the opposite news: it was not booked early.*

The first line prints `0.2 0.75 0.4`. Give each of the three numbers its name: prior, likelihood or evidence. Will the second line be above or below 0.2? And the third?

```python
n = len(tickets)
early = tickets['early']
cancelled = tickets['cancelled']

prior = cancelled.sum() / n
like = (early & cancelled).sum() / cancelled.sum()
evidence = early.sum() / n
print(round(prior, 4), round(like, 4), round(evidence, 4))
print(round(like * prior / evidence, 4))

like_2 = (~early & cancelled).sum() / cancelled.sum()
print(round(like_2 * prior / (1 - evidence), 4))
```

<details markdown="1"><summary>Answer</summary>

```text
0.2 0.75 0.4
0.375
0.0833
```

0.2 is the **prior**: P(cancelled), the belief before any news. 0.75 is the **likelihood**: P(early \| cancelled). Of the 12 cancelled tickets, 9 were booked early. 0.4 is the **evidence**: P(early), how common the news is among all tickets. Bayes' theorem puts them together: 0.75 × 0.2 / 0.4 = 0.375. That is the **posterior**: the belief after the news. It is above the prior, and you can see why before you multiply: early booking is more common among the cancelled tickets (0.75) than among all tickets (0.4). News that fits the event better than usual lifts the belief. The opposite news does the opposite. Only 3 of the 12 cancelled tickets were not booked early: a likelihood of 0.25. "Not early" is the complement of "early", so its evidence is 1 - 0.4 = 0.6. The posterior is 0.25 × 0.2 / 0.6 = 0.0833, below the prior. Check with counts: 9 of the 24 early tickets were cancelled, and 3 of the 36 others.

**What it tells the business.** One refund budget for all tickets is too rough. For early tickets, plan for about 37 cancellations in 100. For tickets booked close to the trip, plan for about 8 in 100.

</details>

## Part E · Challenge: question the number before you trust it

*This part uses everything above. In each question someone already has a number, and your job is to test it.*

### 19. Three chances, multiplied

*The product team wants to offer free cancellation on tickets that are booked early and on the app. The offer costs money for every ticket that is early, on the app and then cancelled. An analyst works out how many that will be: "Three chances, multiplied. About 3 tickets in 60. The offer is cheap."*

**Spot the mistake.** The arithmetic is right. What did the analyst take for granted? Count the real number, and find out how the three events change each other.

```python
n = len(tickets)
early = tickets['early']
app = tickets['channel'] == 'App'
cancelled = tickets['cancelled']

P_E = early.sum() / n
P_A = app.sum() / n
P_C = cancelled.sum() / n
print(round(P_E, 4), round(P_A, 4), round(P_C, 4))
print(round(P_E * P_A * P_C, 4))
print(round(P_E * P_A * P_C * n, 1))
```

<details markdown="1"><summary>Answer</summary>

```text
0.4 0.6667 0.2
0.0533
3.2
```

The fix:

```python
all_3 = early & app & cancelled
print(all_3.sum(), round(all_3.sum() / n, 4))

room = tickets[early]
print(round((room['channel'] == 'App').sum() / len(room), 4))

room = tickets[early & app]
print(len(room), round(room['cancelled'].sum() / len(room), 4))
```

```text
8 0.1333
0.8333
20 0.4
```

Multiplying plain chances is right only for **independent** events. The analyst took that for granted, and nobody checked it. The real count is 8 tickets of 60: a chance of 0.1333, two and a half times the 0.0533 of the analyst. The fix shows how the three events lean on each other. Of the early tickets, 0.8333 were booked on the app, against 0.6667 of all tickets: passengers who plan ahead use the app. And of the 20 tickets that are early and on the app, 0.4 were cancelled, against 0.2 of all tickets. For events like these the multiplication rule needs a "given" at every step: 0.4 × 0.8333 × 0.4 = 0.1333. The first number is P(early). The second is P(app \| early). The third is P(cancelled \| early and app). When you have the rows, the direct count with `&` is the safest road.

**What it tells the business.** Say the app sells 6,000 tickets a month. The figure of the analyst means 320 free cancellations. The real share means 800: the offer costs two and a half times the plan. A chain of multiplied chances looks exact. For every link, ask: are these events independent, and who checked?

</details>

### 20. A cash business?

*The head of the counters reads one line of a report: "Every ticket that was paid in cash was sold at a counter: 100 percent." The head decides: "So the counter is a cash business. Take the UPI QR codes away from the counters."*

```python
cash = tickets['pay'] == 'Cash'
counter = tickets['channel'] == 'Counter'
print(cash.sum(), counter.sum(), (cash & counter).sum())
```

```text
12 20 12
```

Which reading is right?

- **A.** The head is right: P(cash \| counter) = 1, so every counter ticket is paid in cash
- **B.** The report gives P(counter \| cash) = 1. The decision needs P(cash \| counter), and that is 12 / 20 = 0.6
- **C.** P(cash \| counter) = 12 / 60 = 0.2, so cash hardly matters at the counters
- **D.** Cash and counter are mutually exclusive, so the report cannot be true

<details markdown="1"><summary>Answer</summary>

**B.** The report gives P(counter \| cash) = 1. The decision needs P(cash \| counter), and that is 12 / 20 = 0.6

Check both ways round:

```python
print((cash & counter).sum() / cash.sum())
print((cash & counter).sum() / counter.sum())
print((counter & ~cash).sum())
```

```text
1.0
0.6
8
```

The report is true, and it answers another question. "Every cash ticket was sold at a counter" is P(counter \| cash): the room is the 12 cash tickets, and all 12 are counter tickets. That is no surprise: the app cannot take cash. The decision is about the counters, so the room must be the 20 counter tickets. 12 of them were paid in cash: P(cash \| counter) = 0.6. The other 8 were paid by UPI. The top of the fraction is 12 both times, and the bottom changes: 12 or 20. Option C divides by all 60 tickets. That gives the joint probability P(cash and counter), not a "given". And the two events are not mutually exclusive: 12 tickets are in both.

**What it tells the business.** Without the QR codes, 8 of every 20 counter customers lose their way of paying. Before you act on a "100 percent", ask: 100 percent of what?

</details>

### 21. A flagged payment

*The payments team tests a new fraud checker on card payments. In a test with 2,000 payments, 20 were fraud. The checker flagged 18 of those 20. It also flagged 99 of the 1,980 honest payments by mistake. The team now wants the app to block every flagged payment at once. A payment has just been flagged.*

This question needs no table. Work with counts of payments. How likely is it that the flagged payment is a fraud?

- **A.** About 90 in 100: the checker catches 18 of every 20 frauds
- **B.** About 95 in 100: the checker is wrong for only 5 in 100 honest payments
- **C.** About 1 in 100: only 20 of the 2,000 payments are fraud
- **D.** About 15 in 100: 117 payments are flagged, and only 18 of them are fraud

<details markdown="1"><summary>Answer</summary>

**D.** About 15 in 100: 117 payments are flagged, and only 18 of them are fraud

Check, with counts of payments:

```python
flagged = 18 + 99
print(flagged, round(18 / flagged, 4))
print(round(18 / 20, 4), round(99 / 1980, 4), 20 / 2000)
```

```text
117 0.1538
0.9 0.05 0.01
```

Count the flagged payments: 18 real frauds and 99 honest payments, 117 in all. A flagged payment is one of those 117, and only 18 of them are fraud: 18 / 117 = 0.15. The checker is good: it catches 90 in 100 frauds, and it is wrong for only 5 in 100 honest payments. But fraud is rare: 1 payment in 100. So the few mistakes among 1,980 honest payments outnumber the catches among 20 frauds. Option A is the "given" the wrong way round: 0.90 is P(flagged \| fraud), and the question asks for P(fraud \| flagged). Option B makes the same mistake from the honest side. Option C is the prior: it ignores the flag. And the flag is real news: it lifts the chance of fraud from 1 in 100 to 15 in 100.

**What it tells the business.** If the app blocks every flagged payment, it stops 18 frauds and also 99 honest customers: more than five honest customers for every fraud. A better rule: a flag asks for a second check, such as an OTP or a call. A flag is a reason to look closer. It is not a verdict.

</details>

### 22. Four trips

*A regular passenger will take four bus trips this month. For each trip, the chance that the bus leaves late is 0.3. A travel blog writes about the app: "Four trips, 0.3 each: the chance of at least one late bus is 0.3 × 4 = 1.2."*

**Spot the mistake.** This question needs no table. Why can 1.2 not be right, whatever the data says? Work out the right chance of at least one late bus. Take the four trips as independent: one trip does not change the chance of the next.

```python
P_late = 0.3
print(round(P_late * 4, 4))
```

<details markdown="1"><summary>Answer</summary>

```text
1.2
```

The fix:

```python
P_on_time = 1 - P_late
P_none_late = P_on_time * P_on_time * P_on_time * P_on_time
print(round(P_on_time, 4), round(P_none_late, 4))
print(round(1 - P_none_late, 4))
```

```text
0.7 0.2401
0.7599
```

A probability is a share, so it is never above 1. A result of 1.2 is wrong before any data is opened. Adding 0.3 four times is the addition rule without its last piece: it counts a month with two late buses twice, and a month with three late buses three times. The word "not" gives a shorter road: "at least one late bus" is the complement of "no late bus at all". For one trip, P(on time) = 1 - 0.3 = 0.7. No late bus at all means on time, and on time, and on time, and on time. The trips are independent, so the plain chances may be multiplied: 0.7 × 0.7 × 0.7 × 0.7 = 0.2401. So P(at least one late bus) = 1 - 0.2401 = 0.7599: about 76 in 100.

**What it tells the business.** Each bus is on time 7 times in 10. Still, about 3 of every 4 regular passengers meet a late bus in a month. That is how a delay rate that looks small on a dashboard becomes a complaint from most regular customers. One caution: the answer rests on independence. Four trips on one route with road work would not be independent.

</details>

## Make your own

Ask the AI assistant in Colab: *"Make a small Pandas DataFrame for a bus ticket app: 40 tickets with a city, a way of paying and three True/False columns. Let two of the True/False columns depend on each other, and let two be independent. Then ask me 6 questions: two with the addition rule, two with a 'given', one test for independence and one with Bayes' theorem. Do not show the answers."* Say each answer aloud, then run the code. For every "given", say the bottom of the fraction first.
