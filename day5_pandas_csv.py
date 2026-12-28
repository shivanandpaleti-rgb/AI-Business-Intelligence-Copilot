
import pandas as pd

# Read CSV file
df = pd.read_csv("sales_data.csv")

print("Business Sales Data:")
print(df)

print("\nTotal Products:", len(df))

print("Total Quantity:", df["Quantity"].sum())

print("Total Revenue:", (df["Price"] * df["Quantity"]).sum())
