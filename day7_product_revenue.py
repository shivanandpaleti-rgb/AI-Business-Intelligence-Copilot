import pandas as pd

df = pd.read_csv("sales_data.csv")

# Calculate revenue
df["Revenue"] = df["Price"] * df["Quantity"]

print("Product Revenue Analysis:")
print(df)

# Find highest revenue product
top_product = df.loc[df["Revenue"].idxmax()]

print("\nHighest Revenue Product:")
print(top_product["Product"])

print("\nHighest Revenue:")
print(top_product["Revenue"])

# Total business revenue
print("\nTotal Business Revenue:")
print(df["Revenue"].sum())