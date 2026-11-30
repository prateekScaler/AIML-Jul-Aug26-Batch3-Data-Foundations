# vstack adds rows (columns must match), hstack adds columns (rows must match),
# concatenate does either with axis.
import numpy as np

# The manager: a new restaurant joined (350 votes, Rs 450 for two)
old = np.array([[775, 800],
                [787, 800]])
new = np.array([[350, 450]])
print(np.vstack([old, new]))

# Stacking adds rows, not dimensions: one 1D array per day becomes one row
mon = np.array([12, 30, 8])
tue = np.array([15, 28, 10])
wed = np.array([11, 35, 9])
print(np.vstack([mon, tue]))
print(np.vstack([mon, tue, wed]).shape)
week = np.vstack([mon, tue])
print(np.vstack([week, wed]).shape)

# hstack with 1D arrays: joined end to end, one line of 6
print(np.hstack([np.array([775, 787, 918]), np.array([4.1, 4.1, 3.8])]))

# Ratings arrived for the first 3 restaurants: a new column (give hstack columns, shape (3, 1))
votes3 = np.array([[775], [787], [918]])
rating3 = np.array([[4.1], [4.1], [3.8]])
print(np.hstack([votes3, rating3]))

# np.concatenate: one function, you choose the direction with axis
table = np.array([[775, 800],
                  [787, 800]])
more = np.array([[918, 800],
                 [88, 300]])
rating = np.array([[4.1], [4.1]])
print(np.concatenate((table, more), axis=0))     # below: more rows, like vstack
print(np.concatenate((table, rating), axis=1))   # beside: more columns, like hstack

a = np.array([[1, 2]])
b = np.array([[3, 4]])
print(np.concatenate((a, b), axis=1))   # like hstack
print(np.concatenate((a, b), axis=0))   # like vstack
