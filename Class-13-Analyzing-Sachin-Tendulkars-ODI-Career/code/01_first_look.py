# A new dataset: 360 one-day innings of Sachin Tendulkar. A first look, the homework chart,
# the mean against the median, the sample space, and events as masks.
#
# In Google Colab, run these lines first to download the data file:
# url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
# url += "assets/000/101/397/original/Sachin_ODI.csv"
# !wget -q $url

# ---- A new dataset: 360 innings of Sachin Tendulkar ----

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sachin_data = pd.read_csv('Sachin_ODI.csv')
print(sachin_data.shape)
print(sachin_data.head())

# ---- Homework check: what did you find? ----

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

sns.boxplot(data=sachin_data, x='Won', y='runs',
            color='skyblue')
plt.title('His runs: India did not win, India won')
plt.show()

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

# ---- Back to Sachin: his sample space ----

sample_space = sachin_data['runs'].unique()
print(len(sample_space))
print(np.sort(sample_space)[:12])
print(56 in sample_space)

# ---- Sachin: an event is a mask ----

A = sachin_data['runs'] >= 100     # event A: a century
B = sachin_data['runs'] == 0       # event B: a duck
print(A.sum(), B.sum(), len(sachin_data))
print(round(A.sum() / len(sachin_data), 2))
