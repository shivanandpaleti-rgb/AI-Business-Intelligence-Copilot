
import pandas as pd

sales = pd.Series([5000, 7000, 3000, 9000, 6000])

print("Daily Sales:")
print(sales)

print("Total Sales:", sales.sum())
print("Average Sales:", sales.mean())
print("Highest Sales:", sales.max())
print("Lowest Sales:", sales.min())
