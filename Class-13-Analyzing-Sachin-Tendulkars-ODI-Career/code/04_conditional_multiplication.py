# Given that: conditional probability on a smaller room. Then the multiplication rule for "and".
#
# In Google Colab, run these lines first to download the data file:
# url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
# url += "assets/000/101/397/original/Sachin_ODI.csv"
# !wget -q $url

# ---- the data ----
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sachin_data = pd.read_csv('Sachin_ODI.csv')
print(sachin_data.shape)

# ---- A and B: both happen ----

event_A = sachin_data['runs'] > 50       # A: more than 50
event_B = sachin_data['Won'] == True     # B: India won

both = sachin_data[event_A & event_B]    # A and B
print(event_A.sum(), event_B.sum(), len(both))

print(both[['Opp', 'Ground', 'runs', 'century']].head())

total = len(sachin_data)                  # all 360 innings

print(round(event_A.sum() / total, 2))    # P(A)
print(round(event_B.sum() / total, 2))    # P(B)
print(round(len(both) / total, 2))        # P(A and B)

# ---- From a count to a probability ----

total = len(sachin_data)

P_A = event_A.sum() / total        # more than 50 runs
P_B = event_B.sum() / total        # India won
P_A_and_B = (event_A & event_B).sum() / total

print(round(P_A, 4), round(P_B, 4), round(P_A_and_B, 4))

six = sachin_data['sixes'] > 0      # at least one six

P_C = sachin_data['century'].sum() / total
P_D = (event_A & six).sum() / total
print(round(P_C, 4), round(P_D, 4))

# ---- Given that: the room gets smaller ----

given_A = sachin_data[event_A]     # only the 119 innings

P_B_given_A = given_A['Won'].sum() / len(given_A)
print(len(given_A), round(P_B_given_A, 4))

# ---- P(B | A) is not P(A | B) ----

P_C_given_A = given_A['century'].sum() / len(given_A)
print(round(P_C_given_A, 4))

given_C = sachin_data[sachin_data['century']]
P_A_given_C = (given_C['runs'] > 50).sum() / len(given_C)
print(len(given_C), round(P_A_given_C, 4))

# ---- The multiplication rule: A and B ----

P_A_and_B = P_A * P_B_given_A       # the multiplication rule
print(round(P_A_and_B, 4))

print(round(P_A * P_B, 4))          # if they were independent
