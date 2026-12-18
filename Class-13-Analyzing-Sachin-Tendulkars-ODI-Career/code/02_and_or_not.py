# Events together: A and B with &, A or B with |, not A with ~.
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

# ---- A or B: at least one happens ----

either = sachin_data[event_A | event_B]   # A or B
print(len(either))

print(round(len(either) / total, 2))       # P(A or B)

# ---- Not A: the event does not happen ----

century = sachin_data['runs'] >= 100
no_century = sachin_data[~century]        # not a century
print(len(no_century))
