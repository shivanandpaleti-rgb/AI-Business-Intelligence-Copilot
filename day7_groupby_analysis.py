import pandas as pd

df = pd.read_csv("sales_data.csv")

# Calculate revenue
df["Revenue"] = df["Price"] * df["Quantity"]

# Group by product
product_analysis = df.groupby("Product")["Revenue"].sum()

print("Product-wise Revenue:")
print(product_analysis)

print("\nProducts Sorted by Revenue:")
print(product_analysis.sort_values(ascending=False))

print("\nAverage Revenue:")
print(product_analysis.mean())