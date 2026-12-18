# From a count to a probability: marginal and joint. Then the addition rule for "or".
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

# ---- The addition rule: A or B ----

P_A_or_B = P_A + P_B - P_A_and_B     # the addition rule
print(round(P_A_or_B, 4))

direct = (event_A | event_B).sum() / total
print(round(direct, 4))
