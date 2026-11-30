# The broadcasting rule, in simple words:
# 1. Line the two shapes up at the right end.
# 2. Each pair must be equal, or one of them must be 1 (a missing number counts as 1).
# 3. A 1 stretches to match. Anything else is an error.
import numpy as np

# Pricing: a Rs 20 packing fee on three dishes. One number fits anything.
prices = np.array([100, 200, 300])
print(prices + 20)

# A table and a row: (2, 3) and (3,). 3 vs 3 equal, then nothing = 1: fits, (2, 3)
menu = np.array([[250, 40, 60],
                 [230, 45, 65]])
packing = np.array([10, 5, 15])
print(menu.shape, packing.shape)
print(menu + packing)

# Why (3, 1) and (1, 3)? Flat arrays multiply element by element: each dish meets one discount
p = np.array([100, 200, 400])
d = np.array([0.9, 0.8, 0.5])
print(p * d)
print(p.reshape(-1, 1).shape, d.reshape(1, -1).shape)   # stand prices up, lay discounts across

# A column and a row: (3, 1) and (1, 3). Both have a 1, both stretch: (3, 3)
prices = np.array([[100], [200], [400]])
off = np.array([[0.9, 0.8, 0.5]])
print(prices * off)

# When it fails: (2, 3) and (2,). 3 vs 2, neither is 1.
# menu + np.array([1, 2])
# ValueError: operands could not be broadcast together with shapes (2,3) (2,)
m = np.arange(6).reshape(2, 3)
c = np.array([[10], [20]])     # one number per row: write it as a column (2, 1)
print((m + c).shape)
