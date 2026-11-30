# np.split cuts an array into equal parts, or at given positions.
# hsplit cuts columns, vsplit cuts rows.
import numpy as np

votes = np.array([775, 787, 918, 88, 166,
                  286, 2556, 324, 504, 402])

# The data science team: keep some restaurants aside to test a model
print(np.split(votes, 2))          # two equal parts
# np.split(votes, 3)   ValueError: array split does not result in an equal division

train, test = np.split(votes, [8])  # cut before position 8: 80% and 20%
print(train)
print(test)

# Operations: orders of 2 outlets (rows) over 4 days (columns)
week = np.array([[42, 38, 45, 50],
                 [30, 28, 33, 29]])
print(np.hsplit(week, 2))          # days 0-1, days 2-3
print(np.vsplit(week, 2))          # outlet 0, outlet 1

arr = np.array([[1, 2], [3, 4], [5, 6]])
print(np.hsplit(arr, 2))
