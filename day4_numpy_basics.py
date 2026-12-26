import numpy as np

sales = np.array([5000, 7000, 3000, 9000, 6000])

print("Daily Sales:", sales)
print("Total Sales:", np.sum(sales))
print("Average Sales:", np.mean(sales))
print("Highest Sales:", np.max(sales))
print("Lowest Sales:", np.min(sales))