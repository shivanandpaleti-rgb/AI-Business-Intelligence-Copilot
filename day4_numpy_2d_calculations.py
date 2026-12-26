import numpy as np

sales = np.array([
    [5000, 7000, 6000],
    [4000, 8000, 9000]
])

print("Total Sales:", np.sum(sales))

print("Branch-wise Sales:", np.sum(sales, axis=1))

print("Day-wise Sales:", np.sum(sales, axis=0))

print("Average Sales:", np.mean(sales))