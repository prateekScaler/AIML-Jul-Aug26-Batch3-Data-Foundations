# A new dataset: 360 one-day innings of Sachin Tendulkar. The mean against the median,
# the sample space, and events as masks.
#
# In Google Colab, run these lines first to download the data file:
# url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
# url += "assets/000/101/397/original/Sachin_ODI.csv"
# !wget -q $url

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---- A new dataset: 360 innings of Sachin Tendulkar ----

sachin_data = pd.read_csv('Sachin_ODI.csv')
print(sachin_data.shape)
print(sachin_data.head())

# ---- His usual innings: the mean, or the median? ----

print(sachin_data['runs'].mean().round(1))
print(sachin_data['runs'].median())

plt.figure(figsize=(8, 5))
sns.histplot(data=sachin_data, x='runs', bins=20)
plt.axvline(sachin_data['runs'].mean(), color='red',
            linestyle='--', label='Mean: 43.2')
plt.axvline(sachin_data['runs'].median(), color='green',
            label='Median: 30')
plt.legend()
plt.title('Runs per innings')
plt.show()

# ---- Three words: experiment, outcome, sample space ----

sample_space = sachin_data['runs'].unique()
print(len(sample_space))
print(np.sort(sample_space)[:12])
print(56 in sample_space)

# ---- An event: the outcomes we care about ----

A = sachin_data['runs'] >= 100     # event A: a century
B = sachin_data['runs'] == 0       # event B: a duck
print(A.sum(), B.sum(), len(sachin_data))
print(round(A.sum() / len(sachin_data), 2))
