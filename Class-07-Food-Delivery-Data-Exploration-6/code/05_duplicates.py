# Duplicates: duplicated() marks the repeats, drop_duplicates()
# removes them. subset says which columns must match; keep says
# which copy stays.
# In Colab, run these four lines first (lines that start with ! are
# commands for Colab, not Python):
#   url = "https://d2beiqkhq929f0.cloudfront.net/public_assets/"
#   url += "assets/000/100/375/original/zomato_dataset.zip"
#   !wget -q $url
#   !unzip -o -q zomato_dataset.zip
import pandas as pd

# Load the file and rename. Then the cleaning from
# 01_clean_columns.py: the rating and the cost become numbers
df = pd.read_csv('zomato_dataset.csv')
df = df.rename(columns={
    'approx_cost(for two people)': 'cost_for_two',
    'votes': 'Total_Votes',
    'rate': 'Ratings'})
df['only_rating'] = pd.to_numeric(df['Ratings'].str[:-2],
                                  errors='coerce')
cost = df['cost_for_two'].str.strip("'")
df['cost_for_two'] = pd.to_numeric(cost, errors='coerce')

# The manager: how do we find rows that are repeats?
dup = pd.DataFrame({
    'name': ['Jalsa', 'Onesta', 'Truffles', 'Onesta', 'Jalsa'],
    'area': ['Banashankari', 'HSR', 'Koramangala', 'HSR',
             'Marathahalli'],
    'votes': [775, 300, 500, 300, 2173]})
print(dup)
print(dup.duplicated())          # True: a repeat of an earlier row
print(dup.duplicated().sum())    # True counts as 1: how many repeats

# keep: which copy is NOT marked
print(dup.duplicated(keep='last'))    # the last copy is not marked
print(dup.duplicated(keep=False))     # every copy is marked

# The manager: the table with each restaurant only once
print(dup.drop_duplicates())                    # same in every column
print(dup.drop_duplicates(subset=['name']))     # same name

# keep: which copy stays
print(dup.drop_duplicates(subset=['name'], keep='last'))
print(dup.drop_duplicates(keep=False))          # no copy stays

# On the real file: how many restaurants do we really have?
print(len(df))                   # the listings
print(df.duplicated().sum())     # exact repeats: none
one = df.drop_duplicates(subset=['name', 'address'])
print(len(one))                  # the rows left: the restaurants

# Jalsa: from 11 rows to 2, its two outlets
print(len(df[df['name'] == 'Jalsa']))
print(len(one[one['name'] == 'Jalsa']))
print(one[one['name'] == 'Jalsa'][['name', 'location']])
