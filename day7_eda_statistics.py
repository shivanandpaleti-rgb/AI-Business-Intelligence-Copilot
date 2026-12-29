import pandas as pd

df = pd.read_csv("sales_data.csv")

print("Business Sales Data:")
print(df)

print("\nStatistical Analysis:")
print(df.describe())

print("\nAverage Product Price:")
print(df["Price"].mean())

print("\nHighest Product Price:")
print(df["Price"].max())

print("\nLowest Product Price:")
print(df["Price"].min())

print("\nTotal Quantity Sold:")
print(df["Quantity"].sum())