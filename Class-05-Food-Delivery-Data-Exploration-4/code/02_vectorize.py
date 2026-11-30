# A Python function with if works on one number, not on an array.
# np.vectorize runs it for every element: convenient, not fast (it is a Python loop inside).
# Carried over from Class 4.
import time
import numpy as np

votes = np.array([775, 787, 918, 88, 166, 286, 2556, 324, 504, 402])
ratings = np.array([4.1, 4.1, 3.8, 3.7, 3.8, 3.8, 4.6, 4.0, 4.2, 4.1])
costs = np.array([800., 800., 800., 300., 600., 600., 600., 700., 550., 500.])

def categorize_rating(rating):
    if rating >= 4.0:
        return "High"
    else:
        return "Low"

print(categorize_rating(4.6))
# categorize_rating(ratings)
# ValueError: The truth value of an array with more than one element is ambiguous ...

# Marketing: a tag for every restaurant
tag = np.vectorize(categorize_rating)
print(tag(ratings))

# Marketing: 10% off at every restaurant rated 4.0 or more
def discount_cost(rate, cost):
    if rate >= 4.0:
        return cost * 0.9
    else:
        return cost

new_cost = np.vectorize(discount_cost)
print(new_cost(ratings, costs))

# Copy our 10 restaurants 1 lakh times with np.tile: 10 lakh ratings and costs
big_r = np.tile(ratings, (100_000, 1))
big_c = np.tile(costs, (100_000, 1))

start = time.time()
slow = np.vectorize(discount_cost)(big_r, big_c)
print(round(time.time() - start, 3), "s  np.vectorize")

start = time.time()
fast = np.where(big_r >= 4.0, big_c * 0.9, big_c)
print(round(time.time() - start, 4), "s  np.where")
print(np.array_equal(slow, fast))
