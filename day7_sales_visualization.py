import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales_data.csv")

# Calculate revenue
df["Revenue"] = df["Price"] * df["Quantity"]

# Product-wise revenue
product_revenue = df.groupby("Product")["Revenue"].sum()

# Create bar chart
product_revenue.plot(kind="bar")

plt.title("Product-wise Revenue Analysis")
plt.xlabel("Products")
plt.ylabel("Revenue")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()